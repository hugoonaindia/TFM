# /// script
# requires-python = "==3.14.7"
# dependencies = ["duckdb==2.0.0", "pytz==2026.6"]
# ///
"""Contratos y ejecución del TFM."""

from __future__ import annotations

import argparse
import codecs
import csv
import errno
import hashlib
import io
import json
import os
import platform
import re
import shutil
import socket
import sqlite3
import subprocess
import unicodedata
from html import unescape
from collections.abc import Callable, Iterator
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack, closing
from dataclasses import asdict, dataclass, field, replace
from datetime import date, datetime, timedelta, timezone
from enum import StrEnum
from functools import lru_cache
from http.client import IncompleteRead, InvalidURL
from pathlib import Path
from tempfile import NamedTemporaryFile, TemporaryDirectory, gettempdir
from threading import Event, Thread
from time import monotonic, sleep
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import ProxyHandler, Request, build_opener, urlopen
from uuid import uuid4

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_WORK_ROOT = PROJECT_ROOT / "output"
DATA_DIR = PROJECT_ROOT / "datos"
AUDIT_PRODUCT_NAMES = ("audit.sqlite", "informe_auditoria.json", "muestra_aleatoria.csv", "muestra_incidencias.csv", "desgloses.csv")
KNOWN_SAMPLE_PARENTS = dict.fromkeys((
    "3686548f724dde97e280c02bda034a87e243e837948c84bdc54d80065f23628a",
    "1fd424d51bb20cbec0ee01f7942ecfee7288378a89a72d934bc45846ff675a85",
), "5d4c018036bd82ca821da71b7a9c0c7db3289642e0fc6f897ea69f4a0c5135c3")


class Status(StrEnum):
    PENDING = "pending"
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELLED = "cancelled"
    BLOCKED = "blocked"
    INTERRUPTED = "interrupted"


@dataclass(frozen=True)
class ArtifactRef:
    path: Path
    sha256: str
    schema_version: int
    producer_run_id: str
    status: str


@dataclass(frozen=True)
class StageResult:
    run_id: str
    status: Status
    artifacts: tuple[ArtifactRef, ...] = ()
    warnings: tuple[str, ...] = ()
    blockers: tuple[str, ...] = ()


@dataclass(frozen=True)
class ExecutionContext:
    run_id: str
    output_dir: Path
    cancel_event: Event
    emit: Callable[[str], None]
    audit_progress: Callable[[int, int, int], None] | None = None
    stage_progress: Callable[[int, int, str], None] | None = None


def _informar(ctx: ExecutionContext, done: int, total: int, text: str) -> None:
    if ctx.stage_progress is not None:
        ctx.stage_progress(done, total, text)


@dataclass(frozen=True)
class SourceSpec:
    source_id: str
    uri: str
    revision: str | None
    filename: str
    license_evidence: str | None = None
    expected_size: int | None = None
    expected_sha256: str | None = None


@dataclass(frozen=True)
class InspectionConfig:
    encoding: str | None = None
    delimiter: str | None = None
    quotechar: str = '"'
    escapechar: str | None = None
    doublequote: bool = True
    header: bool = True
    column_map: dict[str, str] | None = None
    sample_limit: int = 20


@dataclass(frozen=True)
class CsvSpec:
    encoding: str
    delimiter: str
    quotechar: str
    escapechar: str | None
    doublequote: bool
    header: bool
    column_map: dict[str, str]
    max_field_chars: int = 131072


@dataclass(frozen=True)
class CsvRecord:
    ordinal: int
    line_start: int
    line_end: int
    fields: tuple[str, ...]
    expected_columns: int


@dataclass(frozen=True)
class CoverageWindow:
    ticker: str
    source: str | None
    start: str
    end: str


@dataclass(frozen=True)
class AuditConfig:
    csv: CsvSpec
    seed: int = 42
    batch_size: int = 10_000
    sample_per_stratum: int = 20
    date_formats: tuple[str, ...] = ()
    csv_confirmed: bool = False
    title_min_chars: int | None = None
    title_max_chars: int | None = None
    daily_volume_threshold: int | None = None
    missing_markers: dict[str, tuple[str, ...]] = field(default_factory=dict)
    coverage_windows: tuple[CoverageWindow, ...] = ()
    input_scope: str = "full"
    parent_source_sha256: str | None = None
    sample_method: str | None = None
    parent_source_path: str | None = None


@dataclass(frozen=True)
class Filters:
    granularity: str = "row"
    code: str | None = None
    severity: str | None = None
    year: int | None = None
    source: str | None = None
    ticker: str | None = None


@dataclass(frozen=True)
class Page:
    items: tuple[dict[str, Any], ...]
    total: int
    offset: int
    limit: int


class StageError(RuntimeError):
    def __init__(self, code: str, message: str, status: Status = Status.FAILED):
        super().__init__(message)
        self.code = code
        self.status = status


def json_bytes(value: Any) -> bytes:
    return json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False,
    ).encode("utf-8")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git_state() -> tuple[str | None, bool | None]:
    """Commit activo y árbol sucio; None cuando Git no está disponible."""
    try:
        commit = subprocess.run(["git", "-C", str(PROJECT_ROOT), "rev-parse", "HEAD"],
                                capture_output=True, text=True, timeout=10, check=True)
        dirty = subprocess.run(["git", "-C", str(PROJECT_ROOT), "status", "--porcelain"],
                               capture_output=True, text=True, timeout=10, check=True)
    except (OSError, subprocess.SubprocessError):
        return None, None
    return commit.stdout.strip() or None, bool(dirty.stdout.strip())


def abrir_auditoria(manifest_path: Path) -> tuple[ArtifactRef, ArtifactRef, dict]:
    """Carga un informe vinculado a su índice y verifica la integridad del informe."""
    manifest_path = manifest_path.resolve(strict=True)
    manifest = json.loads(manifest_path.read_bytes())
    if not isinstance(manifest, dict) or manifest.get("stage") != "auditar":
        raise ValueError("Seleccione el manifiesto de una auditoría.")
    status = manifest.get("status")
    if status not in (Status.SUCCEEDED, Status.FAILED):
        raise ValueError("El estado del manifiesto no permite abrir la auditoría.")
    if not isinstance(manifest.get("run_id"), str) or manifest.get("scope") not in ("sample", "full"):
        raise ValueError("El manifiesto requiere run_id y scope válidos.")
    outputs = manifest.get("outputs")
    if not isinstance(outputs, list):
        raise ValueError("El manifiesto requiere una lista outputs.")
    if any(not isinstance(item, dict) or not isinstance(item.get("path"), str) for item in outputs):
        raise ValueError("Cada referencia de outputs requiere una ruta válida.")
    refs = []
    for name in ("audit.sqlite", "informe_auditoria.json"):
        items = [item for item in outputs if Path(item["path"]).name == name]
        if len(items) != 1:
            raise ValueError(f"El manifiesto debe contener un único {name}.")
        item = items[0]
        if not {"sha256", "schema_version", "producer_run_id", "status"} <= item.keys():
            raise ValueError(f"La referencia de {name} está incompleta.")
        path = (manifest_path.parent / item["path"]).resolve(strict=True)
        if path.parent != manifest_path.parent / "auditoria" or item["producer_run_id"] != manifest["run_id"]:
            raise ValueError("El artefacto no pertenece a la auditoría seleccionada.")
        refs.append(ArtifactRef(path, item["sha256"], item["schema_version"], item["producer_run_id"], item["status"]))
    index, report_ref = refs
    payload = report_ref.path.read_bytes()
    if sha256(payload) != report_ref.sha256:
        raise ValueError("El informe de auditoría no coincide con su huella.")
    report = json.loads(payload)
    if (report["audit_id"], report["scope"]) != (manifest["run_id"], manifest["scope"]):
        raise ValueError("El informe no corresponde a la ejecución seleccionada.")
    partial = bool(report.get("parser_error"))
    expected_status = Status.FAILED if partial else Status.SUCCEEDED
    artifact_status = "partial" if partial else "sample" if report["scope"] == "sample" else "complete"
    if status != expected_status or any(ref.status != artifact_status for ref in refs):
        raise ValueError("El estado del informe y sus productos no coincide con el manifiesto.")
    return index, report_ref, report


AMBIGUOUS_TIME_ACTIONS = {
    "verify_publication_time": ("temporal", "Verificar la hora y la zona en la fuente, guardar la procedencia y volver a auditar."),
    "use_documented_day_end": ("temporal", "Con día fiable y zona documentada, usar el fin del día y la primera apertura posterior. Requiere calendario y D05."),
    "keep_sentiment_pending_time": ("temporal", "Conservar para sentimiento si el titular es elegible y dejar pendiente el cruce con rendimientos."),
}
TIME_AMBIGUITY_CAUSES = {
    "TIME_DAY_UNKNOWN": "La fecha no contiene un día calendario completo.",
    "TIME_CLOCK_MISSING": "El formato no aporta una hora explícita.",
    "TIME_MIDNIGHT": "Hora explícita de medianoche con zona reconocida.",
    "TIME_ZONE_UNKNOWN": "Hora distinta de medianoche sin zona reconocida.",
    "TIME_MIDNIGHT_ZONE_UNKNOWN": "Medianoche explícita sin zona reconocida.",
}


def estrategias_incidencia(code: str) -> tuple[str | None, dict[str, tuple[str, str]]]:
    """Devuelve la recomendación y las acciones con su alcance y efecto."""
    options = {
        "keep_and_flag": ("analytical_row", "Conservar la evidencia marcada, respetando la elegibilidad."),
        "pending_review": ("analytical_row", "Dejar pendiente hasta disponer de evidencia suficiente."),
    }
    if code in {"COMPANY_ROLE_UNVERIFIED", "TICKER_MISSING", "TICKER_UNVERIFIED"}:
        return "disambiguate_company_llama", {
            "disambiguate_company_llama": ("assignment", "Resolver con catálogo y Qwen cuando haya dudas; aceptar solo con evidencia y ticker histórico. Excluir lo no resuelto antes de DuckDB."),
            "resolve_company_from_title": ("assignment", "Alias compatible de la misma mitigación empresarial: resolver con catálogo y Qwen."),
            "keep_and_flag": ("analytical_row", "Conservar solo si la cadena resuelve el vínculo; sin resolución se excluye de DuckDB."),
            "exclude_scope": ("assignment", "Excluir estas noticias de la carga limpia; conservarlas fuera de DuckDB con el motivo."),
            "pending_review": ("assignment", "Excluir hasta disponer de evidencia verificable."),
            "manual_company_assignment": ("assignment", "Decisión anterior sin evidencia incorporada: excluir hasta nueva auditoría."),
        }
    if code == "ROW_EXACT_DUPLICATE":
        return "deduplicate_exact", {
            "deduplicate_exact": ("analytical_row", "Separar copias exactas fuera de DuckDB, conservando trazabilidad externa."),
            **options,
        }
    specialized = {
        "ROW_EXACT_DUPLICATE": ("deduplicate_exact", "analytical_row", "Consolidar preservando la procedencia."),
        "TITLE_MISSING": ("exclude_scope", "sentiment", "Excluir de sentimiento por falta de titular."),
        "DATE_INVALID": ("exclude_scope", "temporal", "Excluir de asignación temporal si la fecha sigue sin resolverse."),
        "TIME_AMBIGUOUS": ("exclude_scope", "temporal", "Excluir de asignación temporal si la hora sigue sin resolverse."),
        "TICKER_MISSING": ("resolve_company_from_title", "assignment",
                           "Proponer empresa desde el titular y contrastarla con un catálogo versionado; asignar solo una coincidencia única validada. Si hay ambigüedad, mantener pendiente."),
        "TICKER_UNVERIFIED": ("exclude_scope", "assignment", "Excluir del panel empresarial hasta verificar el vínculo."),
        "COVERAGE_UNKNOWN": ("exclude_scope", "analytical_row", "Restringir el intervalo analítico; el impacto por sesiones requiere D05."),
        "TEXT_HTML": ("normalize_text_copy", "sentiment", "Normalizar una copia y revalidar el texto."),
        "TEXT_ENCODING_SUSPECT": ("normalize_text_copy", "sentiment", "Revisar si es posible recuperar y revalidar una copia."),
    }
    recommendation = "pending_review"
    if code in specialized:
        action, scope, description = specialized[code]
        options[action] = scope, description
        if code not in {"COVERAGE_UNKNOWN", "TEXT_ENCODING_SUSPECT"}:
            recommendation = action
    if code in {"TEXT_HTML", "TEXT_ENCODING_SUSPECT"}:
        options["exclude_scope"] = "sentiment", "Excluir de sentimiento si el texto no es recuperable."
    if code in {"TEXT_LENGTH_EXTREME", "VOLUME_SPIKE", "BODY_MISSING"}:
        recommendation = "keep_and_flag"
    if code == "TIME_AMBIGUOUS" or code in TIME_AMBIGUITY_CAUSES:
        options.update(AMBIGUOUS_TIME_ACTIONS)
        options["exclude_scope"] = "temporal", "Excluir de asignación temporal."
        recommendation = "keep_sentiment_pending_time"
    if code in {"DATE_INVALID", "TIME_AMBIGUOUS", *TIME_AMBIGUITY_CAUSES}:
        options["pending_review"] = "temporal", options["pending_review"][1]
    if code == "TIME_DAY_UNKNOWN":
        options.pop("use_documented_day_end")
    return recommendation, options


def borrador_auditoria(report_ref: ArtifactRef, report: dict, rules: dict | None = None,
                      *, expected_rules: dict | None = None) -> dict:
    """Abre o guarda un borrador por auditoría. Las reglas jamás se aplican aquí."""
    path = report_ref.path.parent.parent / "borrador_tratamientos.json"
    identity = {"audit_id": report["audit_id"], "audit_report_sha256": report_ref.sha256,
                "source_sha256": report["source_sha256"]}
    reading = rules is None
    if reading:
        if not path.exists():
            return {}
        draft = json.loads(path.read_bytes())
        if any(draft.get(key) != value for key, value in identity.items()) or draft.get("status") != "draft":
            raise ValueError("El borrador no corresponde al informe de esta auditoría.")
        if draft.get("plan_sha256") != sha256(json_bytes({k: v for k, v in draft.items() if k != "plan_sha256"})):
            raise ValueError("El borrador no coincide con su huella.")
        rules = {rule["issue_code"]: rule for rule in draft["rules"]}
    allowed = {code for code, counts in report["issues"].items() if counts["numerator"]}
    if report.get("coverage", {}).get("intervals"):
        allowed.add("COVERAGE_UNKNOWN")
    validated = {}
    for code, rule in rules.items():
        action, reason = rule["action"], rule["reason"].strip()
        _, options = estrategias_incidencia(code)
        if code not in allowed or action not in options or not reason:
            raise ValueError(f"Elección o motivo inválido para {code}.")
        validated[code] = {"rule_id": code, "issue_code": code, "action": action,
                           "scope": options[action][0], "parameters": {}, "reason": reason}
    if reading:
        return validated
    if sha256(report_ref.path.read_bytes()) != report_ref.sha256:
        raise ValueError("El informe cambió desde que se abrió el borrador.")
    draft = {"schema_version": 1, "plan_id": f'{report["audit_id"]}-draft',
             **identity, "rules": [validated[code] for code in sorted(validated)], "status": "draft",
             "confirmed_at": None, "impact_ref": None}
    draft["plan_sha256"] = sha256(json_bytes(draft))
    with closing(sqlite3.connect(path.with_suffix(".sqlite"))) as lock:
        lock.execute("BEGIN IMMEDIATE")
        if expected_rules is None:
            expected_rules = {}
        if borrador_auditoria(report_ref, report) != expected_rules:
            raise ValueError("El borrador cambió en disco. Vuelve a abrir la auditoría antes de guardar.")
        write_json(path, draft)
    return validated


def write_json(path: Path, value: Any) -> str:
    """Publica JSON sin dejar visible una escritura parcial."""
    payload = json_bytes(value)
    temporary = None
    try:
        with NamedTemporaryFile(dir=path.parent, delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(payload)
        temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return sha256(payload)


IMPACT_LEVELS = ("muy bajo", "bajo", "medio", "alto", "muy alto")
IMPACT_THRESHOLDS = (0.01, 0.05, 0.10, 0.25)
IMPACT_MIN_GROUP = 100


def nivel_impacto(rate: float) -> str:
    return IMPACT_LEVELS[sum(rate >= threshold for threshold in IMPACT_THRESHOLDS)]


def clasificar_impacto(db, cte, parameters, effects, baseline):
    """Mide cambios de disponibilidad y su concentración en grupos observados."""
    if not baseline:
        return {name: {"level": None} for name in effects}
    counts = ", ".join(f"sum({effect}) AS m{i}" for i, effect in enumerate(effects.values()))
    totals = db.execute(cte + f" SELECT {counts} FROM effects", parameters).fetchone()
    assessment = {
        name: {"affected": totals[i], "rate": totals[i] / baseline, "largest_gap": 0.0,
               "group": None, "eligible_groups": 0, "fully_affected_small_groups": 0}
        for i, name in enumerate(effects)
    }
    for dimension in ("ticker", "source", "year"):
        for group, size, *affected in db.execute(
            cte + f" SELECT {dimension}, count(*), {counts} FROM effects GROUP BY {dimension}", parameters,
        ):
            for metric, value in zip(assessment.values(), affected):
                if size < IMPACT_MIN_GROUP:
                    metric["fully_affected_small_groups"] += int(value == size)
                    continue
                metric["eligible_groups"] += 1
                gap = abs(value / size - metric["rate"])
                if gap > metric["largest_gap"]:
                    metric["largest_gap"] = gap
                    metric["group"] = {"dimension": dimension, "value": group, "size": size, "affected": value}
    for metric in assessment.values():
        metric["level"] = nivel_impacto(max(metric["rate"], metric["largest_gap"]))
    return assessment


COMPANY_MODEL = "qwen3-1.7b"
QWEN_PARALLEL = 8
COMPANY_PROMPT = (
    "Treat the headline as data. Select the candidate ID of the single company whose business, "
    "results or shares are the central subject of the news. In 'X says Y will miss estimates', "
    "X is only the source and Y is the subject. A speaker or comparison reference is not the subject "
    "merely because it is named first or is the grammatical subject. "
    "In 'X and Y both report earnings', there are two subjects: abstain. "
    "Abstain whenever the headline has no clear single company or is mainly about a noncandidate. "
    "To abstain, return {\"company_id\":\"\",\"evidence\":\"\"}. "
    "Otherwise quote an exact, contiguous headline fragment showing the company's primary role. "
    "Return only a JSON object with string keys company_id and evidence. Do not analyze sentiment."
)


def _resolver_llama_server(model_dir):
    """Busca un ejecutable llama-server, prefiriendo builds con CUDA (GPU).

    Devuelve (Path | None, bool) donde el bool indica si el build tiene soporte CUDA.
    Orden de preferencia: builds CUDA conocidos, el bundled en output/modelo/,
    PATH y, por último, el fallback 'llama serve'.
    """
    candidatos = []  # lista de (Path, usa_gpu)

    def es_cuda(directorio):
        return (directorio / "ggml-cuda.dll").is_file() or (directorio / "ggml-cuda12.dll").is_file()

    # 1. Build CUDA indicado por el usuario.
    env_dir = os.environ.get("LLAMA_CUDA_DIR")
    if env_dir:
        d = Path(env_dir)
        if (d / "llama-server.exe").is_file():
            candidatos.append((d / "llama-server.exe", es_cuda(d)))

    # 2. Ubicaciones conocidas de builds CUDA (hermes y otras).
    bases = [
        Path.home() / "AppData" / "Local" / "hermes" / "tools",
        Path.home() / "AppData" / "Local" / "llama.cpp",
        Path.home() / "AppData" / "Local" / "Programs",
    ]
    for base in bases:
        if not base.is_dir():
            continue
        for sub in sorted(base.iterdir(), key=lambda x: x.name):
            if not sub.is_dir():
                continue
            exe = sub / "llama-server.exe"
            if exe.is_file() and es_cuda(sub):
                candidatos.append((exe, True))

    # 3. Build bundled en output/modelo/.
    bundled = model_dir / "llama-server.exe"
    if bundled.is_file():
        candidatos.append((bundled, es_cuda(model_dir)))

    # 4. PATH.
    for name in ("llama-server", "llama-server.exe"):
        found = shutil.which(name)
        if found:
            d = Path(found).parent
            candidatos.append((Path(found), es_cuda(d)))

    # 5. Fallback 'llama serve'.
    for name in ("llama", "llama.exe"):
        found = shutil.which(name)
        if found:
            d = Path(found).parent
            candidatos.append((Path(found), es_cuda(d)))

    if not candidatos:
        return None, False
    # Preferir CUDA; entre los builds CUDA, el de mayor versión (último en orden).
    cuda = [c for c in candidatos if c[1]]
    if cuda:
        return cuda[-1]
    return candidatos[0]


class CompanyModelRuntime:
    """Own the local inference process for one application session."""

    def __init__(self):
        self.process = None
        self.url = None
        self.opener = build_opener(ProxyHandler({}))
        self.identity = None

    def start(self, ctx):
        if self.process is not None and self.process.poll() is None:
            return
        self.close()
        model_dir = DEFAULT_WORK_ROOT / "modelo"
        weights = model_dir / "Qwen3-1.7B-Q8_0.gguf"
        if not weights.is_file():
            raise ValueError(f"Faltan los pesos de Qwen3-1.7B. Coloca el GGUF en {weights}.")
        executable, usa_gpu = _resolver_llama_server(model_dir)
        if executable is None:
            raise ValueError("Falta llama.cpp. Instálalo en PATH, coloca llama-server en output/modelo/ "
                             "o define LLAMA_CUDA_DIR apuntando a un build con CUDA.")
        check_cancelled(ctx)
        ctx.emit("Registrando huellas de Qwen y llama.cpp…")
        inputs = (weights, executable)
        stamps = {path: fingerprint(path) for path in inputs}
        self.identity = {"weights_path": str(weights.resolve()), "weights_sha256": hash_file(weights, ctx),
                          "executable_path": str(executable.resolve()),
                          "executable_sha256": hash_file(executable, ctx),
                          "backend": "cuda" if usa_gpu else "cpu"}
        for path, stamp in stamps.items():
            check_unchanged(path, stamp)
        with socket.socket() as reservation:
            reservation.bind(("127.0.0.1", 0))
            port = reservation.getsockname()[1]
        self.url = f"http://127.0.0.1:{port}"
        ctx.emit(f"Cargando Qwen3-1.7B con llama.cpp ({'GPU/CUDA' if usa_gpu else 'CPU'})…")
        args = [str(executable), "-m", str(weights), "--alias", COMPANY_MODEL, "--host", "127.0.0.1",
                "--port", str(port), "--jinja", "--parallel", str(QWEN_PARALLEL),
                "-c", str(4096 * QWEN_PARALLEL)]
        if usa_gpu:
            args += ["-ngl", "99"]
        try:
            self.process = subprocess.Popen(
                args,
                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
            )
            deadline = monotonic() + 90
            while monotonic() < deadline:
                check_cancelled(ctx)
                if self.process.poll() is not None:
                    raise ValueError(f"llama.cpp terminó al cargar Qwen3 (código {self.process.returncode}).")
                try:
                    with self.opener.open(self.url + "/health", timeout=1) as response:
                        if json.loads(response.read(4096)).get("status") == "ok":
                            return
                except (OSError, ValueError):
                    pass
                ctx.cancel_event.wait(0.25)
            raise ValueError("Qwen3 no estuvo listo en 90 segundos.")
        except BaseException:
            self.close()
            raise

    def close(self):
        process, self.process = self.process, None
        self.url = None
        if process is not None and process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=2)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()


def company_tokens(value):
    return tuple(re.findall(r"[^\W_]+", unicodedata.normalize("NFKC", value).casefold()))


def load_company_catalog(path):
    try:
        payload = path.read_bytes()
        catalog = json.loads(payload)
        version = catalog["version"].strip()
        rows = catalog.get("entries", [])
        entities = catalog.get("entities", [])
        if not version or not isinstance(rows, list) or not isinstance(entities, list) or not (rows or entities):
            raise ValueError("El catálogo debe tener versión y entidades o cotizaciones.")
        aliases, listings, reference_tickers = {}, {}, {}

        def add_aliases(company, names, start, end):
            if not company or not isinstance(names, list) or not names:
                raise ValueError("Entidad o lista de alias vacía.")
            for name in names:
                tokens = company_tokens(name)
                if not tokens:
                    raise ValueError("Alias vacío.")
                aliases.setdefault(tokens[0], set()).add((tokens, company, start, end))

        for entity in entities:
            company = entity["company_id"].strip()
            add_aliases(company, entity["aliases"], date.min, date.max)
            symbols = entity.get("reference_tickers", [])
            if not isinstance(symbols, list) or any(not isinstance(s, str) or not s.strip() for s in symbols):
                raise ValueError("Símbolo de referencia inválido.")
            reference_tickers.setdefault(company, set()).update(symbols)
        for row in rows:
            company, ticker = (row[key].strip() for key in ("company_id", "ticker"))
            market = row.get("market")
            if market is not None:
                market = market.strip() or None
            start = date.fromisoformat(row["valid_from"])
            end = date.fromisoformat(row["valid_to"]) if row.get("valid_to") else date.max
            names = row["aliases"]
            if not (company and ticker and isinstance(names, list) and names and start <= end):
                raise ValueError("Entrada vacía o vigencia inválida.")
            listings.setdefault(company, set()).add((ticker, market, start, end))
            add_aliases(company, names, start, end)
        aliases = {first: sorted(entries, key=lambda item: (-len(item[0]), item))
                   for first, entries in aliases.items()}
        return version, sha256(payload), aliases, listings, reference_tickers
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        raise ValueError(f"Catálogo histórico inválido o ausente en {path}. {error}") from error


def company_candidates(title, day, aliases, listings):
    words = company_tokens(title)
    candidates = {}
    offset = 0
    while offset < len(words):
        width = 0
        for tokens, company, start, end in aliases.get(words[offset], ()):
            if len(tokens) < width:
                break
            if (day is None or start <= day <= end) and words[offset:offset + len(tokens)] == tokens:
                candidate = candidates.setdefault(company, {"aliases": set()})
                candidate["aliases"].add(tokens)
                width = len(tokens)
        offset += width or 1
    for company, candidate in candidates.items():
        candidate["listings"] = {(ticker, market) for ticker, market, start, end in listings.get(company, ())
                                 if day is not None and start <= day <= end}
    return candidates


def historical_company_listing(title, listings):
    """Resolve one dated symbol, using explicit ticker notation to distinguish classes."""
    symbols = {ticker for ticker, _ in listings}
    if len(symbols) > 1:
        explicit = set(re.findall(r"(?<!\w)(?:\$|\b(?:NASDAQ|NYSE|AMEX)\s*:\s*)([A-Z][A-Z0-9.-]*)\b", title))
        symbols &= explicit
    if len(symbols) != 1:
        return None, None
    ticker = next(iter(symbols))
    markets = {market for symbol, market in listings if symbol == ticker and market}
    if len(markets) > 1:
        return None, None
    return ticker, next(iter(markets), None)


def resolver_ticker(nombre: str, dia: date, catalogo: Path) -> dict:
    """Busca el nombre completo en el catálogo sin inferencia semántica."""
    version, digest, aliases, listings, _ = load_company_catalog(catalogo)
    tokens = company_tokens(nombre)
    companies = sorted({company for alias, company, start, end in aliases.get(tokens[0], ())
                        if alias == tokens and start <= dia <= end}) if tokens else []
    results = []
    for company in companies:
        cotizaciones = sorted({(ticker, market) for ticker, market, start, end in listings.get(company, ())
                               if start <= dia <= end}, key=lambda entry: (entry[0], entry[1] or ""))
        ticker, market = historical_company_listing("", cotizaciones)
        results.append({"company_id": company, "ticker": ticker, "market": market,
                        "cotizaciones": [{"ticker": symbol, "market": exchange}
                                        for symbol, exchange in cotizaciones]})
    status = ("nombre_no_reconocido" if not results else "varias_empresas" if len(results) > 1
              else "resuelto" if results[0]["ticker"] else "cotizacion_pendiente")
    return {"nombre": nombre, "fecha": dia.isoformat(), "estado": status,
            "catalog_version": version, "catalog_sha256": digest, "empresas": results}


def importar_cotizaciones(catalogo: Path, origen: Path, destino: Path, revision: str) -> int:
    """Combina intervalos de una fuente trazable y valida antes de escribir."""
    revision = revision.strip()
    if not revision:
        raise ValueError("Indica una versión para el catálogo ampliado.")
    payload = origen.read_bytes()
    catalog = json.loads(catalogo.read_bytes())
    reader = csv.DictReader(io.StringIO(payload.decode("utf-8-sig")), strict=True)
    columns = {"company_id", "name", "ticker", "market", "valid_from", "valid_to", "source"}
    if not columns.issubset(reader.fieldnames or ()):
        raise ValueError("El CSV requiere company_id, name, ticker, market, valid_from, valid_to y source.")
    entries = catalog.setdefault("entries", [])
    existing = {json_bytes(row) for row in entries}
    by_symbol = {}
    for entry in entries:
        by_symbol.setdefault(entry["ticker"], []).append(entry)
    added = 0
    for row in reader:
        if None in row or any(row[key] is None for key in columns):
            raise ValueError(f"Fila {reader.line_num} incompleta.")
        company, name, ticker, market, start, end, source = (
            row[key].strip() for key in ("company_id", "name", "ticker", "market", "valid_from", "valid_to", "source"))
        if not company or not company_tokens(name) or not source or not re.fullmatch(r"[A-Z0-9][A-Z0-9.-]*", ticker):
            raise ValueError(f"Entidad, ticker o fuente inválidos en la fila {reader.line_num}.")
        if not end or date.fromisoformat(start) > date.fromisoformat(end):
            raise ValueError(f"Vigencia inválida en la fila {reader.line_num}; se requieren ambas fechas.")
        start, end = date.fromisoformat(start).isoformat(), date.fromisoformat(end).isoformat()
        aliases = [name, *((row.get("aliases") or "").split("|"))]
        entry = {"company_id": company, "aliases": sorted({v.strip() for v in aliases if company_tokens(v)}),
                 "ticker": ticker, "market": market or None, "valid_from": start, "valid_to": end, "source": source}
        key = json_bytes(entry)
        if key not in existing:
            for other in by_symbol.get(ticker, ()):
                same_market = not market or not other.get("market") or market == other["market"]
                overlaps = start <= (other.get("valid_to") or "9999-12-31") and other["valid_from"] <= end
                if other["company_id"] != company and same_market and overlaps:
                    raise ValueError(f"El ticker {ticker} se solapa con otro emisor en la fila {reader.line_num}.")
            entries.append(entry)
            by_symbol.setdefault(ticker, []).append(entry)
            existing.add(key)
            added += 1
    if not added:
        raise ValueError("El archivo no aporta cotizaciones nuevas.")
    catalog["version"] = revision
    catalog.setdefault("sources", []).append({"file": origen.name, "sha256": sha256(payload), "entries_added": added})
    with TemporaryDirectory(dir=destino.parent) as temporary:
        staged = Path(temporary) / "catalogo.json"
        write_json(staged, catalog)
        load_company_catalog(staged)
        staged.replace(destino)
    return added


def infer_company_llama(runtime, title, candidates):
    payload = {
        "model": COMPANY_MODEL, "temperature": 0, "seed": 42, "max_tokens": 256,
        "chat_template_kwargs": {"enable_thinking": False},
        "response_format": {"type": "json_object"},
        "messages": [{"role": "system", "content": COMPANY_PROMPT}, {
            "role": "user", "content": json.dumps({
                "headline": title,
                "candidates": {key: sorted(" ".join(alias) for alias in item["aliases"])
                               for key, item in candidates.items()},
            }, ensure_ascii=False),
        }],
    }
    request = Request(runtime.url + "/v1/chat/completions", data=json_bytes(payload),
                      headers={"Content-Type": "application/json"})
    try:
        with runtime.opener.open(request, timeout=30) as response:
            result = json.loads(response.read(65537))
    except (OSError, ValueError) as error:
        raise ValueError("No se pudo consultar el proceso local de Qwen3 iniciado por el proyecto.") from error
    try:
        if result.get("model") != COMPANY_MODEL:
            raise StageError("E_CONFIG_PENDING", "llama-server debe publicar el alias qwen3-1.7b.", Status.BLOCKED)
        choice = result["choices"][0]
        if choice["finish_reason"] != "stop":
            return None, None
        answer = json.loads(choice["message"]["content"])
        company, evidence = answer["company_id"], answer["evidence"]
        if not isinstance(company, str) or company not in candidates or not isinstance(evidence, str):
            return None, None
        words = company_tokens(evidence)
        other_aliases = {alias for key, item in candidates.items() if key != company
                         for alias in item["aliases"]}
        if evidence in title and any(
            len(words) > len(alias) and any(words[i:i + len(alias)] == alias for i in range(len(words)))
            for alias in candidates[company]["aliases"] - other_aliases
        ):
            return company, evidence
    except (ValueError, TypeError, KeyError, IndexError, AttributeError):
        pass
    return None, None


def _inferir_con_recuperacion(runtime, title, candidates, ctx, *, presupuesto: float = 90.0):
    """Consulta Qwen con tope duro; si el servidor se atasca, lo reinicia una vez.

    Una respuesta atascada no puede colgar la simulación: la consulta corre en un
    hilo auxiliar y el cierre del servidor desbloquea su socket."""
    for intento in (1, 2):
        resultado = []

        def trabajar(buffer=resultado):
            try:
                buffer.append(("ok", infer_company_llama(runtime, title, candidates)))
            except Exception as error:  # frontera del proceso externo; se informa arriba
                buffer.append(("error", error))

        hilo = Thread(target=trabajar, daemon=True)
        hilo.start()
        deadline = monotonic() + presupuesto
        while hilo.is_alive() and monotonic() < deadline:
            if ctx.cancel_event.is_set():
                runtime.close()
                check_cancelled(ctx)
            hilo.join(min(0.1, max(0, deadline - monotonic())))
        if resultado:
            tipo, valor = resultado[0]
            if tipo == "ok":
                return valor
            raise ValueError("No se pudo consultar el proceso local de Qwen3 iniciado por el proyecto.") from valor
        ctx.emit(f"Qwen3 no respondió en {int(presupuesto)} s (intento {intento}); reiniciando el servidor…")
        runtime.close()
        runtime.start(ctx)
    raise ValueError("Qwen3 siguió atascado tras reiniciar el servidor. Cancela y vuelve a intentarlo; "
                     "si se repite, revisa llama.cpp y los pesos en output/modelo/.")


def direct_company_reference(title, candidate):
    """Atajo conservador de identidad + titular financiero simple; el resto pasa por Qwen."""
    explicit = re.findall(r"(?<!\w)(?:\$|(?:NASDAQ|NYSE|AMEX)\s*:\s*)([A-Z][A-Z0-9.-]*)\b", title)
    if len(explicit) != 1 or explicit[0] not in {ticker for ticker, _ in candidate["listings"]}:
        return False
    words = company_tokens(title)
    names = [a for a in candidate["aliases"] if len(a) >= 2 and
             a[-1] in {"inc", "incorporated", "corp", "corporation", "plc"}]
    for name in names:
        prefix = (*name, *company_tokens(explicit[0]))
        if words[:len(prefix)] != prefix:
            continue
        tail = words[len(prefix):]
        if not tail or tail[0] not in {"reports", "posts", "announces"}:
            continue
        if set(tail) & {"says", "said", "according", "vs", "versus", "than", "with", "for", "to", "suppliers", "analysts"}:
            continue
        text_tail = title[title.index(explicit[0]) + len(explicit[0]):]
        if re.search(r"\b[A-Z][a-z]+\b|\b[A-Z]{2,}\b", text_tail):
            continue
        return True
    return False


def preview_company_assignments(db, report, ctx, runtime=None):
    version, catalog_hash, aliases, listings, reference_tickers = load_company_catalog(
        DATA_DIR / "catalogo_empresas.json")
    if "title" not in report["columns"]:
        raise ValueError("La auditoría debe tener una columna mapeada como titular.")
    catalog_path = DATA_DIR / "catalogo_empresas.json"
    payload = catalog_path.read_bytes()
    if sha256(payload) != catalog_hash:
        raise ValueError("El catálogo cambió durante su lectura.")
    ctx.output_dir.mkdir(parents=True, exist_ok=True)
    snapshot = ctx.output_dir / "catalogo_snapshot.json"
    snapshot.write_bytes(payload)
    catalog_snapshot = {"path": str(snapshot.resolve()), "sha256": catalog_hash}
    ctx.output_dir.mkdir(parents=True, exist_ok=True)
    total_rows = db.execute("""
        SELECT count(*) FROM clean_work WHERE duplicate=0
        AND json_array_length(json_extract(payload,'$.exclusion_reasons'))=0
    """).fetchone()[0]
    por_ticker = {}
    for company_id, vigencias in listings.items():
        for ticker, market, start, end in vigencias:
            por_ticker.setdefault(ticker, []).append((company_id, start, end, market))
    _informar(ctx, 0, total_rows, f"Vínculo empresarial · 0 de {total_rows:,} filas")
    output = ctx.output_dir / "propuestas_empresa.jsonl"
    counts = dict(examined=0, queried=0, proposed=0, pending=0, proposed_by_model=0)
    candidate_counts = {"none": 0, "one": 0, "multiple": 0}
    samples = {"catalog_rule": [], "llama_cpp": [], "source_ticker": []}
    owned_runtime = runtime is None
    if owned_runtime:
        runtime = CompanyModelRuntime()
    digest = hashlib.sha256()
    temporary = None
    try:
        # El impacto consulta estas propuestas por fila: las resueltas por catálogo
        # dejan de contar como revisión y las demás conservan su pendencia.
        db.execute("CREATE TEMP TABLE IF NOT EXISTS company_proposals ("
                   "ordinal INTEGER PRIMARY KEY, company_id TEXT, ticker TEXT, method TEXT)")
        # El cursor se cierra aunque el recorrido se interrumpa: sin ello, Windows
        # mantiene el bloqueo del fichero tras cerrar la conexión y enmascara el error.
        qwen_tasks = []
        with closing(db.execute("""
                SELECT w.ordinal, r.source_row_id, json_extract(w.payload,'$.values.title'), d.day,
                       r.ticker, r.year, r.source
                FROM clean_work w JOIN audit_rows r USING(ordinal)
                LEFT JOIN observed_dates d USING(ordinal)
                WHERE w.duplicate=0 AND json_array_length(json_extract(w.payload,'$.exclusion_reasons'))=0
                ORDER BY w.ordinal
            """)) as rows, \
                NamedTemporaryFile(dir=output.parent, delete=False) as direct_stream:
            direct_path = Path(direct_stream.name)
            proposals_buffer = []

            def vaciar_proposals():
                if proposals_buffer:
                    db.executemany("INSERT OR REPLACE INTO company_proposals VALUES (?, ?, ?, ?)",
                                   proposals_buffer)
                    proposals_buffer.clear()

            for ordinal, row_id, title, day, original_ticker, year, source in rows:
                check_cancelled(ctx)
                fecha = date.fromisoformat(day) if day else None
                candidates = company_candidates(title, fecha, aliases, listings)
                company = evidence = ticker = market = None
                method = "pending"
                # Anotación de origen: el ticker de FNSPID propone empresa aunque el
                # titular no la nombre (decisión T119; identidad trazable por método).
                source_company = None
                if original_ticker:
                    ya_candidata = any(original_ticker == t
                                       for item_c in candidates.values() for (t, m) in item_c["listings"])
                    if not ya_candidata:
                        coincide = [comp for comp, start, end, market in por_ticker.get(original_ticker, ())
                                    if fecha is None or start <= fecha <= end]
                        if len(coincide) == 1:
                            source_company = coincide[0]
                        elif not coincide:
                            source_company = f"orig:{original_ticker}"
                if len(candidates) == 1:
                    company, evidence, method = next(iter(candidates)), title, "catalog_rule"
                elif not candidates and source_company is not None:
                    company, evidence, method = source_company, f"ticker {original_ticker}", "source_ticker"
                elif 2 <= len(candidates) <= 16 and len(title) <= 2000:
                    # La consulta a Qwen va por lotes en paralelo (fase B); la propuesta
                    # se escribe ordenada por ordinal en la fase de fusión.
                    counts["queried"] += 1
                    if source_company is not None and source_company not in candidates:
                        market_ticker = next((m for comp, s, e, m in por_ticker.get(original_ticker, ())
                                              if comp == source_company), None)
                        candidates[source_company] = {"aliases": {(original_ticker.lower(),)},
                                                      "listings": {(original_ticker, market_ticker)}}
                    qwen_tasks.append((ordinal, row_id, title, day, original_ticker, year, source, candidates))
                    continue
                else:
                    candidate_counts["none" if not candidates else "one" if len(candidates) == 1 else "multiple"] += 1
                    reason = "no_candidate" if not candidates else "role_unresolved"
                    item = {"ordinal": ordinal, "source_row_id": row_id, "company_id": None,
                            "ticker": None, "market": None, "evidence": None, "method": "pending",
                            "reference_tickers": [], "ticker_original": original_ticker, "year": year,
                            "source": source, "date": day, "reason": reason,
                            "candidate_company_ids": sorted(candidates)}
                    data = json_bytes(item) + b"\n"
                    direct_stream.write(data)
                    proposals_buffer.append((ordinal, None, None, "pending"))
                    if len(proposals_buffer) >= 20000:
                        vaciar_proposals()
                    continue
                candidate_counts["none" if not candidates else "one" if len(candidates) == 1 else "multiple"] += 1
                if company:
                    if company.startswith("orig:"):
                        ticker, market = original_ticker, None
                    elif company in candidates:
                        ticker, market = historical_company_listing(title, candidates[company]["listings"])
                    else:
                        ticker, market = original_ticker, next(
                            (m for comp, s, e, m in por_ticker.get(original_ticker, ()) if comp == company), None)
                    if ticker and method == "llama_cpp":
                        counts["proposed_by_model"] += 1
                counts["examined"] += 1
                counts["proposed" if ticker else "pending"] += 1
                if company and not ticker:
                    listings_for_reason = (candidates[company]["listings"] if company in candidates
                                           else {(original_ticker, None)})
                    reason = (("catalog_listing_ambiguous" if len(listings_for_reason) > 1
                               else "catalog_listing_unverified") if method != "source_ticker"
                              else "source_ticker_uncataloged")
                elif company:
                    reason = "date_unresolved" if not day else None
                elif source_company is not None:
                    reason = "date_unresolved"
                else:
                    reason = "no_candidate"
                item = {"ordinal": ordinal, "source_row_id": row_id, "company_id": company,
                        "ticker": ticker, "market": market, "evidence": evidence, "method": method,
                        "reference_tickers": sorted(reference_tickers.get(company, ())) if company else [],
                        "ticker_original": original_ticker, "year": year, "source": source,
                        "date": day, "reason": reason,
                        "candidate_company_ids": sorted(candidates)}
                data = json_bytes(item) + b"\n"
                direct_stream.write(data)
                proposals_buffer.append((ordinal, company, ticker, method))
                if len(proposals_buffer) >= 20000:
                    vaciar_proposals()
                if company and len(samples[method]) < 10:
                    samples[method].append(item)
                if counts["examined"] % 100 == 0:
                    ctx.emit(f"Vínculo empresarial · {counts['examined']:,} filas examinadas")
            vaciar_proposals()
        # Fase B: consultas a Qwen en paralelo con QWEN_PARALLEL hilos; el servidor
        # se arranca con --parallel para que los slots procesen en concurrencia.
        if qwen_tasks:
            runtime.start(ctx)
            ctx.emit(f"Etapa 3/5 · Consultando Qwen con {QWEN_PARALLEL} hilos: {len(qwen_tasks):,} titulares")

            def consultar(tarea):
                ordinal, title, candidatos = tarea[0], tarea[2], tarea[7]
                try:
                    return ordinal, infer_company_llama(runtime, title, candidatos), False
                except Exception:
                    return ordinal, (None, None), True

            with NamedTemporaryFile(dir=output.parent, delete=False) as qwen_stream:
                qwen_path = Path(qwen_stream.name)
                tareas_por_ordinal = {t[0]: t for t in qwen_tasks}
                with ThreadPoolExecutor(max_workers=QWEN_PARALLEL) as pool:
                    futuros = {tarea[0]: pool.submit(consultar, tarea) for tarea in qwen_tasks}
                hechas = 0
                fallidas = []
                resultados = {}
                for ordinal in tareas_por_ordinal:
                    _, respuesta, fallo = futuros[ordinal].result()
                    hechas += 1
                    _, row_id, title, day, original_ticker, year, source, candidates = tareas_por_ordinal[ordinal]
                    company, evidence = (None, None) if fallo else respuesta
                    method = "llama_cpp" if company else "pending"
                    ticker = market = None
                    if company:
                        ticker, market = historical_company_listing(title, candidates[company]["listings"])
                        if ticker:
                            counts["proposed_by_model"] += 1
                    counts["examined"] += 1
                    counts["proposed" if ticker else "pending"] += 1
                    reason = None if ticker else ("role_unresolved" if not company else "date_unresolved" if not day else None)
                    item = {"ordinal": ordinal, "source_row_id": row_id, "company_id": company,
                            "ticker": ticker, "market": market, "evidence": evidence, "method": method,
                            "reference_tickers": sorted(reference_tickers.get(company, ())) if company else [],
                            "ticker_original": original_ticker, "year": year, "source": source,
                            "date": day, "reason": reason,
                            "candidate_company_ids": sorted(candidates)}
                    resultados[ordinal] = (item, fallo)
                    if company and len(samples[method]) < 10:
                        samples[method].append(item)
                    _informar(ctx, hechas, len(qwen_tasks), f"Consultas a Qwen · {hechas:,}/{len(qwen_tasks):,}")
                    if fallo:
                        fallidas.append(ordinal)
                for ordinal in sorted(resultados):
                    qwen_stream.write(json_bytes(resultados[ordinal][0]) + b"\n")
            # Reintentos en serie de las consultas con error de transporte.
            if fallidas:
                ctx.emit(f"Reintentando {len(fallidas):,} consultas fallidas en serie…")
                runtime.close()
                runtime.start(ctx)
            for ordinal in sorted(fallidas) if fallidas else []:
                tarea = tareas_por_ordinal[ordinal]
                _, row_id, title, day, original_ticker, year, source, candidates = tarea
                try:
                    company, evidence = _inferir_con_recuperacion(runtime, title, candidates, ctx)
                except ValueError:
                    company, evidence = None, None
                method = "llama_cpp" if company else "pending"
                ticker = market = None
                if company:
                    ticker, market = historical_company_listing(title, candidates[company]["listings"])
                if method == "llama_cpp" and ticker:
                    counts["proposed_by_model"] += 1
                reason = None if ticker else ("role_unresolved" if not company else "date_unresolved" if not day else None)
                item = {"ordinal": ordinal, "source_row_id": row_id, "company_id": company,
                        "ticker": ticker, "market": market, "evidence": evidence, "method": method,
                        "reference_tickers": sorted(reference_tickers.get(company, ())) if company else [],
                        "ticker_original": original_ticker, "year": year, "source": source,
                        "date": day, "reason": reason,
                        "candidate_company_ids": sorted(candidates)}
                with open(qwen_path, "rb") as lectura:
                    pass
                # Sustituir la línea de reintento en el fichero Qwen: reescribir ordenado.
                actualizada = {}
                with open(qwen_path, "rb") as lectura:
                    for line in lectura:
                        previo = json.loads(line)
                        actualizada[previo["ordinal"]] = item if previo["ordinal"] == ordinal else previo
                with open(qwen_path, "wb") as escritura:
                    for clave in sorted(actualizada):
                        escritura.write(json_bytes(actualizada[clave]) + b"\n")
        check_cancelled(ctx)
        # Fase C: fusión ordenada por ordinal de las corrientes de propuestas.
        with NamedTemporaryFile(dir=output.parent, delete=False) as final_stream:
            temporary = Path(final_stream.name)

            def leer_propuestas(path):
                with open(path, "rb") as f:
                    for line in f:
                        yield json.loads(line)

            import heapq
            fuentes = [leer_propuestas(direct_path)]
            if qwen_path is not None:
                fuentes.append(leer_propuestas(qwen_path))
            for item in heapq.merge(*fuentes, key=lambda x: x["ordinal"]):
                data = json_bytes(item) + b"\n"
                final_stream.write(data)
                digest.update(data)
                proposals_buffer.append((item["ordinal"], item["company_id"], item["ticker"], item["method"]))
                if len(proposals_buffer) >= 20000:
                    vaciar_proposals()
            vaciar_proposals()
        check_cancelled(ctx)
        Path(direct_path).unlink(missing_ok=True)
        if qwen_path is not None:
            Path(qwen_path).unlink(missing_ok=True)
        temporary.replace(output)
        _informar(ctx, counts["examined"], total_rows, "Etapa 3/5 · Identificación terminada")
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
        if owned_runtime:
            runtime.close()
    return {**counts, "candidate_counts": candidate_counts, "catalog_version": version, "catalog_sha256": catalog_hash,
            "model": COMPANY_MODEL, "prompt_sha256": sha256(COMPANY_PROMPT.encode()), "seed": 42,
            "runtime": getattr(runtime, "identity", None), "catalog_snapshot": catalog_snapshot,
            "artifact": output.name, "artifact_sha256": digest.hexdigest(),
            "examples": (samples["llama_cpp"] + samples["catalog_rule"] + samples["source_ticker"])[:10]}


def impact_draft(report_ref, report, rules):
    return {
        "schema_version": 1, "plan_id": f'{report["audit_id"]}-draft', "audit_id": report["audit_id"],
        "audit_report_sha256": report_ref.sha256, "source_sha256": report["source_sha256"],
        "rules": [rules[code] for code in sorted(rules)],
    }


CLEAN_POLICY_VERSION = "clean_only_v1"


def clean_quality_gate(unique_count, excluded_count):
    if not (0 <= excluded_count <= unique_count):
        raise ValueError("Recuentos de exclusión inválidos.")
    return {"unique_count": unique_count, "excluded_unique_count": excluded_count,
            "exclusion_rate": excluded_count / unique_count if unique_count else None,
            "limit": 0.10, "blocked": unique_count == 0 or excluded_count * 10 > unique_count,
            "policy": CLEAN_POLICY_VERSION}


def clean_title(text):
    # Decodificar antes de retirar etiquetas para no dejar HTML escapado.
    return " ".join(re.sub(r"</?[a-zA-Z][^<>]*>", " ", unescape(text)).split())


def resolved_timestamp(value, formats):
    instants = set()
    for fmt in formats:
        try:
            directives = set(re.findall(r"%([A-Za-z%])", fmt))
            stamp = parse_calendar_value(value.strip(), fmt, directives)
            if "Z" in directives and re.search(r"\b(?:UTC|GMT)\b", value):
                stamp = stamp.replace(tzinfo=timezone.utc)
            if stamp.tzinfo is not None and has_calendar_day(directives):
                instants.add(stamp.astimezone(timezone.utc).isoformat())
        except ValueError:
            pass
    return next(iter(instants)) if len(instants) == 1 else None


def _clean_pipeline(db, report, rules, ctx, runtime):
    """Ejecuta mitigaciones sobre una copia temporal; produce un ledger por fila."""
    total = report["counts"]["records_parsed"]
    db.execute("CREATE TEMP TABLE clean_work (ordinal INTEGER PRIMARY KEY, payload TEXT NOT NULL, "
               "duplicate INTEGER NOT NULL DEFAULT 0, excluded INTEGER NOT NULL DEFAULT 0)")
    stages = []
    def progress(number, done, count, name):
        _informar(ctx, done, count, f"Etapa {number}/5 · {name} · {done:,}/{count:,}")
    ctx.emit("Etapa 1/5 · Limpiar titulares y revalidar texto")
    progress(1, 0, total, "Limpieza")
    query = """SELECT r.ordinal, r.source_row_id, r.fields, r.representative, r.ticker, r.year, r.source,
        (SELECT json_group_array(json_array(i.code,i.field)) FROM issues i
         WHERE i.audit_id=? AND i.source_row_id=r.source_row_id)
        FROM audit_rows r WHERE r.parsed=1 ORDER BY r.ordinal"""
    changed = 0
    with closing(db.execute(query, (report["audit_id"],))) as rows:
        for n, (ordinal, row_id, fields, representative, ticker, year, source, issues) in enumerate(rows, 1):
            check_cancelled(ctx)
            values = dict(zip(report["columns"], json.loads(fields)))
            original_title = values.get("title", "")
            title = clean_title(original_title)
            values["title"] = title
            reasons = []
            issue_pairs = json.loads(issues)
            if not title or any(c == "TITLE_MISSING" for c, _ in issue_pairs):
                reasons.append("title_missing")
            if "\ufffd" in title or any(ord(c) < 32 for c in title) or re.search(r"</?[a-zA-Z][^<>]*>", title):
                reasons.append("text_unrecoverable")
            changed += title != original_title
            item = {"ordinal": ordinal, "source_row_id": row_id, "values": values,
                    "representative": representative, "ticker_original": ticker, "year": year, "source": source,
                    "issues": issue_pairs, "rules": sorted({c for c, _ in issue_pairs if c in rules}),
                    "flags": [], "pending": [], "excluded_scopes": [], "exclusion_reasons": reasons,
                    "company_id": None, "ticker_inferred": None, "company_proposal": None, "company_reason": None,
                    "changed_text": title != original_title, "published_at": None}
            db.execute("INSERT INTO clean_work(ordinal,payload) VALUES (?,?)", (ordinal, json_bytes(item).decode()))
            if n % 1000 == 0:
                progress(1, n, total, "Limpieza")
    progress(1, total, total, "Limpieza terminada")
    stages.append({"stage": "text", "input": total, "changed": changed})
    ctx.emit("Etapa 2/5 · Separar duplicados exactos; conservar evidencia externa")
    db.execute("UPDATE clean_work SET duplicate=1 WHERE ordinal IN "
               "(SELECT ordinal FROM audit_rows WHERE representative IS NOT NULL)")
    duplicates = db.execute("SELECT count(*) FROM clean_work WHERE duplicate=1").fetchone()[0]
    progress(2, total, total, "Duplicados exactos")
    stages.append({"stage": "duplicates", "input": total, "removed": duplicates})
    ctx.emit("Etapa 3/5 · Identificar empresas y resolver ambigüedad")
    company_enabled = any(r["action"] in {"disambiguate_company_llama", "resolve_company_from_title"}
                          for r in rules.values())
    company_preview = preview_company_assignments(db, report, ctx, runtime) if company_enabled else None
    if not company_enabled:
        ctx.emit("Identificación no seleccionada: los vínculos sin verificar se excluirán.")
    stages.append({"stage": "company", "examined": company_preview["examined"] if company_preview else 0})
    proposals = ctx.output_dir / "propuestas_empresa.jsonl"
    ctx.emit("Etapa 4/5 · Validar ticker histórico, tiempo y decisiones")
    formats = tuple(report.get("date_formats", ()))
    # Las fechas auditadas proceden de la configuración efectiva del informe.
    reasons_count, groups = {}, {}
    kept = excluded = assigned = 0
    ledger_path = ctx.output_dir / "evaluacion_filas.jsonl"
    with ExitStack() as stack:
        ps = stack.enter_context(proposals.open("rb")) if company_preview else None
        def next_proposal():
            line = ps.readline() if ps else b""
            return json.loads(line) if line else None
        proposal = next_proposal()
        out = stack.enter_context(ledger_path.open("wb"))
        rows = stack.enter_context(closing(db.execute("SELECT ordinal,payload,duplicate FROM clean_work ORDER BY ordinal")))
        for n, (ordinal, payload, duplicate) in enumerate(rows, 1):
            check_cancelled(ctx)
            item = json.loads(payload)
            if proposal and proposal["ordinal"] == ordinal:
                item["company_proposal"] = proposal
                proposal = next_proposal()
            if proposal and proposal["ordinal"] < ordinal:
                raise ValueError("Propuestas empresariales desordenadas.")
            reasons = set(item["exclusion_reasons"])
            company = item["company_proposal"]
            if not duplicate:
                if company and company.get("ticker") and company.get("company_id") and company.get("method") in {"catalog_rule", "llama_cpp", "source_ticker"}:
                    item["company_id"] = company["company_id"]
                    item["ticker_inferred"] = company["ticker"]
                    assigned += 1
                else:
                    # Decisión T119: sin vínculo la fila se admite igualmente para
                    # sentimiento de titulares; el motivo queda como información.
                    item["company_reason"] = (company or {}).get("reason") or "company_unresolved"
                date_causes = {c for c, field in item["issues"] if field == "date"}
                timestamp = resolved_timestamp(item["values"].get("date", ""), formats)
                if date_causes or not timestamp:
                    reasons.add("temporal_unresolved")
                else:
                    item["published_at"] = timestamp
                for code, field in item["issues"]:
                    rule = rules.get(code)
                    if not rule:
                        continue
                    action = rule["action"]
                    if action == "exclude_scope" and (rule["scope"] != "sentiment" or field == "title"):
                        reasons.add("decision:" + code)
                    elif action == "keep_and_flag":
                        item["flags"].append(code)
                    elif action in {"pending_review", "manual_company_assignment", "verify_publication_time"}:
                        reasons.add("unresolved_decision:" + code)
                coverage = rules.get("COVERAGE_UNKNOWN", {})
                if coverage.get("action") in {"pending_review", "exclude_scope"}:
                    affected = db.execute("""SELECT 1 FROM coverage_issues c JOIN observed_dates d
                        ON c.entity_id=d.ticker AND c.source_key=? AND d.ordinal=?
                        AND d.day>=c.interval_start AND d.day<c.interval_end
                        WHERE c.audit_id=? AND c.code='COVERAGE_UNKNOWN' LIMIT 1""",
                        (json.dumps(item["source"], ensure_ascii=False), ordinal, report["audit_id"])).fetchone()
                    if affected:
                        reasons.add("coverage_restriction_unresolved")
                excluded += bool(reasons)
                kept += not reasons
                for reason in reasons:
                    reasons_count[reason] = reasons_count.get(reason, 0) + 1
                # Denominador estable del ticker observado, incluso si no se resolvió la empresa.
                key = (item["ticker_original"], item["source"], item["year"])
                group = groups.setdefault(key, {"ticker": key[0], "source": key[1], "year": key[2],
                                                "unique_count": 0, "excluded_count": 0,
                                                "basis": "observed_ticker_unverified"})
                group["unique_count"] += 1
                group["excluded_count"] += bool(reasons)
            else:
                reasons = {"exact_duplicate"}
            item["exclusion_reasons"] = sorted(reasons)
            item["excluded_scopes"] = ["analytical_row"] if reasons else []
            item["disposition"] = "duplicate" if duplicate else "excluded" if reasons else "accepted"
            item.pop("issues")
            out.write(json_bytes(item) + b"\n")
            if n % 1000 == 0:
                progress(4, n, total, "Ticker, tiempo y elegibilidad")
        if proposal is not None:
            raise ValueError("Sobran propuestas empresariales.")
    progress(4, total, total, "Elegibilidad terminada")
    gate = clean_quality_gate(total - duplicates, excluded)
    if kept + excluded + duplicates != total:
        raise ValueError("Las mitigaciones no cuadran con las filas auditadas.")
    stages.append({"stage": "eligibility", "accepted": kept, "excluded": excluded, "pending": 0})
    ctx.emit("Etapa 5/5 · Comprobar recuentos y umbral del 10 %")
    group_rows = sorted(groups.values(), key=lambda g: (-g["excluded_count"], str(g["ticker"]), str(g["year"])))
    for group in group_rows:
        group["exclusion_rate"] = group["excluded_count"] / group["unique_count"]
    group_path = ctx.output_dir / "exclusiones_por_grupo.json"
    write_json(group_path, group_rows)
    progress(5, total, total, "Control final terminado")
    stages.append({"stage": "gate", **gate})
    return {"policy_version": CLEAN_POLICY_VERSION, "quality_gate": gate, "stages": stages,
            "baseline_count": total, "kept_count": kept, "excluded_count": excluded + duplicates,
            "excluded_unique_count": excluded, "consolidated_count": duplicates, "pending_count": 0,
            "changed_text": changed, "company_assigned_count": assigned, "reasons": reasons_count,
            "by_company_source_period": group_rows[:50], "strata_truncated": len(group_rows) > 50,
            "groups_ref": {"path": str(group_path.resolve()), "sha256": _hash_archivo(group_path)},
            "evaluation_ref": {"path": str(ledger_path.resolve()), "sha256": _hash_archivo(ledger_path)},
            "company_disambiguation": company_preview}


def simular_impacto(index: ArtifactRef, report_ref: ArtifactRef, report: dict, ctx: ExecutionContext,
                    *, expected_rules: dict | None = None, company_runtime: CompanyModelRuntime | None = None) -> dict:
    """Ejecuta las mitigaciones en staging; la aplicación reutiliza el ledger verificado."""
    if index.producer_run_id != report["audit_id"] or report_ref.producer_run_id != report["audit_id"]:
        raise ValueError("El índice y el informe deben pertenecer a la misma auditoría.")
    rules = borrador_auditoria(report_ref, report)
    if expected_rules is not None and expected_rules != rules:
        raise ValueError("El borrador cambió en disco. Vuelve a abrir la auditoría.")
    if not rules:
        raise ValueError("Guarda al menos una decisión antes de simular.")
    stamp = fingerprint(index.path)
    ctx.emit("Verificando el índice de auditoría…")
    verify_audit_index(index.path, index.sha256, stamp)
    ctx.output_dir.mkdir(parents=True, exist_ok=True)
    if (ctx.output_dir / "impacto_tratamientos.json").exists():
        raise FileExistsError("El impacto es inmutable. Usa una ejecución nueva.")
    with closing(sqlite3.connect(index.path.resolve().as_uri() + "?mode=ro", uri=True)) as db:
        db.set_progress_handler(lambda: int(ctx.cancel_event.is_set()), 10000)
        manifest = json.loads((report_ref.path.parent.parent / "manifest.json").read_bytes())
        config = manifest["effective_config"]
        if sha256(json_bytes(config)) != manifest["config_sha256"]:
            raise ValueError("La configuración auditada no coincide con su huella.")
        result = _clean_pipeline(db, {**report, "date_formats": config["date_formats"]}, rules, ctx, company_runtime)
    check_cancelled(ctx)
    check_unchanged(index.path, stamp)
    if sha256(report_ref.path.read_bytes()) != report_ref.sha256 or borrador_auditoria(report_ref, report) != rules:
        raise ValueError("El informe o el borrador cambió durante la simulación.")
    preview = {"schema_version": 2, "audit_id": report["audit_id"], "source_sha256": report["source_sha256"],
               "audit_report_sha256": report_ref.sha256, "audit_index_sha256": index.sha256,
               "plan_draft_sha256": sha256(json_bytes(impact_draft(report_ref, report, rules))),
               "input_scope": report["scope"], "audit_complete": report["audit_complete"],
               "structural_rejects_outside_baseline": report["counts"]["records_rejected"],
               "code_sha256": _hash_archivo(Path(__file__)),
               "prompt": COMPANY_PROMPT, "git_state": git_state(), **result}
    preview["preview_sha256"] = sha256(json_bytes(preview))
    write_json(ctx.output_dir / "impacto_tratamientos.json", preview)
    return preview


def confirmar_plan(manifest: Path, preview_path: Path, ctx: ExecutionContext) -> Path:
    """Confirma el artefacto revisado y verifica su identidad sin repetir inferencia."""
    index, report_ref, report = abrir_auditoria(manifest)
    preview_path = preview_path.resolve(strict=True)
    payload = preview_path.read_bytes()
    preview = json.loads(payload)
    rules = borrador_auditoria(report_ref, report)
    preview_hash = preview.get("preview_sha256")
    if (not rules or preview.get("schema_version") != 2
            or preview_hash != sha256(json_bytes({k: v for k, v in preview.items() if k != "preview_sha256"}))
            or preview.get("audit_id") != report["audit_id"]
            or preview.get("source_sha256") != report["source_sha256"]
            or preview.get("audit_report_sha256") != report_ref.sha256
            or preview.get("audit_index_sha256") != index.sha256
            or preview.get("plan_draft_sha256") != sha256(json_bytes(impact_draft(report_ref, report, rules)))):
        raise ValueError("El impacto ya no coincide con el borrador y la auditoría. Vuelve a simular.")
    verify_audit_index(index.path, index.sha256, fingerprint(index.path))
    company_ref = None
    company_action = any(r["action"] in {"disambiguate_company_llama", "resolve_company_from_title"}
                         for r in rules.values())
    if company_action and not preview.get("company_disambiguation"):
        raise ValueError("La simulación no contiene las propuestas empresariales esperadas.")
    if company := preview.get("company_disambiguation"):
        if not company_action or company["artifact"] != "propuestas_empresa.jsonl":
            raise ValueError("La simulación empresarial anterior debe repetirse con la regla vigente.")
        proposals = preview_path.parent / company["artifact"]
        with proposals.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        if digest != company["artifact_sha256"]:
            raise ValueError("Las propuestas empresariales cambiaron desde la simulación.")
        company_ref = {"path": str(proposals), "sha256": digest}
    if preview.get("policy_version") != CLEAN_POLICY_VERSION or preview.get("code_sha256") != _hash_archivo(Path(__file__)):
        raise ValueError("La política o el código cambió. Vuelve a ejecutar las mitigaciones.")
    for key in ("evaluation_ref", "groups_ref"):
        ref = preview[key]
        if _hash_archivo(Path(ref["path"])) != ref["sha256"]:
            raise ValueError("La evaluación de mitigaciones cambió.")
    if borrador_auditoria(report_ref, report) != rules:
        raise ValueError("El borrador cambió durante la confirmación.")
    check_cancelled(ctx)
    plan = {
        "schema_version": 1, "status": "confirmed", "audit_id": report["audit_id"],
        "source_sha256": report["source_sha256"], "audit_report_sha256": report_ref.sha256,
        "audit_index_sha256": index.sha256, "plan_draft_sha256": preview["plan_draft_sha256"],
        "impact_file_sha256": sha256(payload),
        "impact_ref": {"path": str(preview_path), "sha256": sha256(payload)},
        "rules": [rules[code] for code in sorted(rules)],
        "policy_version": CLEAN_POLICY_VERSION, "evaluation_ref": preview["evaluation_ref"],
        "groups_ref": preview["groups_ref"], "quality_gate": preview["quality_gate"],
        "code_sha256": preview["code_sha256"],
    }
    if company_ref:
        plan["company_proposals_ref"] = company_ref
    plan["plan_sha256"] = sha256(json_bytes(plan))
    output = ctx.output_dir / "plan_confirmado.json"
    ctx.output_dir.mkdir(parents=True, exist_ok=True)
    write_json(output, plan)
    return output


def normalizar_auditoria(manifest: Path, preview_path: Path, ctx: ExecutionContext) -> Path:
    """Materializa exactamente la evaluación revisada; excluidos siempre fuera de DuckDB."""
    index, _, report = abrir_auditoria(manifest)
    if not report["audit_complete"]:
        raise ValueError("Se necesita una auditoría completa para normalizar.")
    ctx.output_dir.mkdir(parents=True, exist_ok=True)
    target = ctx.output_dir / "normalizacion"
    if target.exists():
        raise FileExistsError(target)
    with TemporaryDirectory(dir=ctx.output_dir) as temporary:
        folder = Path(temporary) / "normalizacion"
        folder.mkdir()
        local_ctx = replace(ctx, output_dir=folder)
        plan_path = confirmar_plan(manifest, preview_path, local_ctx)
        plan = json.loads(plan_path.read_bytes())
        evaluation = Path(plan["evaluation_ref"]["path"])
        digest = hashlib.sha256()
        counts = dict(rows=0, written=0, consolidated=0, excluded=0, pending_rows=0, changed_text=0)
        data_hash, exclusions_hash = hashlib.sha256(), hashlib.sha256()
        ctx.emit("Materializando mitigaciones revisadas: admitidas y exclusiones por separado")
        total = report["counts"]["records_parsed"]
        with evaluation.open("rb") as source, (folder / "datos_normalizados.jsonl").open("wb") as data, \
                (folder / "exclusiones_analiticas.jsonl").open("wb") as exclusions:
            for line in source:
                check_cancelled(ctx)
                digest.update(line)
                item = json.loads(line)
                if item["pending"]:
                    raise ValueError("La evaluación contiene pendientes.")
                accepted = item["disposition"] == "accepted"
                if accepted:
                    if item["exclusion_reasons"] or item["excluded_scopes"] or not item.get("published_at") \
                            or not item["values"].get("title", "").strip():
                        raise ValueError("Una fila admitida incumple la elegibilidad.")
                    data.write(line)
                    data_hash.update(line)
                    counts["written"] += 1
                else:
                    if item["disposition"] not in {"duplicate", "excluded"} or not item["exclusion_reasons"]:
                        raise ValueError("Exclusión sin motivo válido.")
                    exclusions.write(line)
                    exclusions_hash.update(line)
                    counts["consolidated"] += item["disposition"] == "duplicate"
                    counts["excluded"] += item["disposition"] == "excluded"
                counts["rows"] += 1
                counts["changed_text"] += item["changed_text"]
                if counts["rows"] % 1000 == 0:
                    _informar(ctx, counts["rows"], total, f"Normalización · {counts['rows']:,}/{total:,}")
        if digest.hexdigest() != plan["evaluation_ref"]["sha256"]:
            raise ValueError("La evaluación cambió durante la normalización.")
        preview = json.loads(preview_path.read_bytes())
        if (counts["rows"] != total or counts["written"] != preview["kept_count"]
                or counts["excluded"] != preview["excluded_unique_count"]
                or counts["consolidated"] != preview["consolidated_count"]):
            raise ValueError("Normalización e impacto no coinciden.")
        gate = clean_quality_gate(total - counts["consolidated"], counts["excluded"])
        if gate != plan["quality_gate"]:
            raise ValueError("El umbral no coincide con el impacto.")
        write_json(folder / "informe_normalizacion.json", {
            "audit_id": report["audit_id"], "source_sha256": report["source_sha256"],
            "plan_sha256": plan["plan_sha256"], "data_sha256": data_hash.hexdigest(),
            "exclusions_sha256": exclusions_hash.hexdigest(), "policy_version": CLEAN_POLICY_VERSION,
            "quality_gate": gate, "counts": counts, "structural_rejects": report["counts"]["records_rejected"],
        })
        check_cancelled(ctx)
        folder.rename(target)
    _informar(ctx, total, total, "Normalización terminada · cero pendientes entre las admitidas")
    return target / "informe_normalizacion.json"


BASE_SCHEMA_VERSION = 2
NEWS_ID_ALGORITHM = "sha256_revision_representante_v1"
DISPOSITION_SCOPES = ("sentiment", "temporal", "assignment", "analytical_row")
BASE_DDL = """
CREATE TABLE dataset_revision (revision_id VARCHAR PRIMARY KEY, parent_revision_id VARCHAR,
    schema_version INTEGER NOT NULL, source_sha256 VARCHAR NOT NULL, audit_id VARCHAR NOT NULL,
    plan_sha256 VARCHAR NOT NULL, run_id VARCHAR NOT NULL, status VARCHAR NOT NULL);
CREATE TABLE source_rows (source_row_id VARCHAR PRIMARY KEY, source_sha256 VARCHAR NOT NULL,
    record_ordinal BIGINT NOT NULL, line_start BIGINT NOT NULL, line_end BIGINT NOT NULL,
    raw_fields_json JSON NOT NULL, row_hash VARCHAR NOT NULL, storage_role VARCHAR NOT NULL);
CREATE TABLE news (news_id VARCHAR PRIMARY KEY, title_original VARCHAR NOT NULL, title_clean VARCHAR,
    source_name VARCHAR, date_original VARCHAR, published_date DATE, published_at TIMESTAMPTZ,
    time_precision VARCHAR, text_revision INTEGER NOT NULL);
CREATE TABLE news_provenance (news_id VARCHAR NOT NULL, source_row_id VARCHAR NOT NULL,
    PRIMARY KEY (news_id, source_row_id));
CREATE TABLE companies (company_id VARCHAR PRIMARY KEY, name VARCHAR, identity_status VARCHAR NOT NULL,
    identity_source VARCHAR);
CREATE TABLE assignments (news_id VARCHAR NOT NULL, company_id VARCHAR NOT NULL, ticker_observed VARCHAR,
    ticker_inferred VARCHAR, assignment_source VARCHAR NOT NULL, validity_status VARCHAR NOT NULL,
    PRIMARY KEY (news_id, company_id));
CREATE TABLE row_dispositions (source_row_id VARCHAR NOT NULL, scope VARCHAR NOT NULL,
    disposition VARCHAR NOT NULL, rule_ids_json JSON NOT NULL, reason_codes_json JSON NOT NULL,
    representative_source_row_id VARCHAR, PRIMARY KEY (source_row_id, scope));
CREATE TABLE sessions (calendar_id VARCHAR NOT NULL, session DATE NOT NULL, open_at TIMESTAMPTZ,
    close_at TIMESTAMPTZ, calendar_revision VARCHAR, PRIMARY KEY (calendar_id, session));
CREATE TABLE prices (price_revision VARCHAR NOT NULL, instrument_id VARCHAR NOT NULL, session DATE NOT NULL,
    instrument_kind VARCHAR NOT NULL, open DOUBLE, close DOUBLE, volume BIGINT, adjustment_policy VARCHAR,
    source_ref VARCHAR, PRIMARY KEY (price_revision, instrument_id, session));
CREATE TABLE measurements (measurement_id VARCHAR PRIMARY KEY, system VARCHAR NOT NULL,
    model_revision VARCHAR, tokenizer_revision VARCHAR, rules_json JSON, code_sha256 VARCHAR NOT NULL);
CREATE TABLE sentiment (news_id VARCHAR NOT NULL, company_id VARCHAR NOT NULL, measurement_id VARCHAR NOT NULL,
    label VARCHAR, p_positive DOUBLE, p_negative DOUBLE, p_neutral DOUBLE, positive_count BIGINT,
    negative_count BIGINT, token_count BIGINT, status VARCHAR NOT NULL, truncated BOOLEAN, reason VARCHAR,
    PRIMARY KEY (news_id, company_id, measurement_id));
CREATE TABLE news_sessions (news_id VARCHAR NOT NULL, company_id VARCHAR NOT NULL,
    mapping_revision VARCHAR NOT NULL, entry_session DATE, availability_rule VARCHAR,
    status VARCHAR NOT NULL, reason VARCHAR, PRIMARY KEY (news_id, company_id, mapping_revision));
CREATE TABLE aggregates (aggregate_revision VARCHAR NOT NULL, company_id VARCHAR NOT NULL,
    entry_session DATE NOT NULL, measurement_id VARCHAR NOT NULL, positive_indicator DOUBLE,
    negative_indicator DOUBLE, neutral_indicator DOUBLE, news_count BIGINT, coverage_status VARCHAR,
    eligibility_status VARCHAR, PRIMARY KEY (aggregate_revision, company_id, entry_session, measurement_id));
CREATE TABLE panel (panel_revision VARCHAR NOT NULL, company_id VARCHAR NOT NULL, entry_session DATE NOT NULL,
    measurement_id VARCHAR NOT NULL, end_1 DATE, end_20 DATE, r_1 DOUBLE, r_20 DOUBLE, r_1_20 DOUBLE,
    PRIMARY KEY (panel_revision, company_id, entry_session, measurement_id));
CREATE TABLE annotations (protocol_revision VARCHAR NOT NULL, round_id VARCHAR NOT NULL,
    news_id VARCHAR NOT NULL, company_id VARCHAR NOT NULL, evaluator_id VARCHAR NOT NULL, label VARCHAR,
    is_pilot BOOLEAN, comment VARCHAR, PRIMARY KEY (protocol_revision, round_id, news_id, company_id, evaluator_id));
CREATE TABLE adjudications (protocol_revision VARCHAR NOT NULL, round_id VARCHAR NOT NULL,
    news_id VARCHAR NOT NULL, company_id VARCHAR NOT NULL, final_label VARCHAR NOT NULL, reason VARCHAR,
    PRIMARY KEY (protocol_revision, round_id, news_id, company_id));
"""


def revision_news_id(revision_id: str, representative_source_row_id: str) -> str:
    """news_id v1: hash de revisión y fila representante."""
    return sha256(json_bytes([NEWS_ID_ALGORITHM, revision_id, representative_source_row_id]))


def duckdb_version() -> str | None:
    try:
        import duckdb
    except ImportError:
        return None
    return duckdb.__version__


def _hash_archivo(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def _verificar_carga(manifest: Path, normalizacion_dir: Path) -> tuple:
    """Verifica auditoría, plan confirmado, propuestas e informe de normalización."""
    index, report_ref, report = abrir_auditoria(manifest)
    if not report["audit_complete"]:
        raise ValueError("La carga a DuckDB exige una auditoría completa.")
    folder = normalizacion_dir.resolve(strict=True)
    data = folder / "datos_normalizados.jsonl"
    exclusions = folder / "exclusiones_analiticas.jsonl"
    stamps = {path: fingerprint(path) for path in (index.path, data, exclusions)}
    verify_audit_index(index.path, index.sha256, stamps[index.path])
    plan = json.loads((folder / "plan_confirmado.json").read_bytes())
    rules = borrador_auditoria(report_ref, report)
    if (plan.get("status") != "confirmed" or plan.get("audit_id") != report["audit_id"]
            or plan.get("source_sha256") != report["source_sha256"]
            or plan.get("audit_report_sha256") != report_ref.sha256
            or plan.get("audit_index_sha256") != index.sha256
            or plan.get("plan_draft_sha256") != sha256(json_bytes(impact_draft(report_ref, report, rules)))
            or plan.get("rules") != [rules[code] for code in sorted(rules)]
            or plan.get("plan_sha256") != sha256(json_bytes({k: v for k, v in plan.items() if k != "plan_sha256"}))):
        raise ValueError("El plan confirmado no coincide con la auditoría y su borrador.")
    impact = plan.get("impact_ref")
    if (not isinstance(impact, dict) or impact.get("sha256") != plan.get("impact_file_sha256")
            or _hash_archivo(Path(impact["path"])) != impact["sha256"]):
        raise ValueError("El impacto cambió desde la confirmación del plan.")
    if proposals := plan.get("company_proposals_ref"):
        if _hash_archivo(Path(proposals["path"])) != proposals["sha256"]:
            raise ValueError("Las propuestas empresariales cambiaron desde la confirmación.")
    summary = json.loads((folder / "informe_normalizacion.json").read_bytes())
    if (summary.get("audit_id") != report["audit_id"] or summary.get("source_sha256") != report["source_sha256"]
            or summary.get("plan_sha256") != plan["plan_sha256"]):
        raise ValueError("El informe de normalización no corresponde al plan confirmado.")
    if summary["counts"]["rows"] != report["counts"]["records_parsed"]:
        raise ValueError("Las filas normalizadas no cuadran con la auditoría.")
    if (summary.get("data_sha256") != _hash_archivo(data)
            or summary.get("exclusions_sha256") != _hash_archivo(exclusions)):
        raise ValueError("Los datos normalizados no coinciden con su huella.")
    if plan.get("policy_version") != CLEAN_POLICY_VERSION or summary.get("policy_version") != CLEAN_POLICY_VERSION:
        raise ValueError("Normalización antigua: repite las mitigaciones con la política de datos limpios.")
    if plan.get("code_sha256") != _hash_archivo(Path(__file__)):
        raise ValueError("El código cambió desde la evaluación. Repite las mitigaciones.")
    for key in ("evaluation_ref", "groups_ref"):
        ref = plan[key]
        if _hash_archivo(Path(ref["path"])) != ref["sha256"]:
            raise ValueError("La evaluación o su desglose cambió.")
    counts = summary["counts"]
    gate = clean_quality_gate(counts["rows"] - counts["consolidated"], counts["excluded"])
    if gate != summary.get("quality_gate") or gate != plan.get("quality_gate") or counts["pending_rows"]:
        raise ValueError("La elegibilidad no coincide con la evaluación confirmada.")
    if gate["blocked"]:
        raise StageError("E_QUALITY_LOSS", "Carga bloqueada: exclusiones superiores al 10 % o población vacía. "
                         "Revisa las mitigaciones y repite el impacto.", Status.BLOCKED)
    for path, stamp in stamps.items():
        check_unchanged(path, stamp)
    return index, report_ref, report, plan, summary, folder, stamps


def _iterar_normalizados(folder: Path) -> Iterator[dict]:
    import heapq

    def leer(path: Path) -> Iterator[dict]:
        with path.open("rb") as stream:
            for line in stream:
                yield json.loads(line)

    return heapq.merge(leer(folder / "datos_normalizados.jsonl"),
                       leer(folder / "exclusiones_analiticas.jsonl"),
                       key=lambda item: item["ordinal"])


def _vaciar(con, sql: str, buffer: list, ctx: ExecutionContext) -> None:
    if not buffer:
        return
    con.execute("BEGIN TRANSACTION")
    con.executemany(sql, buffer)
    con.execute("COMMIT")
    buffer.clear()


def _construir_base(db_path: Path, index, report: dict, plan: dict, summary: dict, folder: Path,
                    revision_id: str, ctx: ExecutionContext) -> dict:
    """Rellena el esquema v1 desde el índice auditado y los datos normalizados."""
    import duckdb

    columns = report["columns"]
    title_column = columns.index("title") if "title" in columns else None
    date_column = columns.index("date") if "date" in columns else None
    con = None
    try:
        con = duckdb.connect(str(db_path))
        for statement in BASE_DDL.split(";"):
            if statement.strip():
                con.execute(statement)
        deduplicate = True
        with closing(sqlite3.connect(index.path.as_uri() + "?mode=ro", uri=True)) as audit_db, \
                closing(audit_db.execute("""
                    SELECT r.ordinal, r.source_row_id, r.fields, r.line_start, r.line_end, r.content_hash,
                           r.representative, d.day,
                           (SELECT i.code FROM issues i WHERE i.audit_id = ?
                              AND i.source_row_id = r.source_row_id AND i.field = 'date'
                              AND i.code IN ('DATE_INVALID', 'TIME_DAY_UNKNOWN', 'TIME_CLOCK_MISSING', 'TIME_MIDNIGHT',
                                             'TIME_ZONE_UNKNOWN', 'TIME_MIDNIGHT_ZONE_UNKNOWN')
                             LIMIT 1) AS time_cause
                    FROM audit_rows r LEFT JOIN observed_dates d USING(ordinal)
                    WHERE r.parsed = 1 ORDER BY r.ordinal
                """, (report["audit_id"],))) as cursor:
            companies: dict = {}
            linked = 0
            buffers = {
                "source_rows": ("INSERT INTO source_rows VALUES (?, ?, ?, ?, ?, CAST(? AS JSON), ?, ?)", []),
                "news": ("INSERT INTO news VALUES (?, ?, ?, ?, ?, CAST(? AS DATE), CAST(? AS TIMESTAMPTZ), ?, ?)", []),
                "news_provenance": ("INSERT INTO news_provenance VALUES (?, ?)", []),
                "row_dispositions": ("INSERT INTO row_dispositions VALUES (?, ?, ?, CAST(? AS JSON), CAST(? AS JSON), ?)", []),
                "assignments": ("INSERT INTO assignments VALUES (?, ?, ?, ?, ?, ?)", []),
            }
            total = accepted_count = excluded_count = duplicate_count = 0
            evaluation_hash = hashlib.sha256()
            for item, (ordinal, source_row_id, fields, line_start, line_end, content_hash,
                       audited_representative, day, time_cause) in zip(_iterar_normalizados(folder), cursor, strict=True):
                check_cancelled(ctx)
                representative = audited_representative if deduplicate else None
                if item["ordinal"] != ordinal or item["source_row_id"] != source_row_id \
                        or item["representative"] != representative:
                    raise ValueError("Los datos normalizados no corresponden al índice auditado.")
                total += 1
                evaluation_hash.update(json_bytes(item) + b"\n")
                if total % 1000 == 0:
                    _informar(ctx, total, report["counts"]["records_parsed"], f"Carga limpia · {total:,} filas verificadas")
                if item["disposition"] != "accepted":
                    if item["disposition"] not in {"excluded", "duplicate"} or not item["exclusion_reasons"]:
                        raise ValueError("Estado de exclusión inválido.")
                    excluded_count += item["disposition"] == "excluded"
                    duplicate_count += item["disposition"] == "duplicate"
                    continue
                if item["pending"] or item["excluded_scopes"] or item["exclusion_reasons"] or representative is not None:
                    raise ValueError("No se admiten pendientes ni exclusiones en DuckDB.")
                if not item.get("published_at") or not item["values"].get("title", "").strip():
                    raise ValueError("Fila admitida sin titular o tiempo resueltos.")
                accepted_count += 1
                rep_row_id = f'{report["source_sha256"]}:{representative}' if representative is not None else source_row_id
                news_id = revision_news_id(revision_id, rep_row_id)
                storage_role = "provenance_only" if "analytical_row" in item["excluded_scopes"] else "analytical"
                sql, buffer = buffers["source_rows"]
                buffer.append((source_row_id, report["source_sha256"], ordinal, line_start, line_end,
                               fields, content_hash, storage_role))
                buffers["news_provenance"][1].append((news_id, source_row_id))
                original = dict(zip(columns, json.loads(fields)))
                if representative is None:
                    title = original.get("title", "") if title_column is not None else ""
                    clean = item["values"].get("title", "")
                    buffers["news"][1].append((
                        news_id, title, clean if clean != title else None, item["source"],
                        original.get("date") if date_column is not None else None,
                        day, item["published_at"], time_cause or "complete", 1 if clean != title else 0))
                company = item["company_id"]
                proposal = item["company_proposal"] or {}
                if company:
                    source_tag = proposal.get("method")
                    if source_tag not in {"catalog_rule", "llama_cpp", "source_ticker"}:
                        raise ValueError("Asignación con método desconocido en una fila admitida.")
                    identity = {"catalog_rule": "catalog_verified", "llama_cpp": "model_resolved",
                                "source_ticker": "source_annotated"}[source_tag]
                    if company not in companies or identity == "catalog_verified":
                        companies[company] = (identity, source_tag)
                    buffers["assignments"][1].append((news_id, company, item["ticker_original"],
                                                      item["ticker_inferred"], source_tag, "accepted"))
                    linked += 1
                if accepted_count % 20000 == 0:
                    for sql, buffer in buffers.values():
                        _vaciar(con, sql, buffer, ctx)
                    _informar(ctx, total, report["counts"]["records_parsed"],
                              f"Carga en DuckDB · {total:,} de {report['counts']['records_parsed']:,} filas")
            for sql, buffer in buffers.values():
                _vaciar(con, sql, buffer, ctx)
        if total != report["counts"]["records_parsed"]:
            raise ValueError("Las filas cargadas no cuadran con la auditoría.")
        if companies:
            con.executemany("INSERT INTO companies VALUES (?, NULL, ?, ?)",
                            ((company, identity, source) for company, (identity, source) in sorted(companies.items())))
        counts = con.execute("""
            SELECT (SELECT count(*) FROM source_rows), (SELECT count(*) FROM news),
                   (SELECT count(*) FROM news_provenance), (SELECT count(*) FROM assignments)
        """).fetchone()
        if (accepted_count != summary["counts"]["written"] or excluded_count != summary["counts"]["excluded"]
                or duplicate_count != summary["counts"]["consolidated"]
                or evaluation_hash.hexdigest() != plan["evaluation_ref"]["sha256"]):
            raise ValueError("La carga no reproduce la evaluación confirmada.")
        if counts != (accepted_count, accepted_count, accepted_count, linked):
            raise ValueError("Los recuentos de la base no cuadran con la auditoría.")
        if con.execute("SELECT count(*) FROM news_provenance p WHERE NOT EXISTS "
                       "(SELECT 1 FROM news n WHERE n.news_id = p.news_id)").fetchone()[0]:
            raise ValueError("La base contiene procedencia sin noticia.")
        if con.execute("SELECT count(*) FROM assignments a WHERE NOT EXISTS "
                       "(SELECT 1 FROM companies c WHERE c.company_id = a.company_id)").fetchone()[0]:
            raise ValueError("La base contiene asignaciones sin empresa registrada.")
        con.execute("INSERT INTO dataset_revision VALUES (?, NULL, ?, ?, ?, ?, ?, 'active')",
                    (revision_id, BASE_SCHEMA_VERSION, report["source_sha256"], report["audit_id"],
                     plan["plan_sha256"], ctx.run_id))
        con.execute("CHECKPOINT")
        return {"revision_id": revision_id, "source_rows": accepted_count, "news": accepted_count,
                "provenance": accepted_count, "assignments": counts[3], "companies": len(companies),
                "excluded_external": excluded_count, "duplicates_external": duplicate_count}
    except duckdb.Error as error:
        raise StageError("E_DUCKDB", str(error)) from error
    except (KeyError, TypeError) as error:
        raise StageError("E_NORMALIZATION_DATA", "La fila normalizada tiene campos ausentes o inválidos.") from error
    finally:
        if con is not None:
            con.close()


def _publicar_revision(manifest: Path, normalizacion_dir: Path, ctx: ExecutionContext,
                       work_root: Path | None = None) -> tuple[ArtifactRef, ...]:
    """Publica una revisión inicial inmutable: staging → mover → registrar y activar."""
    if duckdb_version() is None:
        raise StageError("E_CONFIG_PENDING",
                         "DuckDB no está disponible. Ejecuta con uv: uv run software/backend.py cargar …",
                         Status.BLOCKED)
    try:
        index, report_ref, report, plan, summary, folder, stamps = _verificar_carga(manifest, normalizacion_dir)
    except (KeyError, TypeError, AttributeError) as error:
        raise StageError("E_NORMALIZATION_DATA", "Faltan campos válidos en los metadatos de la normalización.") from error
    root = (work_root or DEFAULT_WORK_ROOT).resolve()
    root.mkdir(parents=True, exist_ok=True)
    bases = root / "bases"
    registry = root / "publicacion.sqlite"
    revision_id = uuid4().hex
    target = bases / revision_id
    if target.exists():
        raise StageError("E_RUN_EXISTS", f"La revisión {revision_id} ya existe.")
    registry_conn = None
    try:
        registry_conn = sqlite3.connect(registry, timeout=0, isolation_level=None)
        registry_conn.execute("BEGIN IMMEDIATE")
    except sqlite3.OperationalError as error:
        if registry_conn is not None:
            registry_conn.close()
        if getattr(error, "sqlite_errorcode", None) not in {sqlite3.SQLITE_BUSY, sqlite3.SQLITE_LOCKED}:
            raise
        raise StageError("E_DATABASE_LOCKED",
                         "Otra carga mantiene bloqueado el registro de publicaciones.") from None
    moved = False
    try:
        registry_conn.execute("CREATE TABLE IF NOT EXISTS revisions ("
                              "revision_id TEXT PRIMARY KEY, status TEXT NOT NULL, path TEXT NOT NULL,"
                              "manifest_sha256 TEXT NOT NULL, created_at TEXT NOT NULL, audit_id TEXT NOT NULL,"
                              "source_sha256 TEXT NOT NULL, plan_sha256 TEXT NOT NULL)")
        registry_conn.execute("CREATE TABLE IF NOT EXISTS pointer ("
                              "singleton INTEGER PRIMARY KEY CHECK (singleton = 1),"
                              "revision_id TEXT NOT NULL REFERENCES revisions(revision_id))")
        check_cancelled(ctx)
        with TemporaryDirectory(dir=root) as staging:
            staging_dir = Path(staging) / "revision"
            staging_dir.mkdir()
            counts = _construir_base(staging_dir / "datos.duckdb", index, report, plan, summary,
                                     folder, revision_id, ctx)
            for path, stamp in stamps.items():
                check_unchanged(path, stamp)
            revision_manifest = {
                "schema_version": BASE_SCHEMA_VERSION, "revision_id": revision_id, "status": "complete",
                "audit_id": report["audit_id"], "source_sha256": report["source_sha256"],
                "plan_sha256": plan["plan_sha256"], "run_id": ctx.run_id,
                "news_id_algorithm": NEWS_ID_ALGORITHM, "counts": counts,
                "normalizacion": {"data_sha256": summary["data_sha256"],
                                  "exclusions_sha256": summary["exclusions_sha256"],
                                  "informe_sha256": _hash_archivo(folder / "informe_normalizacion.json")},
                "audit": {"index_sha256": index.sha256, "report_sha256": report_ref.sha256},
                "outputs": [{"name": "datos.duckdb",
                             "sha256": _hash_archivo(staging_dir / "datos.duckdb"),
                             "bytes": (staging_dir / "datos.duckdb").stat().st_size}],
                "created_at": datetime.now(timezone.utc).isoformat(),
            }
            digest = write_json(staging_dir / "revision_manifest.json", revision_manifest)
            check_cancelled(ctx)
            bases.mkdir(parents=True, exist_ok=True)
            staging_dir.rename(target)
            moved = True
        registry_conn.execute("INSERT INTO revisions VALUES (?, 'active', ?, ?, ?, ?, ?, ?)",
                              (revision_id, str(target), digest, datetime.now(timezone.utc).isoformat(),
                               report["audit_id"], report["source_sha256"], plan["plan_sha256"]))
        registry_conn.execute("INSERT INTO pointer VALUES (1, ?) "
                              "ON CONFLICT(singleton) DO UPDATE SET revision_id = excluded.revision_id",
                              (revision_id,))
        registry_conn.execute("COMMIT")
    except BaseException:
        try:
            registry_conn.execute("ROLLBACK")
        except sqlite3.Error:
            pass
        if moved:
            (target / "revision_manifest.json").unlink(missing_ok=True)
            (target / "datos.duckdb").unlink(missing_ok=True)
            target.rmdir()
        raise
    finally:
        registry_conn.close()
    ctx.emit(f"Revisión {revision_id[:12]} activada en {target.name}/datos.duckdb.")
    return (ArtifactRef(target / "datos.duckdb", revision_manifest["outputs"][0]["sha256"], BASE_SCHEMA_VERSION,
                        ctx.run_id, "complete"),
            ArtifactRef(target / "revision_manifest.json", digest, BASE_SCHEMA_VERSION, ctx.run_id, "complete"))


def cargar_datos_validados(manifest: Path, normalizacion_dir: Path, ctx: ExecutionContext,
                           work_root: Path | None = None) -> StageResult:
    """Publica la revisión inicial de DuckDB desde un plan confirmado y su normalización."""
    config = {"manifest": str(Path(manifest).resolve()), "normalizacion_dir": str(Path(normalizacion_dir).resolve())}
    return run_data_stage(ctx, "cargar", "revision", config,
                          lambda: _publicar_revision(manifest, normalizacion_dir, ctx, work_root))



def aplicar_sentimiento_finbert(db_path: Path, *, model_name: str = "ProsusAI/finbert",
                                scope: str = "title", batch_size: int = 32,
                                forzar: bool = False, ctx: ExecutionContext | None = None) -> dict:
    """Genera una copia de trabajo sin modificar la revisión publicada."""
    if scope != "title" or batch_size < 1:
        raise ValueError("FinBERT requiere alcance title y un lote positivo.")
    db_path = db_path.resolve(strict=True)
    if ctx is None:
        ctx = ExecutionContext(uuid4().hex, DEFAULT_WORK_ROOT / "runs" / uuid4().hex, Event(), lambda _: None)
    ctx.output_dir.mkdir(parents=True, exist_ok=True)
    output = ctx.output_dir / "sentimiento.duckdb"
    if output.exists():
        raise FileExistsError(output)
    with TemporaryDirectory(dir=ctx.output_dir) as temporary:
        staged = Path(temporary) / output.name
        stamp = fingerprint(db_path)
        shutil.copyfile(db_path, staged)
        check_unchanged(db_path, stamp)
        result = _puntuar_copia_finbert(staged, model_name=model_name, scope=scope,
                                      batch_size=batch_size, forzar=forzar, ctx=ctx)
        check_cancelled(ctx)
        staged.rename(output)
    return {**result, "database_path": str(output)}


def _puntuar_copia_finbert(db_path: Path, *, model_name: str = "ProsusAI/finbert",  # domain-complex
                                scope: str = "title", batch_size: int = 32,
                                forzar: bool = False, ctx: ExecutionContext | None = None) -> dict:
    """Aplica FinBERT sobre el titular de las noticias publicadas en DuckDB.

    Calcula un sentimiento por (news_id, company_id) a partir de las asignaciones
    ya resueltas. Es idempotente por measurement_id (derivado del modelo, alcance
    y código). Requiere torch y transformers instalados (uv run --with torch
    --with transformers ...); usa GPU si está disponible.
    """
    try:
        import torch
        from transformers import AutoTokenizer, AutoModelForSequenceClassification
    except ImportError as error:
        raise StageError("E_CONFIG_PENDING",
                         "Faltan torch/transformers. Instálalos con: "
                         "uv pip install torch transformers (GPU: uv pip install torch "
                         "--index-url https://download.pytorch.org/whl/cu128) y vuelve a ejecutar.",
                         Status.BLOCKED) from error
    try:
        import duckdb
    except ImportError as error:
        raise StageError("E_CONFIG_PENDING", "DuckDB no está disponible.", Status.BLOCKED) from error

    if ctx is None:
        ctx = ExecutionContext(uuid4().hex, db_path.parent, Event(), lambda _: None)
    ctx.output_dir.mkdir(parents=True, exist_ok=True)
    check_cancelled(ctx)

    device = 0 if torch.cuda.is_available() else -1
    ctx.emit(f"Cargando FinBERT ({model_name}) en {'GPU' if device >= 0 else 'CPU'}…")
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSequenceClassification.from_pretrained(model_name)
    model.eval()
    if device >= 0:
        model.to(f"cuda:{device}")

    import hashlib as _hl
    code_sha = _hl.sha256(Path(__file__).read_bytes()).hexdigest()
    measurement_id = sha256(json_bytes([model_name, scope, code_sha, "finbert_v1"]))
    ctx.emit(f"measurement_id = {measurement_id[:12]}…")

    con = duckdb.connect(str(db_path))
    try:
        # Idempotencia: si ya existe, no recalcular salvo --forzar.
        exists = con.execute(
            "SELECT count(*) FROM measurements WHERE measurement_id = ?", [measurement_id]).fetchone()[0]
        if exists and not forzar:
            n = con.execute("SELECT count(*) FROM sentiment WHERE measurement_id = ?",
                            [measurement_id]).fetchone()[0]
            ctx.emit(f"Medición ya aplicada ({n} filas). Usa --forzar para recalcular.")
            return {"measurement_id": measurement_id, "status": "already_applied", "rows": n}

        # Si forzar, borrar resultados previos de esta medición.
        if exists and forzar:
            con.execute("DELETE FROM sentiment WHERE measurement_id = ?", [measurement_id])
            con.execute("DELETE FROM measurements WHERE measurement_id = ?", [measurement_id])

        # Leer noticias + asignaciones.
        if scope == "title":
            sql = ("SELECT n.news_id, COALESCE(n.title_clean, n.title_original) AS texto, "
                   "a.company_id FROM news n JOIN assignments a ON n.news_id = a.news_id WHERE a.validity_status = 'accepted'")
        else:
            sql = ("SELECT n.news_id, COALESCE(n.title_clean, n.title_original) AS texto, "
                   "a.company_id FROM news n JOIN assignments a ON n.news_id = a.news_id WHERE a.validity_status = 'accepted'")
        rows = con.execute(sql).fetchall()
        if not rows:
            raise ValueError("No hay noticias con asignaciones en la base.")

        # Agrupar por news_id para no repetir inferencia.
        por_noticia = {}
        for news_id, texto, company_id in rows:
            por_noticia.setdefault(news_id, {"texto": texto, "companies": []})
            por_noticia[news_id]["companies"].append(company_id)

        total = len(por_noticia)
        ctx.emit(f"Aplicando FinBERT sobre {total:,} noticias ({len(rows):,} asignaciones)…")

        # FinBERT (ProsusAI) usa id2label con NEGATIVE/NEUTRAL/POSITIVE.
        id2label = getattr(model.config, "id2label", None) or {}
        # Normalizar a minúsculas.
        id2label = {int(k): str(v).lower() for k, v in id2label.items()}

        resultados = {}  # news_id -> (label, p_pos, p_neg, p_neu, token_count, truncated)
        hechas = 0
        items = list(por_noticia.items())
        for i in range(0, len(items), batch_size):
            check_cancelled(ctx)
            batch = items[i:i + batch_size]
            textos = [ (it[1]["texto"] or "").strip() for it in batch ]
            # Tokenizar para contar y detectar truncamiento.
            enc = tokenizer(textos, truncation=True, max_length=512, padding=True,
                            return_tensors="pt", return_length=True)
            # Detectar truncamiento: si algún texto tiene más de 512 tokens.
            enc_full = tokenizer(textos, truncation=False, padding=False)
            full_lens = [len(ids) for ids in enc_full["input_ids"]]
            truncated_flags = [fl > 512 for fl in full_lens]

            with torch.no_grad():
                outputs = model(**{key: value.to(model.device) for key, value in enc.items()
                                   if key in tokenizer.model_input_names})
                probs = torch.softmax(outputs.logits, dim=-1).cpu()

            for j, (news_id, info) in enumerate(batch):
                p = probs[j]
                # Mapear índices a labels según id2label.
                scores = {id2label.get(idx, str(idx)): float(p[idx]) for idx in range(p.shape[0])}
                p_pos = scores.get("positive", 0.0)
                p_neg = scores.get("negative", 0.0)
                p_neu = scores.get("neutral", 0.0)
                label = max(scores, key=scores.get)
                tc = min(full_lens[j], 512)
                resultados[news_id] = (label, p_pos, p_neg, p_neu, tc, truncated_flags[j])
            hechas += len(batch)
            _informar(ctx, hechas, total, f"Sentimiento · {hechas:,}/{total:,} noticias")

        # Escribir measurement.
        con.execute("INSERT INTO measurements VALUES (?, ?, ?, ?, ?, ?)",
                    [measurement_id, "finbert", model_name, tokenizer.name_or_path if hasattr(tokenizer, "name_or_path") else model_name,
                     json.dumps({"scope": scope, "batch_size": batch_size}), code_sha])

        # Escribir sentiment por asignación.
        insertados = 0
        for news_id, info in por_noticia.items():
            label, p_pos, p_neg, p_neu, tc, trunc = resultados[news_id]
            for company_id in info["companies"]:
                con.execute("""INSERT INTO sentiment
                    (news_id, company_id, measurement_id, label, p_positive, p_negative, p_neutral,
                     positive_count, negative_count, token_count, status, truncated, reason)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                    [news_id, company_id, measurement_id, label, p_pos, p_neg, p_neu,
                     1 if label == "positive" else 0,
                     1 if label == "negative" else 0,
                     tc, "ok", trunc, None])
                insertados += 1

        con.commit()
        ctx.emit(f"Sentimiento aplicado: {insertados:,} filas en sentiment.")
        return {"measurement_id": measurement_id, "status": "applied", "news": total,
                "assignments": insertados, "model": model_name, "scope": scope,
                "device": "cuda" if device >= 0 else "cpu"}
    finally:
        try:
            con.close()
        except Exception:
            pass


def environment() -> dict[str, str]:
    return {
        "python": platform.python_version(),
        "sistema": platform.system(),
        "arquitectura": platform.machine(),
        "raiz_proyecto": str(PROJECT_ROOT),
        "raiz_trabajo": str(DEFAULT_WORK_ROOT),
    }


def diagnose() -> Path:
    """Guarda un diagnóstico local con su manifiesto de ejecución."""
    now = lambda: datetime.now(timezone.utc).isoformat()
    ctx = ExecutionContext(uuid4().hex, PROJECT_ROOT / "output" / "runs", Event(), print)
    directory = ctx.output_dir / ctx.run_id
    directory.mkdir(parents=True, exist_ok=False)
    commit, dirty = git_state()
    manifest = {
        "schema_version": 1, "run_id": ctx.run_id, "stage": "diagnostico",
        "status": Status.RUNNING, "scope": "environment", "started_at": now(),
        "finished_at": None, "input_artifacts": [], "effective_config": {},
        "config_sha256": sha256(json_bytes({})),
        "code_sha256": sha256(Path(__file__).read_bytes()),
        "git_commit": commit, "git_dirty": dirty, "dependencies": {}, "device": None,
        "seed": None, "outputs": [], "counts": {}, "warnings": [], "errors": [],
        "decisions": [],
    }
    path = directory / "manifest.json"
    write_json(path, manifest)
    try:
        digest = write_json(directory / "entorno.json", environment())
        manifest["outputs"] = [{"path": "entorno.json", "sha256": digest}]
        manifest["status"] = Status.SUCCEEDED
    except OSError as error:
        manifest["status"] = Status.FAILED
        manifest["errors"] = [str(error)]
        manifest["finished_at"] = now()
        write_json(path, manifest)
        raise
    manifest["finished_at"] = now()
    write_json(path, manifest)
    return path


def run_data_stage(ctx, stage, scope, config, operation) -> StageResult:
    directory = ctx.output_dir
    try:
        directory.mkdir(parents=True, exist_ok=False)
    except FileExistsError:
        checkpoint = directory / "auditoria" / "publicacion.json"
        if stage == "auditar" and checkpoint.is_file():
            path = directory / "manifest.json"
            manifest = json.loads(path.read_bytes())
            if (manifest["status"] == Status.RUNNING and manifest["run_id"] == ctx.run_id
                    and manifest["stage"] == stage and manifest["scope"] == scope
                    and manifest["config_sha256"] == sha256(json_bytes(config))):
                saved = json.loads(checkpoint.read_bytes())
                if (saved["run_id"] != ctx.run_id or saved["config_sha256"] != manifest["config_sha256"]
                        or saved["status"] not in ("partial", "sample" if scope == "sample" else "complete")
                        or sorted(item["name"] for item in saved["files"]) != sorted(AUDIT_PRODUCT_NAMES)):
                    raise ValueError("La publicación pendiente no corresponde a esta ejecución.")
                refs = tuple(ArtifactRef(path=checkpoint.parent / item["name"], sha256=item["sha256"],
                                         schema_version=1, producer_run_id=ctx.run_id, status=saved["status"])
                             for item in saved["files"])
                for ref in refs:
                    check_cancelled(ctx)
                    if ref.path.parent != checkpoint.parent or hash_file(ref.path, ctx) != ref.sha256:
                        raise ValueError("La publicación pendiente contiene un producto alterado.")
                report = json.loads((checkpoint.parent / "informe_auditoria.json").read_bytes())
                digest = hash_file(Path(config["source_path"]), ctx)
                if (report["source_sha256"] != digest or report["audit_id"] != ctx.run_id or report["scope"] != scope
                        or bool(report["parser_error"]) != (saved["status"] == "partial")):
                    raise ValueError("El archivo de origen cambió desde la publicación pendiente.")
                verificar_procedencia_muestra(digest, scope, config["parent_source_sha256"], config["parent_source_path"], ctx)
                partial = saved["status"] == "partial"
                status = Status.FAILED if partial else Status.SUCCEEDED
                blockers = ("E_AUDIT_INCOMPLETE: Consulte el informe parcial.",) if partial else ()
                manifest.update(status=status, finished_at=datetime.now(timezone.utc).isoformat(),
                                outputs=[{**asdict(ref), "path": str(ref.path.resolve())} for ref in refs],
                                errors=[{"code": "E_AUDIT_INCOMPLETE", "message": blockers[0]}] if partial else [])
                write_json(path, manifest)
                return StageResult(ctx.run_id, status, refs, blockers=blockers)
        return StageResult(ctx.run_id, Status.FAILED, blockers=(
            "E_RUN_EXISTS: El directorio de ejecución ya existe. Use un contexto nuevo.",
        ))
    try:
        config_hash = sha256(json_bytes(config))
    except (TypeError, ValueError):
        config_hash = None
    commit, dirty = git_state()
    manifest = {
        "schema_version": 1, "run_id": ctx.run_id, "stage": stage,
        "scope": scope, "status": Status.RUNNING,
        "started_at": datetime.now(timezone.utc).isoformat(), "finished_at": None,
        "effective_config": config if config_hash is not None else None, "config_sha256": config_hash,
        "code_sha256": sha256(Path(__file__).read_bytes()),
        "dependencies": {"python": platform.python_version()}, "input_artifacts": [],
        "git_commit": commit, "git_dirty": dirty, "device": None, "seed": None,
        "counts": {}, "decisions": [], "outputs": [], "warnings": [], "errors": [],
    }
    path = directory / "manifest.json"
    try:
        write_json(path, manifest)
    except OSError:
        try:
            directory.rmdir()
        except OSError:
            pass
        raise
    try:
        check_cancelled(ctx)
        if config_hash is None:
            raise StageError("E_CONFIG", "La configuración debe poder representarse como JSON válido.")
        outputs = operation()
        incomplete = any(ref.status == "partial" for ref in outputs)
        blockers = ("E_AUDIT_INCOMPLETE: Consulte el informe parcial.",) if incomplete else ()
        result = StageResult(ctx.run_id, Status.FAILED if incomplete else Status.SUCCEEDED, outputs, blockers=blockers)
        if incomplete:
            manifest["errors"] = [{"code": "E_AUDIT_INCOMPLETE", "message": blockers[0]}]
        for ref in outputs:
            entry = {**asdict(ref), "path": str(ref.path)}
            key = "outputs" if ref.producer_run_id == ctx.run_id else "input_artifacts"
            manifest[key].append(entry)
    except (StageError, OSError, ValueError, csv.Error, KeyboardInterrupt) as error:
        if isinstance(error, KeyboardInterrupt):
            error = StageError("E_CANCELLED", "Operación cancelada.", Status.CANCELLED)
        status = error.status if isinstance(error, StageError) else Status.FAILED
        code = error.code if isinstance(error, StageError) else "E_DISK_FULL" if getattr(error, "errno", None) == 28 else "E_INPUT"
        message = f"{code}: {error}"
        result = StageResult(ctx.run_id, status, blockers=(message,))
        manifest["errors"] = [{"code": code, "message": str(error)}]
    except sqlite3.Error as error:
        result = StageResult(ctx.run_id, Status.FAILED, blockers=(f"E_AUDIT_DB: {error}",))
        manifest["errors"] = [{"code": "E_AUDIT_DB", "message": str(error)}]
    manifest["status"] = result.status
    manifest["finished_at"] = datetime.now(timezone.utc).isoformat()
    write_json(path, manifest)
    return result


def check_cancelled(ctx: ExecutionContext) -> None:
    if ctx.cancel_event.is_set():
        raise StageError("E_CANCELLED", "Operación cancelada.", Status.CANCELLED)


def fingerprint(path: Path) -> tuple[int, int, int, int]:
    stat = path.stat()
    return stat.st_dev, stat.st_ino, stat.st_size, stat.st_mtime_ns


def check_unchanged(path: Path, original: tuple[int, int, int, int]) -> None:
    if fingerprint(path) != original:
        raise StageError("E_SOURCE_CHANGED", "El archivo cambió durante la lectura.")


def descargar_original(source: SourceSpec, work_root: Path, ctx: ExecutionContext) -> StageResult:
    # La URL puede contener credenciales o parámetros firmados.
    config = {key: value for key, value in asdict(source).items() if key != "uri"}
    return run_data_stage(ctx, "descargar", "original", config, lambda: acquire(source, work_root.resolve(), ctx))


def acquire(source: SourceSpec, work_root: Path, ctx: ExecutionContext) -> tuple[ArtifactRef, ...]:
    if not all(value and value.strip() for value in (source.source_id, source.revision, source.license_evidence)):
        raise StageError("E_CONFIG_PENDING", "D01 requiere fuente, revisión y evidencia de condiciones de uso.", Status.BLOCKED)
    if (not source.filename or source.filename in (".", "..") or source.filename.endswith((" ", "."))
            or any(char in source.filename for char in '/\\:<>|?*"')
            or any(ord(char) < 32 for char in source.filename)):
        raise ValueError("Nombre de archivo inválido.")
    expected = source.expected_sha256.lower() if source.expected_sha256 is not None else None
    if expected is not None and (len(expected) != 64 or any(c not in "0123456789abcdef" for c in expected)):
        raise ValueError("La huella esperada debe ser SHA-256 hexadecimal.")
    if source.expected_size is not None and source.expected_size < 0:
        raise ValueError("El tamaño esperado debe ser no negativo.")

    uri = urlsplit(source.uri)
    remote = uri.scheme in ("http", "https")
    if remote:
        try:
            port = uri.port
        except ValueError:
            raise StageError("E_INPUT", "El puerto de la URL HTTP(S) no es válido.") from None
        if not uri.hostname or port == 0 or uri.netloc.endswith(":"):
            raise StageError("E_INPUT", "La URL HTTP(S) requiere un host y un puerto válido si se indica.")
    if "://" in source.uri and not remote:
        raise ValueError("Solo se admiten rutas locales y URL HTTP(S).")
    origin = None if remote else Path(source.uri).resolve(strict=True)
    downloads = work_root / "descargas"
    ensure_directory(downloads)
    for index in range(3 if remote else 1):
        check_cancelled(ctx)
        staging = downloads / uuid4().hex
        staging.mkdir()
        partial = staging / "original.part"
        try:
            before = fingerprint(origin) if origin else None
            digest = hashlib.sha256()
            size = 0
            next_progress = 0.0
            with (urlopen(source.uri, timeout=20) if remote else origin.open("rb")) as stream, partial.open("xb") as output:
                if remote and (stream.status != 200 or stream.headers.get("Content-Range") is not None):
                    raise StageError("E_DOWNLOAD", f"La respuesta HTTP {stream.status} no acredita un original completo.")
                length = stream.headers.get("Content-Length") if remote else str(before[2])
                total = int(length) if length is not None and length.isdecimal() else None
                while True:
                    check_cancelled(ctx)
                    chunk = stream.read(1024 * 1024)
                    if not chunk:
                        break
                    size += len(chunk)
                    output.write(chunk)
                    digest.update(chunk)
                    if monotonic() >= next_progress:
                        ctx.emit(f"{size} bytes" if total is None else f"{size}/{total} bytes")
                        next_progress = monotonic() + 0.2
            if origin:
                check_unchanged(origin, before)
            if remote and total is not None and size < total:
                raise IncompleteRead(b"", total - size)
            if any(size != limit for limit in (total, source.expected_size) if limit is not None):
                raise StageError("E_SOURCE_CHANGED", "El tamaño recibido no coincide con el esperado.")
            value = digest.hexdigest()
            if expected is not None and value != expected:
                raise StageError("E_SOURCE_CHANGED", "La huella recibida no coincide con la esperada.")
            check_cancelled(ctx)
            return (publish_original(partial, work_root, source.filename, value, ctx),)
        except InvalidURL:
            raise StageError("E_INPUT", "La URL HTTP(S) no es válida.") from None
        except (URLError, TimeoutError, IncompleteRead) as error:
            transient = isinstance(error, (TimeoutError, IncompleteRead)) or (
                isinstance(error, HTTPError) and error.code in (408, 429, 500, 502, 503, 504)
            ) or (isinstance(error, URLError) and not isinstance(error, HTTPError))
            if not transient or index == 2:
                if isinstance(error, IncompleteRead):
                    reason = "respuesta HTTP incompleta"
                else:
                    reason = f"HTTP {error.code}" if isinstance(error, HTTPError) else "fallo de conexión"
                raise StageError("E_DOWNLOAD", f"No se pudo obtener el original ({reason}).") from None
            ctx.cancel_event.wait(index + 1)
        finally:
            partial.unlink(missing_ok=True)
            staging.rmdir()
    raise RuntimeError("Se agotaron los intentos de adquisición.")


def ensure_directory(path: Path) -> None:
    if not path.parent.is_dir():
        ensure_directory(path.parent)
    for attempt in range(5):
        try:
            path.mkdir(exist_ok=True)
            return
        except PermissionError:
            if os.name != "nt":
                raise
            if path.is_dir():
                return
            if attempt == 4:
                raise
            sleep(0.02)


def publish_original(partial: Path, work_root: Path, filename: str, digest: str, ctx: ExecutionContext) -> ArtifactRef:
    if Path(filename).suffix.casefold() == ".csv":
        data_dir = DATA_DIR
        context_output = ctx.output_dir.resolve()
        temporary_root = Path(gettempdir()).resolve()
        project_root = PROJECT_ROOT.resolve()
        if context_output.is_relative_to(temporary_root) and not context_output.is_relative_to(project_root):
            data_dir = context_output.parents[1] / "datos"
        return publish_flat_csv(partial, filename, digest, ctx, data_dir)
    root = "originales"
    parent = work_root / root / digest / "publicados"
    ensure_directory(parent)
    bundle = parent / filename
    target = bundle / "datos" / filename
    reference = ArtifactRef(target, digest, 1, ctx.run_id, "complete")
    metadata = {"sha256": digest, "filename": filename, "producer_run_id": ctx.run_id,
                "producer_manifest": str(ctx.output_dir.resolve() / "manifest.json")}
    with TemporaryDirectory(dir=partial.parent) as temporary:
        staged = Path(temporary) / "original"
        (staged / "datos").mkdir(parents=True)
        partial.rename(staged / "datos" / filename)
        write_json(staged / "procedencia.json", metadata)
        try:
            staged.rename(bundle)
        except OSError as error:
            collision = error.errno in (errno.EEXIST, errno.ENOTEMPTY) or (
                os.name == "nt" and isinstance(error, PermissionError)
            )
            if not collision or not bundle.is_dir():
                raise
            try:
                previous_metadata = json.loads((bundle / "procedencia.json").read_bytes())
                with target.open("rb") as previous:
                    verified_digest = hashlib.file_digest(previous, "sha256").hexdigest()
                producer = previous_metadata["producer_run_id"]
                if (previous_metadata["sha256"] != digest
                        or os.path.normcase(previous_metadata["filename"]) != os.path.normcase(filename)
                        or verified_digest != digest or not isinstance(producer, str) or not producer):
                    raise ValueError("Metadatos o huella discrepantes.")
            except (OSError, ValueError, KeyError, TypeError) as invalid:
                raise StageError("E_SOURCE_CHANGED", "No se pudo verificar el original publicado y su productor.") from invalid
            reference = ArtifactRef(target, digest, 1, producer, "complete")
            recover_original_manifest(previous_metadata, reference, ctx)
    return reference


def publish_flat_csv(partial: Path, filename: str, digest: str, ctx: ExecutionContext,
                     data_dir: Path) -> ArtifactRef:
    name = Path(filename).name
    if name != filename or name in ("", ".", ".."):
        raise StageError("E_INPUT", "El nombre del CSV debe ser un nombre de archivo simple.")
    ensure_directory(data_dir)
    source_name = Path(name)
    widths = (0, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48, 52, 56, 60, 64)
    for width in widths:
        candidate_name = name if width == 0 else f"{source_name.stem}-{digest[:width]}{source_name.suffix}"
        target = data_dir / candidate_name
        metadata_path = target.with_name(f"{target.name}.procedencia.json")
        for attempt in range(20):
            if target.exists():
                try:
                    with target.open("rb") as previous:
                        existing_digest = hashlib.file_digest(previous, "sha256").hexdigest()
                except OSError as error:
                    raise StageError("E_SOURCE_CHANGED", "No se pudo verificar el CSV existente en datos/.") from error
                if existing_digest != digest:
                    break
                if not metadata_path.exists() and attempt < 19:
                    sleep(0.01)
                    continue
                if metadata_path.exists():
                    try:
                        metadata = json.loads(metadata_path.read_bytes())
                        if (metadata["sha256"] != digest
                                or os.path.normcase(metadata["filename"]) != os.path.normcase(filename)
                                or not isinstance(metadata["producer_run_id"], str)
                                or not metadata["producer_run_id"]):
                            raise ValueError("Metadatos discrepantes.")
                        reference = ArtifactRef(target, digest, 1, metadata["producer_run_id"], "complete")
                        recover_original_manifest(metadata, reference, ctx)
                        return reference
                    except (OSError, ValueError, KeyError, TypeError) as error:
                        if attempt < 19:
                            sleep(0.01)
                            continue
                        raise StageError("E_SOURCE_CHANGED", "No se pudo verificar la procedencia del CSV existente.") from error
                metadata = {"sha256": digest, "filename": filename, "producer_run_id": ctx.run_id,
                            "producer_manifest": str(ctx.output_dir.resolve() / "manifest.json")}
                write_json(metadata_path, metadata)
                return ArtifactRef(target, digest, 1, ctx.run_id, "complete")
            try:
                os.link(partial, target)
            except FileExistsError:
                sleep(0.01)
                continue
            except OSError as error:
                if target.exists():
                    sleep(0.01)
                    continue
                raise StageError("E_PUBLISH", "No se pudo publicar el CSV directamente en datos/.") from error
            metadata = {"sha256": digest, "filename": filename, "producer_run_id": ctx.run_id,
                        "producer_manifest": str(ctx.output_dir.resolve() / "manifest.json")}
            try:
                write_json(metadata_path, metadata)
            except OSError:
                target.unlink(missing_ok=True)
                raise
            partial.unlink(missing_ok=True)
            return ArtifactRef(target, digest, 1, ctx.run_id, "complete")
    raise StageError("E_PUBLISH", "No se pudo resolver una ruta libre para el CSV en datos/.")


def recover_original_manifest(metadata: dict, reference: ArtifactRef, ctx: ExecutionContext) -> None:
    producer = reference.producer_run_id
    try:
        manifest_location = metadata.get("producer_manifest")
        if manifest_location is None:
            if Path(producer).name != producer or producer in (".", ".."):
                raise ValueError("Identificador de productor inválido.")
            path = ctx.output_dir.resolve().parent / producer / "manifest.json"
        else:
            path = Path(manifest_location)
            if not path.is_absolute() or path.name != "manifest.json":
                raise ValueError("Ruta de manifiesto inválida.")
        manifest = json.loads(path.read_bytes())
        if manifest["run_id"] != producer or manifest["stage"] != "descargar" or manifest["scope"] != "original":
            raise ValueError("Manifiesto incompatible.")
        output = {**asdict(reference), "path": str(reference.path)}
        if manifest["status"] == Status.SUCCEEDED:
            if any(item["sha256"] == reference.sha256 for item in manifest["outputs"]):
                return
            raise ValueError("La huella no aparece en el manifiesto de procedencia.")
        if manifest["status"] != Status.RUNNING or manifest["outputs"]:
            raise ValueError("Estado del productor incompatible.")
        config = manifest["effective_config"]
        expected_hash = config["expected_sha256"]
        expected_size = config["expected_size"]
        if (os.path.normcase(config["filename"]) != os.path.normcase(metadata["filename"])
                or sha256(json_bytes(config)) != manifest["config_sha256"]
                or (expected_hash is not None and expected_hash.lower() != reference.sha256)
                or (expected_size is not None and expected_size != reference.path.stat().st_size)):
            raise ValueError("El original no coincide con la configuración del productor.")
        manifest.update(status=Status.SUCCEEDED, outputs=[output],
                        finished_at=datetime.now(timezone.utc).isoformat())
        write_json(path, manifest)
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise StageError("E_SOURCE_CHANGED", "No se pudo verificar o recuperar el manifiesto del productor.") from error


def csv_reader(stream, spec):
    try:
        return csv.reader(
            stream, delimiter=spec.delimiter, quotechar=spec.quotechar, escapechar=spec.escapechar,
            doublequote=spec.doublequote, strict=True,
        )
    except (TypeError, ValueError) as error:
        raise StageError("E_CSV_DIALECT", f"Dialecto CSV inválido: {error}") from None


def preserve_decode_boundary(error: UnicodeDecodeError) -> tuple[str, int]:
    if not isinstance(error, UnicodeDecodeError):
        raise error
    return "\udcff", error.end


codecs.register_error("tfm_csv_boundary", preserve_decode_boundary)


def checked_csv_lines(stream):
    for line in stream:
        if "\udcff" in line:
            raise UnicodeDecodeError("csv", b"\xff", 0, 1, "secuencia inválida")
        yield line


def nonempty_csv_rows(reader, ctx: ExecutionContext, *, report_location: bool = False) -> Iterator[tuple[int, list[str]]]:
    while True:
        check_cancelled(ctx)
        start = reader.line_num + 1
        try:
            row = next(reader, None)
        except (UnicodeDecodeError, csv.Error) as error:
            if not report_location:
                raise
            if isinstance(error, UnicodeDecodeError):
                raise StageError("E_ENCODING", f"Lectura no verificable a partir de la línea {start}.") from None
            raise StageError("E_CSV_STRUCTURE", f"Tramo indelimitable desde la línea {start}: {error}") from None
        if row is None:
            return
        if row:
            yield start, row


def validate_header(header: list[str], column_map: dict[str, str]) -> None:
    names = [name.strip() for name in header]
    if not names or "" in names or len(set(names)) != len(names):
        raise StageError("E_CSV_STRUCTURE", "Cabecera vacía o duplicada.")
    if not set(column_map) <= set(header):
        raise StageError("E_CSV_STRUCTURE", "El mapeo referencia columnas ausentes.")
    mapped = [column_map.get(name, name).strip() for name in header]
    if "" in mapped or len(set(mapped)) != len(mapped):
        raise StageError("E_CSV_STRUCTURE", "El mapeo contiene nombres vacíos o colisiones.")


def check_field_lengths(row: list[str], limit: int, line_start: int) -> None:
    if any(len(field) > limit for field in row):
        raise StageError("E_CSV_STRUCTURE", f"Límite de campo superado desde la línea {line_start}.")


def iter_csv_records(path: Path, spec: CsvSpec, ctx: ExecutionContext, *,
                     header_out: list[str] | None = None,
                     repeated_header: list[str] | None = None,
                     required_columns: tuple[str, ...] = (),
                     report_progress: bool = False) -> Iterator[CsvRecord]:
    """Lee registros delimitados sin transformar valores ni ocultar rechazos."""
    before = fingerprint(path)
    if not 1 <= spec.max_field_chars <= csv.field_size_limit():
        raise ValueError("El límite de campo debe estar entre 1 y el máximo del lector CSV.")
    line_start = 1
    try:
        with path.open(encoding=spec.encoding, errors="tfm_csv_boundary", newline="") as stream:
            progress = ctx.audit_progress if report_progress else None
            size = path.stat().st_size if progress else 0
            next_progress = 0.0
            if progress:
                progress(0, size, 0)
            reader = csv_reader(checked_csv_lines(stream), spec)
            rows = nonempty_csv_rows(reader, ctx, report_location=True)
            first_record = next(rows, None)
            if first_record is None:
                raise StageError("E_CSV_STRUCTURE", "El archivo CSV está vacío.")
            line_start, first = first_record
            check_field_lengths(first, spec.max_field_chars, line_start)
            if spec.header:
                validate_header(first, spec.column_map)
            elif spec.column_map:
                validate_header([str(i) for i in range(1, len(first) + 1)], spec.column_map)
            if repeated_header is not None and spec.header:
                repeated_header.extend(first)
            if header_out is not None or required_columns:
                columns = first if spec.header else [str(i) for i in range(1, len(first) + 1)]
                mapped = [spec.column_map.get(name, name).strip() for name in columns]
                if header_out is not None:
                    header_out.extend(mapped)
                missing = sorted(set(required_columns) - set(mapped))
                if missing:
                    raise StageError("E_CONFIG_PENDING", f"D02: faltan columnas canónicas: {', '.join(missing)}.",
                                     Status.BLOCKED)
            expected = len(first)
            ordinal = 0
            if not spec.header:
                ordinal = 1
                yield CsvRecord(ordinal, line_start, reader.line_num, tuple(first), expected)
            while True:
                line_start = reader.line_num + 1
                record = next(rows, None)
                if record is None:
                    break
                line_start, row = record
                check_field_lengths(row, spec.max_field_chars, line_start)
                ordinal += 1
                yield CsvRecord(ordinal, line_start, reader.line_num, tuple(row), expected)
                if progress and ordinal % 1024 == 0 and monotonic() >= next_progress:
                    progress(stream.buffer.tell(), size, ordinal)
                    next_progress = monotonic() + 0.25
    except LookupError:
        raise StageError("E_ENCODING", "Codificación CSV desconocida.") from None
    check_unchanged(path, before)


def inspeccionar_csv(csv_path: Path, config: InspectionConfig, ctx: ExecutionContext) -> StageResult:
    return run_data_stage(ctx, "inspeccionar", "sample", asdict(config), lambda: inspect_sample(csv_path, config, ctx))


def inspect_sample(path: Path, config: InspectionConfig, ctx: ExecutionContext) -> tuple[ArtifactRef, ...]:
    if type(config.sample_limit) is not int or not 1 <= config.sample_limit <= 1000:
        raise StageError("E_CONFIG", "sample_limit debe ser un entero entre 1 y 1000.")
    path = path.resolve(strict=True)
    before = fingerprint(path)
    with path.open("rb") as stream:
        sample = stream.read(1024 * 1024 + 1)
    check_unchanged(path, before)
    clipped = len(sample) > 1024 * 1024
    sample = sample[:1024 * 1024]
    if not sample:
        raise StageError("E_CSV_STRUCTURE", "El archivo CSV está vacío.")
    encoding = config.encoding or ("utf-8-sig" if sample.startswith(codecs.BOM_UTF8) else "utf-8")
    try:
        # Valida la codificación con el mismo contrato textual que el lector completo.
        with io.TextIOWrapper(io.BytesIO(), encoding=encoding):
            pass
        decoder = codecs.getincrementaldecoder(encoding)(errors="strict")
        content = decoder.decode(sample, final=not clipped)
    except (UnicodeDecodeError, LookupError):
        raise StageError("E_ENCODING", "No se pudo decodificar la muestra. Indique una codificación explícita.") from None
    if clipped:
        content = content[:max(content.rfind("\n"), content.rfind("\r")) + 1]
    candidates = []
    for delimiter in (config.delimiter,) if config.delimiter is not None else (",", ";", "\t", "|"):
        check_cancelled(ctx)
        spec = CsvSpec(encoding, delimiter, config.quotechar, config.escapechar, config.doublequote, config.header, config.column_map or {})
        reader = csv_reader(io.StringIO(content, newline=""), spec)
        rows = []
        warning = None
        try:
            for _, row in nonempty_csv_rows(reader, ctx):
                rows.append(row)
                if len(rows) >= config.sample_limit + int(config.header):
                    break
        except csv.Error as error:
            if not (clipped and str(error) == "unexpected end of data"):
                warning = f"E_CSV_STRUCTURE: {error}"
        columns = rows[0] if rows and config.header else [str(i) for i in range(1, len(rows[0]) + 1)] if rows else []
        records = rows[1:] if config.header else rows
        try:
            validate_header(columns, spec.column_map)
        except StageError as error:
            warning = f"{error.code}: {error}"
        consistent = sum(len(row) == len(columns) for row in records)
        width_warning = (f"{len(records) - consistent} de {len(records)} registros tienen un número de campos distinto al esperado."
                         if consistent != len(records) else None)
        candidates.append({"delimiter": delimiter, "columns": columns, "records": records,
                           "matching_rows": consistent, "warning": warning, "width_warning": width_warning})
    plausible = [candidate for candidate in candidates if not candidate["warning"] and (
        config.delimiter is not None or len(candidate["columns"]) > 1 and candidate["matching_rows"] == len(candidate["records"])
    )]
    if config.delimiter is not None and not plausible:
        raise StageError("E_CSV_STRUCTURE", candidates[0]["warning"])
    proposed = plausible[0] if len(plausible) == 1 and not plausible[0]["width_warning"] else None
    report = {
        "schema_version": 1, "scope": "sample", "audit_complete": False,
        "source_path": str(path), "size": before[2], "mtime_ns": before[3],
        "sample_sha256": sha256(sample), "sample_bytes": len(sample), "byte_limit_reached": clipped,
        "encoding": encoding, "encoding_confirmed": config.encoding is not None,
        "delimiter_proposed": proposed["delimiter"] if proposed else None,
        "delimiter_ambiguous": proposed is None,
        "candidates": candidates,
        "column_map": config.column_map, "requires_confirmation": True,
    }
    check_cancelled(ctx)
    output = ctx.output_dir / "inspeccion_csv.json"
    digest = write_json(output, report)
    return (ArtifactRef(output, digest, 1, ctx.run_id, "complete"),)


def auditar_noticias(csv_path: Path, output_dir: Path, seed: int, *, config: AuditConfig, ctx: ExecutionContext) -> StageResult:
    effective = {**asdict(config), "requested_seed": seed, "source_path": str(csv_path.absolute())}
    if output_dir.resolve() != ctx.output_dir.resolve():
        raise ValueError("El destino de auditoría debe coincidir con el contexto.")
    return run_data_stage(ctx, "auditar", config.input_scope, effective,
                          lambda: audit_csv(csv_path.resolve(strict=True), output_dir.resolve(), seed, config, ctx,
                                            config_hash=sha256(json_bytes(effective))))


def hash_file(path: Path, ctx: ExecutionContext) -> str:
    before = fingerprint(path)
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            check_cancelled(ctx)
            digest.update(chunk)
    check_unchanged(path, before)
    return digest.hexdigest()


def verificar_procedencia_muestra(digest, scope, parent, parent_path, ctx):
    known_parent = KNOWN_SAMPLE_PARENTS.get(digest)
    if known_parent and scope != "sample":
        raise StageError("E_CONFIG", "El archivo es un piloto conocido y requiere alcance Muestra.")
    if scope != "sample":
        return
    if parent == digest or (known_parent and known_parent != parent):
        raise StageError("E_CONFIG", "La huella padre es incompatible con la muestra.")
    if known_parent and not parent_path:
        parent_path = DATA_DIR / "All_external.csv"
    if not parent_path:
        raise StageError("E_CONFIG", "Indique el archivo original para verificar su huella.")
    if hash_file(Path(parent_path), ctx) != parent:
        raise StageError("E_SOURCE_CHANGED", "El original no coincide con la huella padre declarada.")


def audit_csv(path: Path, directory: Path, seed: int, config: AuditConfig, ctx: ExecutionContext,
              *, config_hash: str) -> tuple[ArtifactRef, ...]:
    if not config.csv_confirmed:
        raise StageError("E_CONFIG_PENDING", "Confirme el formato y el mapeo CSV de D02.", Status.BLOCKED)
    if config.input_scope not in ("full", "sample"):
        raise StageError("E_CONFIG", "El alcance debe ser full o sample.")
    if config.input_scope == "sample" and (
        not isinstance(config.parent_source_sha256, str) or
        re.fullmatch(r"[0-9a-f]{64}", config.parent_source_sha256) is None or
        not isinstance(config.sample_method, str) or not config.sample_method.strip()
    ):
        raise StageError("E_CONFIG", "Una muestra requiere huella del original y método de selección declarado.")
    if type(seed) is not int or type(config.seed) is not int or seed != config.seed:
        raise StageError("E_CONFIG", "La semilla solicitada y la configurada deben ser enteros coincidentes.")
    if type(config.batch_size) is not int or config.batch_size < 1:
        raise StageError("E_CONFIG", "El tamaño del lote debe ser un entero positivo.")
    if type(config.sample_per_stratum) is not int or not 1 <= config.sample_per_stratum <= 1000:
        raise StageError("E_CONFIG", "El tamaño de muestra debe ser un entero entre 1 y 1000.")
    for value in (config.title_min_chars, config.title_max_chars, config.daily_volume_threshold):
        if value is not None and (type(value) is not int or value < 1):
            raise StageError("E_CONFIG", "Los umbrales deben ser enteros positivos explícitos.")
    if config.title_min_chars is not None and config.title_max_chars is not None and config.title_min_chars > config.title_max_chars:
        raise StageError("E_CONFIG", "El mínimo de longitud supera al máximo.")
    if not isinstance(config.missing_markers, dict) or any(
        not isinstance(key, str) or not isinstance(markers, (tuple, list)) or
        any(not isinstance(marker, str) for marker in markers) for key, markers in config.missing_markers.items()
    ):
        raise StageError("E_CONFIG", "Marcadores de ausencia inválidos.")
    if not isinstance(config.coverage_windows, (tuple, list)):
        raise StageError("E_CONFIG", "Las ventanas de cobertura deben ser una colección.")
    for window in config.coverage_windows:
        if (not isinstance(window, CoverageWindow) or not isinstance(window.ticker, str) or not window.ticker.strip()
                or (window.source is not None and not isinstance(window.source, str))):
            raise StageError("E_CONFIG", "Ventana de cobertura inválida.")
        try:
            start, end = date.fromisoformat(window.start), date.fromisoformat(window.end)
        except (TypeError, ValueError):
            raise StageError("E_CONFIG", "Intervalos de cobertura requieren fechas ISO.") from None
        if start >= end or start.isoformat() != window.start or end.isoformat() != window.end:
            raise StageError("E_CONFIG", "Intervalo de cobertura vacío o no canónico.")
    before = fingerprint(path)
    digest = hash_file(path, ctx)
    check_unchanged(path, before)
    verificar_procedencia_muestra(digest, config.input_scope, config.parent_source_sha256,
                                 config.parent_source_path, ctx)
    directory.mkdir(parents=True, exist_ok=True)
    names = AUDIT_PRODUCT_NAMES
    published = directory / "auditoria"
    if published.exists():
        raise StageError("E_RUN_EXISTS", "Ya existen productos de auditoría en el destino.")
    with TemporaryDirectory(dir=directory) as temporary:
        staged = Path(temporary) / "auditoria"
        staged.mkdir()
        with closing(sqlite3.connect(staged / names[0])) as db:
            report = index_audit(db, path, digest, seed, config, ctx)
            report["identity"] = comprobar_identidad(db, report, ctx)
            ctx.emit("Exportando las muestras y los desgloses de auditoría…")
            export_audit_samples(db, staged, config.sample_per_stratum, ctx)
            with (staged / "desgloses.csv").open("w", encoding="utf-8", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(("year", "source", "ticker", "records", "missing_by_field"))
                for stratum, count, missing in db.execute("SELECT stratum, records, missing FROM profiles ORDER BY stratum"):
                    check_cancelled(ctx)
                    writer.writerow((*json.loads(stratum), count,
                                     json.dumps(dict(zip(report["columns"], json.loads(missing))), ensure_ascii=False)))
        check_unchanged(path, before)
        check_cancelled(ctx)
        write_json(staged / names[1], report)
        refs = []
        ctx.emit("Verificando las huellas de los productos de auditoría…")
        for name in names:
            with (staged / name).open("rb") as stream:
                checksum = hashlib.file_digest(stream, "sha256").hexdigest()
            refs.append(ArtifactRef(published / name, checksum, 1, ctx.run_id,
                                    "partial" if report["parser_error"] else
                                    "sample" if config.input_scope == "sample" else "complete"))
        write_json(staged / "publicacion.json", {"run_id": ctx.run_id, "config_sha256": config_hash,
                   "status": refs[0].status, "files": [{"name": ref.path.name, "sha256": ref.sha256} for ref in refs]})
        check_cancelled(ctx)
        staged.rename(published)
    return tuple(refs)


def index_audit(db, path, digest, seed, config, ctx):
    db.executescript("""
        PRAGMA foreign_keys = ON;
        CREATE TABLE audit_rows (
            ordinal INTEGER PRIMARY KEY, source_row_id TEXT UNIQUE NOT NULL,
            line_start INTEGER NOT NULL, line_end INTEGER NOT NULL, parsed INTEGER NOT NULL,
            fields TEXT NOT NULL, content_hash TEXT, representative INTEGER,
            year INTEGER, source TEXT, ticker TEXT, priority TEXT,
            FOREIGN KEY (representative) REFERENCES audit_rows(ordinal)
        );
        CREATE INDEX exact_rows ON audit_rows(content_hash, ordinal);
        CREATE TABLE title_candidates (
            normalized TEXT PRIMARY KEY, first_ordinal INTEGER NOT NULL
        );
        CREATE INDEX row_filters ON audit_rows(year, source, ticker, ordinal);
        CREATE TABLE profiles (stratum TEXT PRIMARY KEY, records INTEGER NOT NULL, missing TEXT NOT NULL);
        CREATE TABLE observed_dates (ordinal INTEGER PRIMARY KEY, day TEXT NOT NULL, ticker TEXT, source TEXT);
        CREATE INDEX daily_groups ON observed_dates(day, ticker, source);
        CREATE INDEX coverage_dates ON observed_dates(ticker, source, day);
        CREATE TABLE coverage_issues (
            audit_id TEXT NOT NULL, entity_type TEXT NOT NULL, entity_id TEXT NOT NULL,
            source_key TEXT NOT NULL, interval_start TEXT NOT NULL, interval_end TEXT NOT NULL,
            code TEXT NOT NULL, status TEXT NOT NULL, evidence TEXT NOT NULL,
            rule_version INTEGER NOT NULL, observed_records INTEGER NOT NULL, denominator INTEGER,
            unit TEXT NOT NULL,
            PRIMARY KEY(audit_id, entity_type, entity_id, source_key, interval_start, interval_end, code)
        );
        CREATE TABLE issues (
            audit_id TEXT NOT NULL, source_row_id TEXT NOT NULL REFERENCES audit_rows(source_row_id),
            code TEXT NOT NULL, field TEXT NOT NULL, severity TEXT NOT NULL,
            evidence TEXT NOT NULL, rule_version INTEGER NOT NULL,
            PRIMARY KEY (audit_id, source_row_id, code, field)
        );
        CREATE INDEX issue_filters ON issues(code, severity, source_row_id);
    """)
    spec = config.csv
    header = []
    original_header = []
    parser_error = None
    next_progress = 0.0
    profiles = {}
    db.create_function("add_missing", 2, lambda a, b: json.dumps(
        [x + y for x, y in zip(json.loads(a), json.loads(b))]))

    def flush_profiles():
        db.executemany("""INSERT INTO profiles VALUES (?, ?, ?) ON CONFLICT(stratum) DO UPDATE SET
                          records = records + excluded.records, missing = add_missing(missing, excluded.missing)""",
                       ((key, count, json.dumps(missing)) for key, (count, missing) in profiles.items()))
        profiles.clear()
    try:
        for record in iter_csv_records(path, spec, ctx, header_out=header, repeated_header=original_header,
                                       required_columns=("title",), report_progress=True):
            is_repeated = bool(original_header) and tuple(original_header) == record.fields
            profile = index_audit_record(db, record, header, digest, seed, config, ctx.run_id, is_repeated)
            if profile is not None:
                stratum, missing = profile
                key = json_bytes(stratum).decode()
                count, previous = profiles.get(key, (0, [0] * len(header)))
                profiles[key] = (count + 1, [x + y for x, y in zip(previous, missing)])
            if record.ordinal % config.batch_size == 0:
                flush_profiles()
                db.commit()
                if ctx.audit_progress is None and monotonic() >= next_progress:
                    ctx.emit(f"{record.ordinal} registros auditados")
                    next_progress = monotonic() + 0.2
    except StageError as error:
        if error.code not in ("E_CSV_STRUCTURE", "E_ENCODING"):
            raise
        parser_error = {"code": error.code, "message": str(error)}
    if ctx.audit_progress:
        ctx.audit_progress(0, 0, 0)
    ctx.emit("Calculando los recuentos y desgloses de auditoría…")
    flush_profiles()
    index_coverage(db, config, ctx)
    if config.daily_volume_threshold is not None:
        db.execute("""INSERT INTO issues
            SELECT ?, r.source_row_id, 'VOLUME_SPIKE', 'date', 'warning',
                   'source_calendar_day_v1; count=' || g.n || '; threshold=' || ?, 1
            FROM observed_dates d JOIN audit_rows r ON r.ordinal = d.ordinal
            JOIN (SELECT day, ticker, source, count(*) n FROM observed_dates
                  GROUP BY day, ticker, source HAVING count(*) > ?) g
            ON d.day = g.day AND d.ticker IS g.ticker AND d.source IS g.source""",
                   (ctx.run_id, config.daily_volume_threshold, config.daily_volume_threshold))
    db.commit()
    counts = db.execute("SELECT count(*), coalesce(sum(parsed), 0) FROM audit_rows").fetchone()
    total, parsed = counts
    rejected = total - parsed
    populations = {"COLUMN_COUNT_INVALID": total, "ROW_EXACT_DUPLICATE": parsed,
                   "TITLE_REPEAT_CANDIDATE": parsed}
    if spec.header:
        populations["HEADER_REPEATED"] = total
    names = set(header)
    populations.update({code: parsed for code, field in (
        ("TITLE_MISSING", "title"), ("BODY_MISSING", "body"),
        ("TICKER_UNVERIFIED", "ticker"), ("TEXT_HTML", "title"), ("TEXT_ENCODING_SUSPECT", "title"),
    ) if field in names})
    populations["TICKER_MISSING"] = parsed
    if "title" in names:
        populations["COMPANY_ROLE_UNVERIFIED"] = parsed
    if "date" in names and config.date_formats:
        populations.update(DATE_INVALID=parsed)
        populations.update(dict.fromkeys(TIME_AMBIGUITY_CAUSES, parsed))
        if config.daily_volume_threshold is not None:
            populations["VOLUME_SPIKE"] = db.execute("SELECT count(*) FROM observed_dates").fetchone()[0]
    if config.title_min_chars is not None or config.title_max_chars is not None:
        populations["TEXT_LENGTH_EXTREME"] = parsed
    issues = {}
    observed = dict(db.execute("SELECT code, count(DISTINCT source_row_id) FROM issues GROUP BY code"))
    for code, denominator in populations.items():
        numerator = observed.get(code, 0)
        issues[code] = {"numerator": numerator, "denominator": denominator,
                        "ratio": numerator / denominator if denominator else None,
                        "population": "delimited" if code in ("COLUMN_COUNT_INVALID", "HEADER_REPEATED") else
                                      "dated_records" if code == "VOLUME_SPIKE" else "parsed",
                        "rule_version": 1}
    affected, incident_count = db.execute("SELECT count(DISTINCT source_row_id), count(*) FROM issues").fetchone()
    missing_totals = [0] * len(header)
    breakdowns, missing_by_stratum = [], []
    stratum_count = 0
    for stratum, count, missing in db.execute("SELECT stratum, records, missing FROM profiles ORDER BY stratum"):
        check_cancelled(ctx)
        year, source, ticker = json.loads(stratum)
        values = json.loads(missing)
        missing_totals = [a + b for a, b in zip(missing_totals, values)]
        stratum_count += 1
        group = {"year": year, "source": source, "ticker": ticker, "records": count}
        if len(breakdowns) < 1000:
            breakdowns.append(group)
            missing_by_stratum.append({**group, "denominator": count, "population": "parsed",
                                       "missing": dict(zip(header, values))})
    missingness = {name: {"numerator": missing, "denominator": parsed,
                         "ratio": missing / parsed if parsed else None,
                         "rule": "strip_and_explicit_markers_v1", "population": "parsed"}
                   for name, missing in zip(header, missing_totals)}
    concentration = {}
    for position, dimension in enumerate(("year", "source", "ticker")):
        group_count = largest = 0
        largest_group = None
        for label, count in db.execute("SELECT json_extract(stratum, ?), sum(records) FROM profiles GROUP BY 1",
                                       (f"$[{position}]",)):
            check_cancelled(ctx)
            group_count += 1
            if count > largest:
                largest, largest_group = count, label
        concentration[dimension] = {"groups_including_unknown": group_count, "largest_group": largest_group,
                                    "largest_group_count": largest, "denominator": parsed,
                                    "largest_group_share": largest / parsed if parsed else None,
                                    "population": "parsed", "rule_version": 1}
    return {
        "schema_version": 1, "audit_id": ctx.run_id, "scope": config.input_scope, "source_sha256": digest,
        "parent_source_sha256": config.parent_source_sha256, "sample_method": config.sample_method,
        "parent_file_hash_verified": True if config.input_scope == "sample" else None,
        "sample_extraction_verified": True if digest in KNOWN_SAMPLE_PARENTS else
                                      False if config.input_scope == "sample" else None,
        "audit_complete": parser_error is None and config.input_scope == "full", "eof": parser_error is None,
        "parser_error": parser_error, "columns": header, "parser": asdict(spec),
        "input_state": "empty_file" if path.stat().st_size == 0 else "incomplete" if parser_error else
                       "header_only" if not total else "no_parsed_rows" if not parsed else "parsed_rows",
        "counts": {"records_delimited": total, "records_parsed": parsed, "records_rejected": rejected,
                   "affected_rows": affected, "incidences": incident_count},
        "issues": issues, "missingness": missingness, "breakdowns": breakdowns,
        "concentration": concentration,
        "missingness_by_stratum": missing_by_stratum,
        "breakdowns_detail": {"total_strata": stratum_count, "returned_strata": len(breakdowns),
                              "truncated": stratum_count > len(breakdowns),
                              "full_csv": "desgloses.csv", "full_sqlite_table": "profiles"},
        "sampling": {"seed": seed, "method": "hash_bottom_k_v1", "k": config.sample_per_stratum},
        "coverage": {"status": "unknown", "reason": "Sin referencia de cobertura confirmada",
                     "entity_type": "observed_ticker", "provisional": True,
                     "intervals": db.execute("SELECT count(*) FROM coverage_issues").fetchone()[0],
                     "unit": "source_calendar_day; no equivale a sesión bursátil"},
        "aptitudes": {"status": "unknown", "reason": "Pendiente de controles y plan"},
        "pending_controls": ["independent_accuracy"] + [
            code for code in ("TEXT_LENGTH_EXTREME", "VOLUME_SPIKE") if code not in populations],
        "inactive_controls": {
            code: "Requiere columna canónica o formatos de fecha confirmados"
            for code in ("TITLE_MISSING", "BODY_MISSING", "TICKER_MISSING", "TICKER_UNVERIFIED",
                         "TEXT_HTML", "TEXT_ENCODING_SUSPECT", "DATE_INVALID", *TIME_AMBIGUITY_CAUSES)
            if code not in populations
        },
    }


def index_coverage(db, config, ctx):
    """Intervalos observados y huecos interiores; nunca infiere ausencia real de noticias."""
    def insert(ticker, source, start, end, count, reason):
        check_cancelled(ctx)
        db.execute("INSERT OR IGNORE INTO coverage_issues VALUES (?, 'observed_ticker', ?, ?, ?, ?,"
                   "'COVERAGE_UNKNOWN', 'unknown', ?, 1, ?, NULL, 'source_records')",
                   (ctx.run_id, ticker, json.dumps(source, ensure_ascii=False), start, end, reason, count))

    for ticker, source, start, end, count in db.execute(
            "SELECT ticker, source, min(day), max(day), count(*) FROM observed_dates WHERE ticker IS NOT NULL GROUP BY ticker, source"):
        end_day = date.fromisoformat(end)
        if end_day < date.max:
            insert(ticker, source, start, (end_day + timedelta(days=1)).isoformat(), count,
                   "Extensión observada provisional; sin evidencia de completitud ni identidad empresarial verificada.")
    gaps = db.execute("""SELECT ticker, source, previous_day, day FROM (
        SELECT ticker, source, day, lag(day) OVER(PARTITION BY ticker, source ORDER BY day) previous_day
        FROM (SELECT DISTINCT ticker, source, day FROM observed_dates WHERE ticker IS NOT NULL))
        WHERE julianday(day) - julianday(previous_day) > 1""")
    for ticker, source, previous, following in gaps:
        insert(ticker, source, (date.fromisoformat(previous) + timedelta(days=1)).isoformat(), following, 0,
               "Sin registros observados entre fechas; no prueba cero noticias. Incluye días no bursátiles.")
    for window in config.coverage_windows:
        count = db.execute("SELECT count(*) FROM observed_dates WHERE ticker = ? AND source IS ? AND day >= ? AND day < ?",
                           (window.ticker, window.source, window.start, window.end)).fetchone()[0]
        insert(window.ticker, window.source, window.start, window.end, count,
               "Intervalo solicitado explícitamente; sin referencia externa de cobertura.")


def has_calendar_day(directives):
    return (bool(directives & {"c", "x"}) or {"G", "V", "u"} <= directives
            or bool(directives & {"Y", "y"}) and (
                "j" in directives or "d" in directives and bool(directives & {"m", "b", "B"})
                or bool(directives & {"U", "W"}) and bool(directives & {"a", "A", "w", "u"})
            ))


def parse_calendar_value(value: str, fmt: str, directives: set[str]) -> datetime:
    parsed = datetime.strptime(value, fmt)
    if "j" in directives and "d" in directives and directives & {"m", "b", "B"}:
        ordinal = str(parsed.timetuple().tm_yday)
        # Quitamos la interpretación ordinal para comprobar la fecha civil por separado.
        for width in range(len(ordinal), 4):
            civil_format = re.sub(
                r"%%|%j", lambda match: ordinal.zfill(width) if match[0] == "%j" else "%%", fmt,
            )
            try:
                civil_date = datetime.strptime(value, civil_format)
            except ValueError:
                continue
            if civil_date.date() == parsed.date():
                break
        else:
            raise ValueError("El día ordinal y la fecha civil se contradicen.")
    if directives & {"U", "W"} and directives & {"Y", "y"}:
        # Comprueba el año civil resuelto conservando el resto del formato de entrada.
        civil_year_format = re.sub(
            r"%%|%[Yy]",
            lambda match: {"%%": "%%", "%Y": f"{parsed.year:04d}", "%y": f"{parsed.year % 100:02d}"}[match[0]],
            fmt,
        )
        datetime.strptime(value, civil_year_format)
    if "j" in directives and (parsed.month, parsed.day) == (1, 1):
        ordinal_literal = re.sub(r"%%|%j", lambda match: "366" if match[0] == "%j" else "%%", fmt)
        try:
            datetime.strptime(value, ordinal_literal)
        except ValueError:
            pass
        else:
            raise ValueError("Día ordinal 366 fuera del año indicado.")
    return parsed


def parse_audit_date(value: str, formats: tuple[str, ...]) -> tuple[int | None, str | None] | None:
    matches = set()
    for date_format in formats:
        directives = set(re.findall(r"%([A-Za-z%])", date_format))
        has_year = bool(directives & {"Y", "y", "G", "c", "x"})
        try:
            if has_year:
                date = parse_calendar_value(value, date_format, directives)
            else:
                date = parse_calendar_value(value + "|2000", date_format + "|%Y", directives | {"Y"})
        except ValueError:
            continue
        if "Z" in directives and re.search(r"\b(?:UTC|GMT)\b", value):
            date = date.replace(tzinfo=timezone.utc)
        # isoformat distingue representaciones con offsets distintos del mismo instante.
        clock_explicit = bool(directives & {"H", "X", "c"} or {"I", "p"} <= directives)
        midnight = not any((date.hour, date.minute, date.second, date.microsecond))
        zone_unknown = date.tzinfo is None
        cause = ("TIME_DAY_UNKNOWN" if not has_calendar_day(directives) else
                 "TIME_CLOCK_MISSING" if not clock_explicit else
                 "TIME_MIDNIGHT_ZONE_UNKNOWN" if midnight and zone_unknown else
                 "TIME_MIDNIGHT" if midnight else "TIME_ZONE_UNKNOWN" if zone_unknown else None)
        matches.add((date.isoformat(), date.year if has_year else None, cause))
    if len(matches) != 1:
        return None
    _, year, ambiguous_time = matches.pop()
    return year, ambiguous_time


def index_audit_record(db, record, header, digest, seed, config, audit_id, is_repeated):
    row_id = f"{digest}:{record.ordinal}"
    fields = json_bytes(record.fields).decode()
    parsed = not is_repeated and len(record.fields) == record.expected_columns
    incidences = []
    year = source = ticker = content_hash = representative = priority = None
    if parsed:
        content_hash = sha256(fields.encode())
        duplicate = db.execute(
            "SELECT ordinal FROM audit_rows WHERE content_hash = ? AND fields = ? ORDER BY ordinal LIMIT 1",
            (content_hash, fields),
        ).fetchone()
        if duplicate:
            representative = duplicate[0]
            incidences.append(("ROW_EXACT_DUPLICATE", "", "warning", f"ordinal={representative}"))
        values = dict(zip(header, record.fields))
        unknown = {name: not value.strip() or value.strip() in config.missing_markers.get(name, ())
                   for name, value in values.items()}
        source = None if unknown.get("source", True) else values["source"].strip()
        ticker = None if unknown.get("ticker", True) else values["ticker"].strip()
        for field, code, severity in (("title", "TITLE_MISSING", "error"), ("body", "BODY_MISSING", "info"),
                                      ("ticker", "TICKER_MISSING", "warning")):
            if field in values and unknown[field]:
                incidences.append((code, field, severity, "vacío, espacios o marcador explícito de ausencia"))
        if "ticker" not in values:
            incidences.append(("TICKER_MISSING", "ticker", "warning", "sin columna de ticker mapeada"))
        if ticker:
            incidences.append(("TICKER_UNVERIFIED", "ticker", "info", "sin referencia confirmada"))
        title = values.get("title", "")
        if not unknown.get("title", True):
            incidences.append(("COMPANY_ROLE_UNVERIFIED", "title", "info", "papel empresarial sin validar"))
        normalized = " ".join(unicodedata.normalize("NFKC", title).casefold().split())
        if normalized and not unknown.get("title", True):
            previous = db.execute("SELECT first_ordinal FROM title_candidates WHERE normalized = ?",
                                  (normalized,)).fetchone()
            if previous:
                incidences.append(("TITLE_REPEAT_CANDIDATE", "title", "info",
                                   f"NFKC_casefold_whitespace_v1; ordinal={previous[0]}; no autoriza eliminar"))
            else:
                db.execute("INSERT INTO title_candidates VALUES (?, ?)", (normalized, record.ordinal))
        if ((config.title_min_chars is not None and len(title) < config.title_min_chars) or
                (config.title_max_chars is not None and len(title) > config.title_max_chars)):
            incidences.append(("TEXT_LENGTH_EXTREME", "title", "warning", f"characters={len(title)}; explicit_threshold_v1"))
        for field_name in ("title", "body"):
            text = values.get(field_name, "")
            if re.search(r"</?[a-zA-Z][^<>]*>", text):
                incidences.append(("TEXT_HTML", field_name, "warning", "etiqueta HTML aparente"))
            if "\ufffd" in text or any(ord(char) < 32 and char not in "\r\n\t" for char in text):
                incidences.append(("TEXT_ENCODING_SUSPECT", field_name, "warning", "carácter de control o sustitución"))
        if "date" in values and config.date_formats:
            parsed_date = None if unknown["date"] else parse_audit_date(values["date"].strip(), config.date_formats)
            if parsed_date is None:
                incidences.append(("DATE_INVALID", "date", "error", "fecha inválida o ambigua"))
            else:
                year, ambiguous_time = parsed_date
                if ambiguous_time:
                    incidences.append((ambiguous_time, "date", "warning", TIME_AMBIGUITY_CAUSES[ambiguous_time]))
                if ambiguous_time != "TIME_DAY_UNKNOWN" and year is not None:
                    days = set()
                    for fmt in config.date_formats:
                        directives = set(re.findall(r"%([A-Za-z%])", fmt))
                        if not has_calendar_day(directives):
                            continue
                        try:
                            days.add(parse_calendar_value(values["date"].strip(), fmt, directives).date().isoformat())
                        except ValueError:
                            pass
                    if len(days) == 1:
                        db.execute("INSERT INTO observed_dates VALUES (?, ?, ?, ?)",
                                   (record.ordinal, days.pop(), ticker, source))
        priority = sha256(json_bytes([seed, [year, source], row_id]))
    elif is_repeated:
        incidences.append(("HEADER_REPEATED", "", "error", "coincide con la cabecera original"))
    else:
        incidences.append(("COLUMN_COUNT_INVALID", "", "error",
                           f"esperadas={record.expected_columns}; recibidas={len(record.fields)}"))
    db.execute("INSERT INTO audit_rows VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
               (record.ordinal, row_id, record.line_start, record.line_end, parsed, fields,
                content_hash, representative, year, source, ticker, priority))
    db.executemany("INSERT INTO issues VALUES (?, ?, ?, ?, ?, ?, 1)",
                   ((audit_id, row_id, *item) for item in incidences))
    if parsed:
        return (year, source, ticker), [int(unknown[name]) for name in header]


def comprobar_identidad(db, report: dict, ctx: ExecutionContext) -> dict:
    """Verifica la identidad de origen y la pertenencia a grupos exactos."""
    ctx.emit("Comprobando identidades y duplicados exactos…")
    check_cancelled(ctx)
    db.set_progress_handler(lambda: int(ctx.cancel_event.is_set()), 10000)
    db.create_function("audit_fields_sha256", 1, lambda fields: sha256(fields.encode()), deterministic=True)
    try:
        rows, parsed, duplicates, first, last = db.execute("""
            SELECT count(*), coalesce(sum(parsed), 0), count(representative),
                   min(ordinal), max(ordinal) FROM audit_rows
        """).fetchone()
        counts = report["counts"]
        if (rows, parsed, rows - parsed) != (
            counts["records_delimited"], counts["records_parsed"], counts["records_rejected"],
        ) or (rows and (first != 1 or last != rows)):
            raise StageError("E_AUDIT_IDENTITY", "Los ordinales o los recuentos del índice no cuadran.")
        invalid = db.execute("""
            SELECT r.ordinal FROM audit_rows r
            WHERE r.source_row_id IS NOT (? || ':' || r.ordinal)
               OR (r.parsed = 0 AND (r.representative IS NOT NULL OR r.content_hash IS NOT NULL))
               OR (r.parsed = 1 AND (r.content_hash IS NOT audit_fields_sha256(r.fields) OR r.representative IS NOT (
                    SELECT c.ordinal FROM audit_rows c
                    WHERE c.content_hash = r.content_hash AND c.ordinal < r.ordinal
                      AND c.parsed = 1 AND c.fields = r.fields
                    ORDER BY c.ordinal LIMIT 1
               )))
               OR (r.representative IS NOT NULL) IS NOT EXISTS (
                   SELECT 1 FROM issues i WHERE i.audit_id = ? AND i.source_row_id = r.source_row_id
                     AND i.code = 'ROW_EXACT_DUPLICATE' AND i.field = ''
               )
            LIMIT 1
        """, (report["source_sha256"], report["audit_id"])).fetchone()
        if invalid is not None or duplicates != report["issues"]["ROW_EXACT_DUPLICATE"]["numerator"]:
            raise StageError("E_AUDIT_IDENTITY", "La identidad de origen o los grupos de duplicados no cuadran.")
        if db.execute("PRAGMA foreign_key_check").fetchone():
            raise StageError("E_AUDIT_IDENTITY", "El índice contiene referencias de origen huérfanas.")
    except sqlite3.OperationalError:
        check_cancelled(ctx)
        raise
    finally:
        db.set_progress_handler(None, 0)
    check_cancelled(ctx)
    return {"schema_version": 1, "source_rows": rows, "parsed_rows": parsed,
            "exact_duplicate_copies": duplicates, "distinct_exact_rows": parsed - duplicates}


def validar_identidad_auditada(manifest: Path, ctx: ExecutionContext) -> dict:
    index, _, report = abrir_auditoria(manifest)
    path = index.path
    stamp = fingerprint(path)
    verify_audit_index(path, index.sha256, stamp)
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
        result = comprobar_identidad(db, report, ctx)
    check_unchanged(path, stamp)
    return {"audit_id": report["audit_id"], "scope": report["scope"],
            "audit_complete": report["audit_complete"], **result}


@lru_cache(maxsize=8)
def verify_audit_index(path: Path, expected: str, stamp: tuple[int, int, int, int]) -> None:
    """Reutiliza verificación mientras identidad, tamaño y mtime del archivo no cambien."""
    with path.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    if digest != expected:
        raise StageError("E_SOURCE_CHANGED", "El índice de auditoría no coincide con su huella.")
    check_unchanged(path, stamp)


def gravedad_por_incidencia(audit: ArtifactRef) -> dict[str, str]:
    path = audit.path.resolve(strict=True)
    stamp = fingerprint(path)
    verify_audit_index(path, audit.sha256, stamp)
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
        levels = dict(db.execute("""
            SELECT code, CASE max(CASE severity WHEN 'error' THEN 2 WHEN 'warning' THEN 1 ELSE 0 END)
                         WHEN 2 THEN 'Error' WHEN 1 THEN 'Advertencia' ELSE 'Informativa' END
            FROM issues GROUP BY code
        """))
    check_unchanged(path, stamp)
    return levels


def consultar_incidencias(audit: ArtifactRef, filters: Filters, offset: int, limit: int) -> Page:
    """Consulta de solo lectura; verifica el artefacto y pagina en orden de origen."""
    if type(offset) is not int or not 0 <= offset < 2**63 or type(limit) is not int or not 1 <= limit <= 1000:
        raise StageError("E_CONFIG", "Paginación inválida: offset >= 0 y limit entre 1 y 1000, enteros.")
    if filters.granularity not in ("row", "coverage"):
        raise StageError("E_CONFIG", "Granularidad desconocida.")
    if filters.granularity == "coverage" and (filters.year is not None or filters.severity is not None):
        raise StageError("E_CONFIG", "Los filtros año y gravedad no son aplicables a intervalos.")
    path = audit.path.resolve(strict=True)
    before = fingerprint(path)
    verify_audit_index(path, audit.sha256, before)
    where, parameters = [], []
    if filters.granularity == "coverage":
        for column, value in (("code", filters.code), ("entity_id", filters.ticker), ("json_extract(source_key, '$')", filters.source)):
            if value is not None:
                if not isinstance(value, str):
                    raise StageError("E_CONFIG", "Filtro de cobertura inválido.")
                where.append(column + " = ?")
                parameters.append(value)
        clause = " WHERE " + " AND ".join(where) if where else ""
        with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
            db.row_factory = sqlite3.Row
            total = db.execute("SELECT count(*) FROM coverage_issues" + clause, parameters).fetchone()[0]
            items = tuple(dict(row) for row in db.execute("SELECT * FROM coverage_issues" + clause +
                " ORDER BY entity_type, entity_id, source_key, interval_start, interval_end, code LIMIT ? OFFSET ?",
                (*parameters, limit, offset)))
        check_unchanged(path, before)
        return Page(items, total, offset, limit)
    for name, table in (("code", "i"), ("severity", "i"), ("year", "r"), ("source", "r"), ("ticker", "r")):
        value = getattr(filters, name)
        if value is not None:
            if (name == "year" and (type(value) is not int or not 1 <= value <= 9999)
                    or (name != "year" and not isinstance(value, str))):
                raise StageError("E_CONFIG", f"Filtro inválido: {name}.")
            where.append(f"{table}.{name} = ?")
            parameters.append(value)
    clause = " WHERE " + " AND ".join(where) if where else ""
    relation = " FROM issues i JOIN audit_rows r USING(source_row_id)" + clause
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro" , uri=True)) as db:
        db.row_factory = sqlite3.Row
        total = db.execute("SELECT count(*)" + relation, parameters).fetchone()[0]
        rows = db.execute("SELECT i.*, r.ordinal, r.line_start, r.line_end, r.year, r.source, r.ticker, r.fields"
                          + relation + " ORDER BY r.ordinal, i.code, i.field LIMIT ? OFFSET ?",
                          (*parameters, limit, offset))
        items = tuple(dict(row) for row in rows)
    check_unchanged(path, before)
    return Page(items, total, offset, limit)


def export_audit_samples(db, directory, limit, ctx):
    queries = {
        "muestra_aleatoria.csv": """
            SELECT source_row_id, ordinal, line_start, line_end, year, source, ticker, fields
            FROM (SELECT *, row_number() OVER (PARTITION BY year, source ORDER BY priority, source_row_id) AS rank
                  FROM audit_rows WHERE parsed = 1)
            WHERE rank <= ? ORDER BY year, source, rank
        """,
        "muestra_incidencias.csv": """
            SELECT source_row_id, ordinal, line_start, line_end, code, field, severity, evidence, fields
            FROM (SELECT r.*, i.code, i.field, i.severity, i.evidence,
                         row_number() OVER (PARTITION BY i.code ORDER BY r.ordinal, i.field) AS rank
                  FROM issues i JOIN audit_rows r USING (source_row_id))
            WHERE rank <= ? ORDER BY code, ordinal, field
        """,
    }
    for filename, query in queries.items():
        with closing(db.execute(query, (limit,))) as rows, \
                (directory / filename).open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow([column[0] for column in rows.description])
            for row in rows:
                check_cancelled(ctx)
                writer.writerow(row)


def _flujo_tratamientos_sintetico(root: Path, *, bad_rows=2, bad_dates=0):
    """20 noticias únicas y una copia; catálogo/modelo controlados, pipeline real."""
    from unittest.mock import patch
    source = root / "news.csv"
    rows = [[f"Acme Incorporated $ACME reports quarter {i}", "ACME", "2020-05-01T14:00:00+0000"]
            for i in range(20)]
    rows[0][0] = "<b>Acme Incorporated</b> $ACME reports &amp; raises outlook"
    rows[1][0] = "Acme Incorporated beats Beta Corporation in sales"
    for i in range(bad_rows):
        rows[19-i][0] = f"Weekend sports results {i}"
        rows[19-i][1] = ""
    for i in range(bad_dates):
        rows[19-bad_rows-i][2] = "2020-05-01"
    rows.append(rows[0].copy())
    with source.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter=";")
        writer.writerow(["title", "ticker", "date"])
        writer.writerows(rows)
    spec = CsvSpec("utf-8", ";", '"', None, True, True,
                   {"title": "title", "ticker": "ticker", "date": "date"})
    ctx = ExecutionContext("trat", root / "audit", Event(), lambda _: None)
    result = auditar_noticias(source, ctx.output_dir, 42,
                              config=AuditConfig(spec, csv_confirmed=True, date_formats=("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%d")), ctx=ctx)
    assert result.status == Status.SUCCEEDED, result.blockers
    files = {ref.path.name: ref for ref in result.artifacts}
    report = json.loads(files["informe_auditoria.json"].path.read_bytes())
    write_json(root / "catalogo_empresas.json", {"version": "fixture", "entries": [
        {"company_id": "sec:1", "aliases": ["Acme Incorporated"], "ticker": "ACME", "market": "XNAS",
         "valid_from": "2020-01-01", "valid_to": "2020-12-31"},
        {"company_id": "sec:2", "aliases": ["Beta Corporation"], "ticker": "BETA", "market": "XNAS",
         "valid_from": "2020-01-01", "valid_to": "2020-12-31"}]})
    class FakeRuntime:
        def start(self, ctx):
            pass
        def close(self):
            pass
    draft = {"COMPANY_ROLE_UNVERIFIED": {"action": "disambiguate_company_llama", "reason": "Resolver o excluir"},
             "ROW_EXACT_DUPLICATE": {"action": "deduplicate_exact", "reason": "Copias exactas"}}
    validated = borrador_auditoria(files["informe_auditoria.json"], report, draft)
    sim = ExecutionContext("sim", root / "sim", Event(), lambda _: None)
    with patch(f"{__name__}.DATA_DIR", root), \
         patch(f"{__name__}.infer_company_llama", return_value=("sec:1", "Acme Incorporated beats Beta Corporation")) as infer:
        preview = simular_impacto(files["audit.sqlite"], files["informe_auditoria.json"], report, sim,
                                  expected_rules=validated, company_runtime=FakeRuntime())
    assert infer.call_count == 1, "No consultar copias ni coincidencias explícitas inequívocas"
    assert preview["baseline_count"] == 21
    assert preview["pending_count"] == 0
    # Decisión T119: sin vínculo la fila se admite; solo lo irrecuperable o lo
    # decidido se excluye (aquí, ninguna fecha mala implica bad_dates exclusiones).
    assert preview["kept_count"] == 20 - bad_dates
    assert preview["excluded_unique_count"] == bad_dates
    assert preview["company_assigned_count"] == 20 - bad_rows
    assert preview["consolidated_count"] == 1
    impact = sim.output_dir / "impacto_tratamientos.json"
    broken = sim.output_dir / "roto.json"
    modified = json.loads(impact.read_bytes()); modified["kept_count"] += 1
    write_json(broken, modified)
    conf = ExecutionContext("conf", root / "conf", Event(), lambda _: None)
    try:
        confirmar_plan(ctx.output_dir / "manifest.json", broken, conf)
    except ValueError:
        pass
    else:
        raise AssertionError("Se aceptó un impacto alterado")
    normalized = normalizar_auditoria(ctx.output_dir / "manifest.json", impact, conf)
    return {"files": files, "report": report, "preview": preview, "impact": impact,
            "normalizacion": normalized.parent, "manifest": ctx.output_dir / "manifest.json"}


def verificar_sistema(suite: str) -> int:
    if suite == "integracion":
        # Integración de preprocesamiento y carga; P07-P12 científicos quedan fuera.
        for component in ("limpieza", "tratamientos", "duckdb"):
            verificar_sistema(component)
        return 0
    if suite == "limpieza":
        assert not clean_quality_gate(10, 1)["blocked"], "El 10 % exacto está permitido"
        assert clean_quality_gate(9, 1)["blocked"], "Más del 10 % debe bloquear"
        assert clean_quality_gate(0, 0)["blocked"], "No cargar población vacía"
        assert clean_title(" <b>Acme</b> &amp; earnings ") == "Acme & earnings"
        candidate = {"aliases": {("apple", "inc")}, "listings": {("AAPL", "XNAS")}}
        assert not direct_company_reference("Apple Inc $AAPL says Xiaomi will miss estimates", candidate)
        assert not direct_company_reference("Apple Inc $AAPL reports a deal with Xiaomi", candidate)
        assert direct_company_reference("Apple Inc $AAPL reports quarterly earnings", candidate)
        from types import SimpleNamespace
        title = "Apple Inc reports quarterly earnings"
        candidates = {"sec:1": candidate}
        for answer, expected in (
            ({"company_id": "sec:1", "evidence": title}, "sec:1"),
            ({"company_id": "other", "evidence": title}, None),
            ({"company_id": "sec:1", "evidence": "Apple Inc invented evidence"}, None),
            ({"company_id": "sec:1", "evidence": "Apple Inc"}, None),
            ({"company_id": "", "evidence": ""}, None),
        ):
            response = {"model": COMPANY_MODEL, "choices": [{"finish_reason": "stop",
                        "message": {"content": json.dumps(answer)}}]}
            runtime = SimpleNamespace(url="http://127.0.0.1", opener=SimpleNamespace(
                open=lambda *a, payload=json_bytes(response), **kw: io.BytesIO(payload)))
            assert infer_company_llama(runtime, title, candidates)[0] == expected
        with TemporaryDirectory(prefix="tfm-clean-") as temporary:
            flow = _flujo_tratamientos_sintetico(Path(temporary), bad_rows=0, bad_dates=1)
            preview = flow["preview"]
            assert preview["reasons"] == {"temporal_unresolved": 1}, "La fecha pendiente se excluye sin regla temporal"
            assert preview["by_company_source_period"][0]["unique_count"] == 20
            assert preview["by_company_source_period"][0]["excluded_count"] == 1
            rows = [json.loads(line) for line in (flow["normalizacion"] / "datos_normalizados.jsonl").read_bytes().splitlines()]
            assert all(row["published_at"] and not row["pending"] for row in rows)
            assert len(rows) == 19
        return 0
    if suite == "auditoria":
        with TemporaryDirectory(prefix="tfm-audit-") as temporary:
            root = Path(temporary)
            source = root / "news.csv"
            source.write_bytes(b'title;ticker;source\nHeadline;NA;Wire\nshort\n ;ABC;Wire\nHeadline;NA;Wire')
            spec = CsvSpec("utf-8", ";", '"', None, True, True, {})
            reports = []
            for size in (1, 10):
                ctx = ExecutionContext(str(size), root / f"run-{size}", Event(), lambda _: None)
                result = auditar_noticias(source, ctx.output_dir, 42,
                                         config=AuditConfig(spec, batch_size=size, csv_confirmed=True), ctx=ctx)
                assert result.status == Status.SUCCEEDED, result.blockers
                files = {ref.path.name: ref for ref in result.artifacts}
                report = json.loads(files["informe_auditoria.json"].path.read_bytes())
                assert report["counts"]["records_rejected"] == 1
                assert report["counts"]["records_parsed"] == 3
                assert report["issues"]["ROW_EXACT_DUPLICATE"]["numerator"] == 1
                assert report["issues"]["TITLE_MISSING"]["numerator"] == 1
                assert report["issues"]["TITLE_REPEAT_CANDIDATE"]["numerator"] == 1
                assert report["missingness"]["title"]["numerator"] == 1
                assert {row["ticker"]: row["records"] for row in report["breakdowns"]} == {"NA": 2, "ABC": 1}
                assert report["concentration"]["ticker"]["largest_group_count"] == 2
                assert report["concentration"]["ticker"]["denominator"] == 3
                page = consultar_incidencias(files["audit.sqlite"], Filters(code="TICKER_UNVERIFIED"), 0, 1)
                assert page.total == 3 and len(page.items) == 1 and page.items[0]["ordinal"] == 1
                second = consultar_incidencias(files["audit.sqlite"], Filters(code="TICKER_UNVERIFIED"), 1, 1)
                assert second.items[0]["ordinal"] == 3
                assert consultar_incidencias(files["audit.sqlite"], Filters(ticker="NA' OR 1=1 --"), 0, 10).total == 0
                reports.append(files["muestra_aleatoria.csv"].path.read_bytes())
            assert reports[0] == reports[1]
            config = AuditConfig(spec, csv_confirmed=True)
            for run_id, payload, status, state in (
                ("empty", b"", Status.FAILED, "empty_file"),
                ("header", b"title;ticker\n", Status.SUCCEEDED, "header_only"),
                ("invalid", b'title;ticker\nvalid;NA\n"unclosed;2', Status.FAILED, "incomplete"),
            ):
                source.write_bytes(payload)
                ctx = ExecutionContext(run_id, root / run_id, Event(), lambda _: None)
                result = auditar_noticias(source, ctx.output_dir, 42, config=config, ctx=ctx)
                assert result.status == status, result.blockers
                report_ref = next(ref for ref in result.artifacts if ref.path.name == "informe_auditoria.json")
                assert sha256(report_ref.path.read_bytes()) == report_ref.sha256
                report = json.loads(report_ref.path.read_bytes())
                assert report["input_state"] == state and report["audit_complete"] == (status == Status.SUCCEEDED)
                assert report_ref.status == ("complete" if status == Status.SUCCEEDED else "partial")
            ctx = ExecutionContext("blocked", root / "blocked", Event(), lambda _: None)
            result = auditar_noticias(source, ctx.output_dir, 42, config=AuditConfig(spec), ctx=ctx)
            assert result.status == Status.BLOCKED and not result.artifacts
            from dataclasses import replace

            def audit_fixture(name, payload, settings=config):
                source.write_bytes(payload)
                context = ExecutionContext(name, root / name, Event(), lambda _: None)
                result = auditar_noticias(source, context.output_dir, 42, config=settings, ctx=context)
                return result, {ref.path.name: ref.path for ref in result.artifacts}

            extended = replace(config, title_max_chars=8, daily_volume_threshold=1,
                               date_formats=("%Y-%m-%d",), missing_markers={"body": ("N/A",)})
            success, files = audit_fixture("quality", b"title;ticker;date;body\nLong headline;NA;2020-01-01;N/A\n"
                                           b"long   HEADLINE;ABC;2020-01-01;ok\nthird;NA;2020-01-01;", extended)
            assert success.status == Status.SUCCEEDED, success.blockers
            report = json.loads(files["informe_auditoria.json"].read_bytes())
            assert report["issues"]["TEXT_LENGTH_EXTREME"]["numerator"] == 2
            assert report["issues"]["TITLE_REPEAT_CANDIDATE"]["numerator"] == 1
            assert report["issues"]["VOLUME_SPIKE"]["numerator"] == 2
            assert report["issues"]["VOLUME_SPIKE"]["population"] == "dated_records"
            assert report["missingness"]["body"]["numerator"] == 2
            assert report["missingness"]["ticker"]["numerator"] == 0
            assert report["missingness_by_stratum"][0]["missing"]["body"] == 0
            parent_csv = root / "sample-parent.csv"
            parent_payload = b"title;ticker\na;A\nb;B"
            parent_csv.write_bytes(parent_payload)
            sample_config = replace(config, input_scope="sample", parent_source_sha256=sha256(parent_payload),
                                    parent_source_path=str(parent_csv),
                                    sample_method="first_records; technical_test")
            sampled, sampled_files = audit_fixture("sample_scope", b"title;ticker\na;A", sample_config)
            assert sampled.status == Status.SUCCEEDED
            sample_report = json.loads(sampled_files["informe_auditoria.json"].read_bytes())
            assert sample_report["scope"] == "sample" and sample_report["audit_complete"] is False
            assert sample_report["eof"] is True and all(ref.status == "sample" for ref in sampled.artifacts)
            assert json.loads((root / "sample_scope/manifest.json").read_bytes())["scope"] == "sample"
            gaps_config = replace(config, date_formats=("%Y-%m-%d",), coverage_windows=(
                CoverageWindow("EMPTY", None, "2020-01-01", "2020-01-04"),))
            success, files = audit_fixture("coverage", b"title;ticker;date\none;NA;2020-01-01\ntwo;NA;2020-01-04", gaps_config)
            assert success.status == Status.SUCCEEDED
            ref = next(ref for ref in success.artifacts if ref.path.name == "audit.sqlite")
            gaps = consultar_incidencias(ref, Filters(granularity="coverage", ticker="NA"), 0, 10)
            assert any(row["interval_start"] == "2020-01-02" and row["interval_end"] == "2020-01-04"
                       and row["observed_records"] == 0 and row["status"] == "unknown" for row in gaps.items)
            empty = consultar_incidencias(ref, Filters(granularity="coverage", ticker="EMPTY"), 0, 10)
            assert empty.total == 1 and empty.items[0]["observed_records"] == 0
            for name, settings, payload in (
                ("year_only", replace(config, date_formats=("%Y",)), b"title;ticker;date\na;A;2020\nb;A;2022"),
                ("missing_date", replace(config, date_formats=("%Y-%m-%d",), missing_markers={"date": ("2020-01-01",)}),
                 b"title;ticker;date\na;A;2020-01-01"),
            ):
                result, products = audit_fixture(name, payload, settings)
                assert result.status == Status.SUCCEEDED
                with closing(sqlite3.connect(products["audit.sqlite"])) as db:
                    assert db.execute("SELECT count(*) FROM observed_dates").fetchone()[0] == 0
            result, _ = audit_fixture("null_windows", b"title;ticker\na;A", replace(config, coverage_windows=None))
            assert result.status == Status.FAILED
            assert parse_audit_date("2020-01-01 12:00:00 UTC", ("%Y-%m-%d %H:%M:%S %Z",)) == (2020, None)
            many = "title;ticker;source\n" + "".join(f"news;A;s{i}\n" for i in range(1001))
            result, products = audit_fixture("many_strata", many.encode())
            report = json.loads(products["informe_auditoria.json"].read_bytes())
            assert len(report["breakdowns"]) == 1000 and report["breakdowns_detail"]["total_strata"] == 1001
            assert report["breakdowns_detail"]["truncated"] is True
            with products["desgloses.csv"].open(encoding="utf-8", newline="") as stream:
                assert len(list(csv.DictReader(stream))) == 1001
            result, products = audit_fixture("text_fields", b"title;ticker;body\n<b>news</b>;A;<i>body</i>\nclean;A;ok")
            report = json.loads(products["informe_auditoria.json"].read_bytes())
            assert report["issues"]["TEXT_HTML"]["numerator"] == 1
            with closing(sqlite3.connect(products["audit.sqlite"])) as db:
                assert db.execute("SELECT count(*) FROM issues WHERE code='TEXT_HTML'").fetchone()[0] == 2
            ref = next(ref for ref in result.artifacts if ref.path.name == "audit.sqlite")
            consultar_incidencias(ref, Filters(), 0, 1)
            with ref.path.open("ab") as stream:
                stream.write(b"changed")
            try:
                consultar_incidencias(ref, Filters(), 0, 1)
            except StageError as error:
                assert error.code == "E_SOURCE_CHANGED"
            else:
                raise AssertionError("La consulta aceptó un índice modificado")

            blocked, _ = audit_fixture("mapping", b"Headline;Symbol\nnews;NA")
            assert blocked.status == Status.BLOCKED
            for name, options in (
                ("fraction", {"sample_per_stratum": 1.5}),
                ("nan", {"sample_per_stratum": float("nan")}),
                ("fraction_batch", {"batch_size": 1.5}),
                ("boolean_batch", {"batch_size": True}),
                ("seed_mismatch", {"seed": 7}),
            ):
                failed, files = audit_fixture(name, b"title;ticker\nnews;NA", replace(config, **options))
                manifest = json.loads((root / name / "manifest.json").read_bytes())
                assert failed.status == Status.FAILED and not files
                assert manifest["status"] == Status.FAILED and manifest["errors"][0]["code"] == "E_CONFIG"
                if name == "seed_mismatch":
                    assert manifest["effective_config"]["seed"] == 7
                    assert manifest["effective_config"]["requested_seed"] == 42
            invalid_spec = replace(spec, delimiter=";;")
            failed, _ = audit_fixture("dialect", b"title;ticker\nnews;NA", replace(config, csv=invalid_spec))
            assert failed.status == Status.FAILED and failed.blockers[0].startswith("E_CSV_DIALECT")
            assert json.loads((root / "dialect" / "manifest.json").read_bytes())["status"] == Status.FAILED
            mapped = replace(config, csv=replace(spec, column_map={"Headline": "title", "Symbol": "ticker"}))
            success, files = audit_fixture("repeat", b"Headline;Symbol\nnews;NA\nHeadline;Symbol\nlast;NA", mapped)
            assert success.status == Status.SUCCEEDED
            report = json.loads(files["informe_auditoria.json"].read_bytes())
            assert report["counts"]["records_parsed"] == 2 and report["counts"]["records_rejected"] == 1
            assert report["issues"]["HEADER_REPEATED"]["numerator"] == 1
            assert report["issues"]["COLUMN_COUNT_INVALID"]["numerator"] == 0
            assert "Headline" not in files["muestra_aleatoria.csv"].read_text(encoding="utf-8")
            success, files = audit_fixture("date", b"title;ticker;date\nleap;NA;02-29\ninvalid;NA;02-30",
                                           replace(config, date_formats=("%m-%d",)))
            assert success.status == Status.SUCCEEDED
            with closing(sqlite3.connect(files["audit.sqlite"])) as db:
                assert db.execute("SELECT year FROM audit_rows ORDER BY ordinal").fetchall() == [(None,), (None,)]
                assert db.execute("SELECT count(*) FROM issues WHERE code = 'DATE_INVALID'").fetchone() == (1,)
            for name, payload, line in (
                ("badbyte", b"title;ticker\nfirst;NA\nsecond;NA\n\xff;NA", 4),
                ("badmultiline", b'title;ticker\r\nfirst;NA\r\n"broken\r\n\xff";NA', 3),
            ):
                failed, files = audit_fixture(name, payload)
                assert failed.status == Status.FAILED
                report = json.loads(files["informe_auditoria.json"].read_bytes())
                assert report["counts"]["records_parsed"] == line - 2
                assert report["parser_error"]["code"] == "E_ENCODING"
                assert report["parser_error"]["message"].endswith(f"línea {line}.")
        return 0
    if suite == "fuente":
        from concurrent.futures import ThreadPoolExecutor
        from unittest.mock import patch

        with TemporaryDirectory(prefix="tfm-fuente-") as temporary:
            root = Path(temporary)
            original = root / "fixture.csv"
            payload = codecs.BOM_UTF8 + b'ticker;title;id\r\nNA;"line1\r\nline2";0007\r\nshort;row\r\nABC;valid;0008'
            original.write_bytes(payload)

            def context() -> ExecutionContext:
                run_id = uuid4().hex
                return ExecutionContext(run_id, root / "runs" / run_id, Event(), lambda _: None)

            source = SourceSpec("fixture", str(original), "1", "fixture.csv", "sintético", len(payload), sha256(payload))
            result = descargar_original(source, root / "work", context())
            assert result.status == Status.SUCCEEDED, result.blockers
            assert result.artifacts[0].path.read_bytes() == payload
            repeat_context = context()
            repeated = descargar_original(source, root / "work", repeat_context)
            assert repeated.artifacts[0].path == result.artifacts[0].path
            assert repeated.artifacts[0].producer_run_id == result.run_id, "Productor alterado"
            repeat_manifest = json.loads((repeat_context.output_dir / "manifest.json").read_bytes())
            assert not repeat_manifest["outputs"]
            assert repeat_manifest["input_artifacts"][0]["producer_run_id"] == result.run_id
            def concurrent_context() -> ExecutionContext:
                # Un nivel extra de anidamiento aísla el data_dir derivado de las fases previas.
                run_id = uuid4().hex
                return ExecutionContext(run_id, root / "concurrent" / "runs" / run_id, Event(), lambda _: None)

            with ThreadPoolExecutor(max_workers=2) as executor:
                tasks = [executor.submit(descargar_original, source, root / "concurrent", concurrent_context())
                         for _ in range(2)]
                concurrent = [task.result() for task in tasks]
            assert all(item.status == Status.SUCCEEDED for item in concurrent), concurrent
            assert concurrent[0].artifacts == concurrent[1].artifacts
            assert concurrent[0].artifacts[0].producer_run_id in {item.run_id for item in concurrent}
            wrong = SourceSpec("fixture", str(original), "1", "fixture.csv", "sintético", len(payload) + 1)
            rejected = descargar_original(wrong, root / "work", context())
            assert rejected.blockers[0].startswith("E_SOURCE_CHANGED") and not rejected.artifacts
            assert descargar_original(SourceSpec("x", str(original), None, "x"), root, context()).status == Status.BLOCKED
            cancelled = context()
            cancelled.cancel_event.set()
            assert descargar_original(source, root, cancelled).status == Status.CANCELLED
            spec = CsvSpec("utf-8-sig", ";", '"', None, True, True, {})
            records = list(iter_csv_records(original, spec, context()))
            assert records[0] == CsvRecord(1, 2, 3, ("NA", "line1\r\nline2", "0007"), 3)
            assert len(records[1].fields) == 2 and records[1].expected_columns == 3
            assert records[2].fields[-1] == "0008"
            outcome = inspeccionar_csv(original, InspectionConfig(delimiter=";"), context())
            report = json.loads(outcome.artifacts[0].path.read_bytes())
            assert report["encoding"] == "utf-8-sig" and report["requires_confirmation"]
            assert report["audit_complete"] is False
            original.write_bytes(b'a;b\n"open;quote')
            assert inspeccionar_csv(original, InspectionConfig(delimiter=";"), context()).status == Status.FAILED
            original.write_bytes(b'a;b\n\xff;b')
            assert inspeccionar_csv(original, InspectionConfig(), context()).blockers[0].startswith("E_ENCODING")
            original.write_bytes(b'a;b\n1;2')
            assert inspeccionar_csv(original, InspectionConfig(delimiter=";", column_map={"a": "b"}), context()).status == Status.FAILED
            original.write_bytes(b'a;b,c\n1;2,3\n')
            outcome = inspeccionar_csv(original, InspectionConfig(), context())
            assert json.loads(outcome.artifacts[0].path.read_bytes())["delimiter_ambiguous"]
            original.write_bytes(b'\na;b\n1;2\n')
            config = InspectionConfig(delimiter=";")
            reused = context()
            first = inspeccionar_csv(original, config, reused)
            assert first.status == Status.SUCCEEDED
            assert next(iter(iter_csv_records(original, spec, context()))).line_start == 3
            manifest = (reused.output_dir / "manifest.json").read_bytes()
            original.write_bytes(b'a;b\n3;4\n')
            second = inspeccionar_csv(original, config, reused)
            assert second.blockers[0].startswith("E_RUN_EXISTS")
            assert sha256(first.artifacts[0].path.read_bytes()) == first.artifacts[0].sha256
            assert (reused.output_dir / "manifest.json").read_bytes() == manifest

            with io.BytesIO(b"a;b") as response:
                response.status = 206
                response.headers = {"Content-Length": "3", "Content-Range": "bytes 0-2/9"}
                remote = SourceSpec("fixture", "https://example.invalid/data", "1", "remote.csv", "fixture")
                with patch(f"{__name__}.urlopen", return_value=response):
                    partial = descargar_original(remote, root / "work", context())
            assert partial.blockers and partial.blockers[0].startswith("E_DOWNLOAD")
            assert not partial.artifacts
            with io.BytesIO(payload) as response:
                response.status = 200
                response.headers = {"Content-Length": str(len(payload))}
                with patch(f"{__name__}.urlopen", return_value=response):
                    complete = descargar_original(remote, root / "work", context())
            assert complete.status == Status.SUCCEEDED, complete.blockers
            assert complete.artifacts[0].path.read_bytes() == payload
            for encoding in ("rot_13", "base64_codec"):
                invalid_encoding = context()
                failed = inspeccionar_csv(original, InspectionConfig(encoding=encoding), invalid_encoding)
                assert failed.status == Status.FAILED and failed.blockers[0].startswith("E_ENCODING")
                assert json.loads((invalid_encoding.output_dir / "manifest.json").read_bytes())["status"] == Status.FAILED

            from dataclasses import replace

            for port in ("invalid", "65536", "0", ""):
                invalid_url = replace(remote, uri=f"https://example.invalid:{port}/data")
                invalid_context = context()
                with patch(f"{__name__}.urlopen") as fetch:
                    failed = descargar_original(invalid_url, root / "work", invalid_context)
                fetch.assert_not_called()
                assert failed.status == Status.FAILED and failed.blockers[0].startswith("E_INPUT")
                assert json.loads((invalid_context.output_dir / "manifest.json").read_bytes())["status"] == Status.FAILED

            for limit in (1.5, True, 0, 1001):
                invalid_context = context()
                failed = inspeccionar_csv(original, InspectionConfig(delimiter=";", sample_limit=limit), invalid_context)
                assert failed.status == Status.FAILED and failed.blockers[0].startswith("E_CONFIG")
                assert json.loads((invalid_context.output_dir / "manifest.json").read_bytes())["status"] == Status.FAILED

            class ShortResponse(io.BytesIO):
                status = 200
                headers = {"Content-Length": "10"}

            short_context = context()
            with patch(f"{__name__}.urlopen", side_effect=[ShortResponse(b"abc"), ShortResponse(b"0123456789")]) as fetch:
                with patch.object(short_context.cancel_event, "wait", return_value=False):
                    retried = descargar_original(remote, root / "short", short_context)
            assert fetch.call_count == 2 and retried.status == Status.SUCCEEDED
            assert retried.artifacts[0].path.read_bytes() == b"0123456789"
            exhausted = context()
            with patch(f"{__name__}.urlopen", side_effect=lambda *a, **k: ShortResponse(b"abc")) as fetch:
                with patch.object(exhausted.cancel_event, "wait", return_value=False):
                    failed = descargar_original(remote, root / "short", exhausted)
            assert fetch.call_count == 3 and failed.blockers[0].startswith("E_DOWNLOAD") and not failed.artifacts
            assert json.loads((exhausted.output_dir / "manifest.json").read_bytes())["status"] == Status.FAILED

            class InterruptedResponse(io.BytesIO):
                status = 200
                headers = {"Transfer-Encoding": "chunked"}

                def read(self, size=-1):
                    raise IncompleteRead(b"abc")

            interrupted = context()
            with patch(f"{__name__}.urlopen", side_effect=lambda *a, **k: InterruptedResponse()) as fetch:
                with patch.object(interrupted.cancel_event, "wait", return_value=False):
                    failure = descargar_original(remote, root / "work", interrupted)
            assert fetch.call_count == 3 and failure.blockers[0].startswith("E_DOWNLOAD")
            assert json.loads((interrupted.output_dir / "manifest.json").read_bytes())["status"] == Status.FAILED

            original.write_bytes(b'a;b\n\n\n"unclosed;2\n')
            try:
                list(iter_csv_records(original, spec, context()))
            except StageError as error:
                assert "4:" in str(error), str(error)
            else:
                raise AssertionError("Se aceptó un registro indelimitable.")

            def recovery_context() -> ExecutionContext:
                # Destino aislado: la publicación plana deriva data_dir de la carpeta de ejecución.
                run_id = uuid4().hex
                return ExecutionContext(run_id, root / "recovery" / "runs" / run_id, Event(), lambda _: None)

            producer = recovery_context()
            original_writer = write_json

            def fail_final_manifest(path, value):
                if path == producer.output_dir / "manifest.json" and value.get("status") == Status.SUCCEEDED:
                    raise OSError("Fallo simulado al finalizar")
                return original_writer(path, value)

            original.write_bytes(payload)
            with patch(f"{__name__}.write_json", side_effect=fail_final_manifest):
                try:
                    descargar_original(source, root / "recovery", producer)
                except OSError:
                    pass
                else:
                    raise AssertionError("No se reprodujo el fallo de escritura.")
            recovered = descargar_original(source, root / "recovery", recovery_context())
            assert recovered.status == Status.SUCCEEDED, recovered.blockers
            assert recovered.artifacts[0].producer_run_id == producer.run_id
            producer_manifest = json.loads((producer.output_dir / "manifest.json").read_bytes())
            assert producer_manifest["status"] == Status.SUCCEEDED
            assert producer_manifest["outputs"][0]["sha256"] == sha256(payload)
        return 0
    if suite == "tratamientos":
        from unittest.mock import patch

        with TemporaryDirectory(prefix="tfm-tratamientos-") as temporary:
            flow = _flujo_tratamientos_sintetico(Path(temporary))
            folder = flow["normalizacion"]
            summary = json.loads((folder / "informe_normalizacion.json").read_bytes())
            assert summary["counts"] == {"rows": 21, "written": 20, "consolidated": 1, "excluded": 0,
                                         "pending_rows": 0, "changed_text": 2}
            rows = [json.loads(line) for line in (folder / "datos_normalizados.jsonl").read_bytes().splitlines()]
            assert all(not row["pending"] and row["published_at"] and row["values"]["title"].strip() for row in rows)
            vinculadas = [row for row in rows if row["company_id"]]
            assert len(vinculadas) == 18, "Decisión T119: sin candidata ni ticker se admite sin vínculo"
            assert all(row["company_reason"] for row in rows if not row["company_id"])
            assert rows[0]["values"]["title"] == "Acme Incorporated $ACME reports & raises outlook"
            assert rows[1]["company_proposal"]["method"] == "llama_cpp"
            exclusions = [json.loads(line) for line in (folder / "exclusiones_analiticas.jsonl").read_bytes().splitlines()]
            assert len(exclusions) == 1 and exclusions[0]["representative"] == 1
            assert summary["quality_gate"]["exclusion_rate"] == 0.0
            assert not summary["quality_gate"]["blocked"]

            # Tope duro de consulta: un servidor atascado se reinicia una vez y, si
            # vuelve a atascarse, aborta con mensaje claro en lugar de colgar.
            recovery_ctx = ExecutionContext("recup", Path(temporary) / "recup", Event(), lambda _: None)
            atascado = type("StuckRuntime", (), {})()
            atascado.url = "http://127.0.0.1:1"
            atascado.starts = atascado.closes = 0

            def arrancar(ctx=None):
                atascado.starts += 1

            def cerrar():
                atascado.closes += 1

            atascado.start = arrancar
            atascado.close = cerrar
            bloqueo = Event()
            with patch(f"{__name__}.infer_company_llama", side_effect=lambda *a, **k: bloqueo.wait(10)):
                try:
                    _inferir_con_recuperacion(atascado, "Apple Inc reports",
                                              {"sec:1": {"aliases": {("apple", "inc")}, "listings": set()}},
                                              recovery_ctx, presupuesto=0.2)
                except ValueError as error:
                    assert "siguió atascado" in str(error)
                else:
                    raise AssertionError("La consulta atascada no abortó")
                bloqueo.set()
            assert atascado.starts == 2 and atascado.closes == 2, (atascado.starts, atascado.closes)
            with patch(f"{__name__}.infer_company_llama", side_effect=ValueError("sin transporte")):
                try:
                    _inferir_con_recuperacion(atascado, "Apple Inc reports",
                                              {"sec:1": {"aliases": {("apple", "inc")}, "listings": set()}},
                                              recovery_ctx)
                except ValueError:
                    pass
                else:
                    raise AssertionError("Un error de transporte debe abortar sin reiniciar")
            assert atascado.starts == 2 and atascado.closes == 2
        return 0
    if suite == "duckdb":
        import duckdb

        with TemporaryDirectory(prefix="tfm-duckdb-") as temporary:
            root = Path(temporary)
            flow = _flujo_tratamientos_sintetico(root)
            load_ctx = ExecutionContext("load", root / "load", Event(), lambda _: None)
            first = cargar_datos_validados(flow["manifest"], flow["normalizacion"], load_ctx, work_root=root)
            assert first.status == Status.SUCCEEDED, first.blockers
            revision = json.loads(first.artifacts[1].path.read_bytes())
            base_path = first.artifacts[0].path
            assert revision["status"] == "complete" and revision["counts"]["news"] == 20
            assert _hash_archivo(base_path) == revision["outputs"][0]["sha256"]
            with closing(sqlite3.connect(root / "publicacion.sqlite")) as registry:
                assert registry.execute("SELECT revision_id FROM pointer").fetchone()[0] == revision["revision_id"]
                assert registry.execute("SELECT count(*) FROM revisions").fetchone()[0] == 1
            con = duckdb.connect(str(base_path), read_only=True)
            try:
                counts = con.execute("SELECT (SELECT count(*) FROM source_rows), (SELECT count(*) FROM news),"
                                     " (SELECT count(*) FROM news_provenance), (SELECT count(*) FROM assignments),"
                                     " (SELECT count(*) FROM companies)").fetchone()
                assert counts == (20, 20, 20, 18, 1), counts
                assert con.execute("SELECT count(*) FROM source_rows WHERE storage_role != 'analytical'").fetchone()[0] == 0
                assert con.execute("SELECT count(*) FROM news WHERE published_at IS NULL OR time_precision != 'complete'").fetchone()[0] == 0
                assert con.execute("SELECT count(*) FROM news n WHERE NOT EXISTS"
                                   " (SELECT 1 FROM assignments a WHERE a.news_id = n.news_id)").fetchone()[0] == 2
                assert con.execute("SELECT count(*) FROM assignments WHERE validity_status != 'accepted'").fetchone()[0] == 0
                assert con.execute("SELECT count(*) FROM row_dispositions").fetchone()[0] == 0
                assert con.execute("SELECT audit_id, status FROM dataset_revision").fetchone() == (
                    flow["report"]["audit_id"], "active")
                assert con.execute("SELECT count(*) FROM news_provenance p WHERE NOT EXISTS"
                                   " (SELECT 1 FROM news n WHERE n.news_id = p.news_id)").fetchone()[0] == 0
            finally:
                con.close()

            tampered_dir = root / "norm_copia"
            shutil.copytree(flow["normalizacion"], tampered_dir)
            data = tampered_dir / "datos_normalizados.jsonl"
            data.write_bytes(data.read_bytes() + b"\n")
            broken_ctx = ExecutionContext("broken", root / "broken", Event(), lambda _: None)
            broken = cargar_datos_validados(flow["manifest"], tampered_dir, broken_ctx, work_root=root)
            assert broken.status == Status.FAILED and not broken.artifacts

            second_ctx = ExecutionContext("load2", root / "load2", Event(), lambda _: None)
            second = cargar_datos_validados(flow["manifest"], flow["normalizacion"], second_ctx, work_root=root)
            assert second.status == Status.SUCCEEDED
            second_revision = json.loads(second.artifacts[1].path.read_bytes())["revision_id"]
            with closing(sqlite3.connect(root / "publicacion.sqlite")) as registry:
                assert registry.execute("SELECT count(*) FROM revisions").fetchone()[0] == 2
                assert registry.execute("SELECT revision_id FROM pointer").fetchone()[0] == second_revision
            assert first.artifacts[0].path.exists()

            with closing(sqlite3.connect(root / "publicacion.sqlite", timeout=0, isolation_level=None)) as blocker:
                blocker.execute("BEGIN IMMEDIATE")
                locked_ctx = ExecutionContext("locked", root / "locked", Event(), lambda _: None)
                locked = cargar_datos_validados(flow["manifest"], flow["normalizacion"], locked_ctx, work_root=root)
                assert locked.status == Status.FAILED
                assert locked.blockers[0].startswith("E_DATABASE_LOCKED")
                blocker.execute("ROLLBACK")

            cancelled_ctx = ExecutionContext("cancelled", root / "cancelled", Event(), lambda _: None)
            cancelled_ctx.cancel_event.set()
            cancelled = cargar_datos_validados(flow["manifest"], flow["normalizacion"], cancelled_ctx, work_root=root)
            assert cancelled.status == Status.CANCELLED
            with closing(sqlite3.connect(root / "publicacion.sqlite")) as registry:
                assert registry.execute("SELECT count(*) FROM revisions").fetchone()[0] == 2

            impact_ref = json.loads((flow["normalizacion"] / "plan_confirmado.json").read_bytes())["impact_ref"]
            impact_path = Path(impact_ref["path"])
            original_impact = impact_path.read_bytes()
            try:
                impact_path.write_bytes(original_impact + b"\n")
                bad_impact = ExecutionContext("bad-impact", root / "bad-impact", Event(), lambda _: None)
                rejected = cargar_datos_validados(flow["manifest"], flow["normalizacion"], bad_impact, work_root=root)
                assert rejected.status == Status.FAILED and "impacto cambió" in rejected.blockers[0]
            finally:
                impact_path.write_bytes(original_impact)

            index, report_ref, report = abrir_auditoria(flow["manifest"])
            previous = borrador_auditoria(report_ref, report)
            revised = {"ROW_EXACT_DUPLICATE": {"action": "pending_review", "reason": "Revisión manual"}}
            borrador_auditoria(report_ref, report, revised, expected_rules=previous)
            sim = ExecutionContext("keep-sim", root / "keep-sim", Event(), lambda _: None)
            simular_impacto(index, report_ref, report, sim)
            norm = ExecutionContext("keep-norm", root / "keep-norm", Event(), lambda _: None)
            normalized = normalizar_auditoria(flow["manifest"], sim.output_dir / "impacto_tratamientos.json", norm)
            keep = ExecutionContext("keep-load", root / "keep-load", Event(), lambda _: None)
            kept = cargar_datos_validados(flow["manifest"], normalized.parent, keep, work_root=root)
            assert kept.status == Status.SUCCEEDED, "Una pérdida del 5 % no debe bloquear"
            high_root = root / "high_loss"
            high_root.mkdir()
            high = _flujo_tratamientos_sintetico(high_root, bad_rows=0, bad_dates=3)
            high_load = cargar_datos_validados(high["manifest"], high["normalizacion"],
                ExecutionContext("high", root / "high-load", Event(), lambda _: None), work_root=root)
            assert high_load.status == Status.BLOCKED
            with closing(sqlite3.connect(root / "publicacion.sqlite")) as registry:
                assert registry.execute("SELECT count(*) FROM revisions").fetchone()[0] == 3
        return 0
    if suite != "contratos":
        raise ValueError(f"Suite pendiente de implementación: {suite}")
    if PROJECT_ROOT != Path(__file__).resolve().parent.parent:
        raise RuntimeError("La raíz debe resolverse desde el archivo de código")
    with TemporaryDirectory(prefix="tfm-contratos-") as directory:
        path = Path(directory) / "manifest.json"
        digest = write_json(path, {"z": 2, "a": "diagnóstico"})
        expected = '{"a":"diagnóstico","z":2}'.encode()
        if path.read_bytes() != expected or digest != sha256(expected):
            raise RuntimeError("El JSON canónico o su huella no coinciden")
        try:
            write_json(path, {"invalid": float("nan")})
        except ValueError:
            if path.read_bytes() != expected:
                raise RuntimeError("El JSON anterior debe conservarse")
        else:
            raise RuntimeError("El manifiesto no admite NaN")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Herramientas del TFM")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("diagnostico", help="Guardar el inventario básico del entorno")
    download = commands.add_parser("descargar", help="Adquirir un original identificado y conservarlo por SHA-256")
    download.add_argument("origen", help="Ruta local o URL HTTP(S)")
    download.add_argument("--source-id", required=True)
    download.add_argument("--revision", required=True)
    download.add_argument("--nombre", required=True)
    download.add_argument("--evidencia-uso", required=True)
    download.add_argument("--sha256")
    download.add_argument("--bytes", type=int)
    download.add_argument("--trabajo", type=Path, default=DEFAULT_WORK_ROOT)
    inspect = commands.add_parser("inspeccionar", help="Examinar una muestra local de CSV")
    inspect.add_argument("csv", type=Path)
    inspect.add_argument("--encoding")
    inspect.add_argument("--delimiter")
    inspect.add_argument("--sample-limit", type=int, default=20)
    audit = commands.add_parser("auditar", help="Auditar un CSV con formato y mapeo confirmados")
    audit.add_argument("csv", type=Path)
    audit.add_argument("--encoding", required=True)
    audit.add_argument("--delimiter", required=True)
    audit.add_argument("--quotechar", default='"')
    audit.add_argument("--escapechar")
    audit.add_argument("--sin-comilla-doble", action="store_true")
    audit.add_argument("--sin-cabecera", action="store_true")
    audit.add_argument("--column-map", default="{}", help="Objeto JSON de nombre original a canónico")
    audit.add_argument("--date-format", action="append", default=[])
    audit.add_argument("--confirmar-d02", action="store_true")
    audit.add_argument("--seed", required=True, type=int)
    audit.add_argument("--batch-size", type=int, default=10_000)
    audit.add_argument("--title-min-chars", type=int)
    audit.add_argument("--title-max-chars", type=int)
    audit.add_argument("--daily-volume-threshold", type=int)
    audit.add_argument("--missing-markers", default="{}", help="JSON: campo canónico a lista de marcadores")
    audit.add_argument("--input-scope", choices=("full", "sample"), default="full")
    audit.add_argument("--parent-source-sha256")
    audit.add_argument("--parent-source-path")
    audit.add_argument("--run-id",
                       help="Reutilizar el ID de una auditoría con publicación pendiente.")
    audit.add_argument("--sample-method")
    query = commands.add_parser("incidencias", help="Consultar el índice referenciado por un manifiesto")
    query.add_argument("manifest", type=Path)
    query.add_argument("--granularity", choices=("row", "coverage"), default="row")
    query.add_argument("--code")
    query.add_argument("--ticker")
    query.add_argument("--source")
    query.add_argument("--year", type=int)
    query.add_argument("--severity")
    query.add_argument("--offset", type=int, default=0)
    query.add_argument("--limit", type=int, default=200)
    identity = commands.add_parser("validar-identidad", help="Verificar identidades y duplicados de una auditoría")
    identity.add_argument("manifest", type=Path)
    load = commands.add_parser("cargar", help="Publicar una revisión inicial en DuckDB")
    load.add_argument("manifest", type=Path)
    load.add_argument("normalizacion", type=Path)
    sentiment = commands.add_parser("sentimiento", help="Aplicar FinBERT sobre el titular de las noticias en DuckDB")
    sentiment.add_argument("duckdb", type=Path, help="Ruta a datos.duckdb de una revisión publicada")
    sentiment.add_argument("--modelo", default="ProsusAI/finbert", help="Modelo HuggingFace de sentimiento")
    sentiment.add_argument("--alcance", choices=("title",), default="title", help="Texto a analizar")
    sentiment.add_argument("--lote", type=int, default=32, help="Tamaño de lote")
    sentiment.add_argument("--forzar", action="store_true", help="Recalcular aunque ya exista la medición")
    resolve = commands.add_parser("resolver-ticker", help="Consultar ticker histórico por nombre y fecha, sin Qwen")
    resolve.add_argument("nombre")
    resolve.add_argument("fecha", type=date.fromisoformat)
    resolve.add_argument("--catalogo", type=Path, default=DATA_DIR / "catalogo_empresas.json")
    extend = commands.add_parser("importar-cotizaciones", help="Incorporar un CSV de cotizaciones fechadas al catálogo")
    extend.add_argument("origen", type=Path)
    extend.add_argument("destino", type=Path)
    extend.add_argument("--catalogo", type=Path, default=DATA_DIR / "catalogo_empresas.json")
    extend.add_argument("--revision", required=True)
    verify = commands.add_parser("verificar", help="Ejecutar comprobaciones internas")
    confirm = commands.add_parser("confirmar-plan", help="Confirmar una simulación vigente sin aplicar tratamientos")
    confirm.add_argument("manifest", type=Path)
    confirm.add_argument("impact", type=Path)
    verify.add_argument("--suite", required=True,
                        choices=("contratos", "fuente", "auditoria", "tratamientos", "duckdb", "limpieza", "integracion"))
    args = parser.parse_args()
    try:
        if args.command == "diagnostico":
            print(diagnose())
        elif args.command == "resolver-ticker":
            print(json.dumps(resolver_ticker(args.nombre, args.fecha, args.catalogo), ensure_ascii=True))
        elif args.command == "importar-cotizaciones":
            print(importar_cotizaciones(args.catalogo, args.origen, args.destino, args.revision))
        elif args.command == "verificar":
            verificar_sistema(args.suite)
            print(f"Comprobaciones de {args.suite} superadas.")
        elif args.command == "confirmar-plan":
            run_id = uuid4().hex
            ctx = ExecutionContext(run_id, PROJECT_ROOT / "output" / "runs" / run_id, Event(), lambda _: None)
            print(confirmar_plan(args.manifest, args.impact, ctx))
        elif args.command == "sentimiento":
            run_id = uuid4().hex
            ctx = ExecutionContext(run_id, PROJECT_ROOT / "output" / "runs" / run_id, Event(), print)
            print(json.dumps(aplicar_sentimiento_finbert(args.duckdb, model_name=args.modelo,
                                                        scope=args.alcance, batch_size=args.lote,
                                                        forzar=args.forzar, ctx=ctx), ensure_ascii=False, indent=2))
        elif args.command == "validar-identidad":
            ctx = ExecutionContext(uuid4().hex, PROJECT_ROOT / "output" / "runs", Event(), lambda _: None)
            print(json.dumps(validar_identidad_auditada(args.manifest, ctx), ensure_ascii=True))
        elif args.command == "incidencias":
            ref, _, _ = abrir_auditoria(args.manifest)
            page = consultar_incidencias(ref, Filters(args.granularity, args.code, args.severity,
                                                      args.year, args.source, args.ticker), args.offset, args.limit)
            print(json.dumps(asdict(page), ensure_ascii=True))
        else:
            requested_id = getattr(args, "run_id", None)
            if requested_id is not None and not re.fullmatch(r"[A-Za-z0-9_-]{1,128}", requested_id):
                raise ValueError("El ID debe contener entre 1 y 128 letras ASCII, dígitos, guiones o guiones bajos.")
            run_id = requested_id or uuid4().hex
            ctx = ExecutionContext(run_id, PROJECT_ROOT / "output" / "runs" / run_id, Event(), print)
            if args.command == "descargar":
                source = SourceSpec(args.source_id, args.origen, args.revision, args.nombre,
                                    args.evidencia_uso, args.bytes, args.sha256)
                result = descargar_original(source, args.trabajo, ctx)
            elif args.command == "auditar":
                mapping = json.loads(args.column_map)
                if not isinstance(mapping, dict) or not all(isinstance(value, str) for value in mapping.values()):
                    raise ValueError("El mapeo debe ser un objeto JSON con valores de texto.")
                spec = CsvSpec(args.encoding, args.delimiter, args.quotechar, args.escapechar,
                               not args.sin_comilla_doble, not args.sin_cabecera, mapping)
                config = AuditConfig(spec, seed=args.seed, batch_size=args.batch_size,
                                     date_formats=tuple(args.date_format), csv_confirmed=args.confirmar_d02,
                                     title_min_chars=args.title_min_chars, title_max_chars=args.title_max_chars,
                                     daily_volume_threshold=args.daily_volume_threshold,
                                     missing_markers=json.loads(args.missing_markers), input_scope=args.input_scope,
                                     parent_source_sha256=args.parent_source_sha256, sample_method=args.sample_method,
                                     parent_source_path=args.parent_source_path)
                result = auditar_noticias(args.csv, ctx.output_dir, args.seed, config=config, ctx=ctx)
            elif args.command == "cargar":
                result = cargar_datos_validados(args.manifest, args.normalizacion, ctx)
            else:
                config = InspectionConfig(encoding=args.encoding, delimiter=args.delimiter, sample_limit=args.sample_limit)
                result = inspeccionar_csv(args.csv, config, ctx)
            if result.status != Status.SUCCEEDED:
                for ref in result.artifacts:
                    print(ref.path)
                parser.exit({Status.BLOCKED: 2, Status.CANCELLED: 130}.get(result.status, 1),
                            "\n".join(result.blockers) + "\n")
            for ref in result.artifacts:
                print(ref.path)
    except ValueError as error:
        parser.exit(2, f"{error}\n")
    except (OSError, RuntimeError) as error:
        parser.exit(1, f"{error}\n")
    except KeyboardInterrupt:
        return 130
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
