# /// script
# requires-python = "==3.14.7"
# dependencies = ["duckdb==2.0.0", "pytz==2026.6", "torch==2.11.0+cu128; sys_platform == 'win32'", "torch==2.11.0; sys_platform != 'win32'", "transformers==4.57.6", "exchange-calendars==4.11.3", "numpy==2.5.5", "pypdf==7.1.0", "cryptography==50.0.2"]
# [tool.uv.sources]
# torch = { index = "pytorch-cu128", marker = "sys_platform == 'win32'" }
# [[tool.uv.index]]
# name = "pytorch-cu128"
# url = "https://download.pytorch.org/whl/cu128"
# explicit = true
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
from bisect import bisect_right
from html import unescape
from itertools import chain
from collections.abc import Callable, Iterator
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack, closing, contextmanager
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

    def resolver_respuesta(respuesta, title, candidates, original_ticker, day):
        company, evidence = respuesta
        ticker = market = None
        method = "llama_cpp" if company else "pending"
        if company:
            ticker, market = historical_company_listing(title, candidates[company]["listings"])
        elif original_ticker:
            fecha = date.fromisoformat(day) if day else None
            matches = [(comp, m) for comp, start, end, m in por_ticker.get(original_ticker, ())
                       if fecha is None or start <= fecha <= end]
            companies = {comp for comp, _ in matches}
            if len(companies) <= 1:
                company = next(iter(companies)) if companies else f"orig:{original_ticker}"
                markets = {m for comp, m in matches if comp == company and m}
                market = next(iter(markets)) if len(markets) == 1 else None
                ticker, evidence, method = original_ticker, f"ticker {original_ticker}", "source_ticker"
        return company, evidence, ticker, market, method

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
        def proponer_item(ordinal, row_id, company, evidence, ticker, market, method,
                          original_ticker, year, source, day, reason, candidates):
            return {"ordinal": ordinal, "source_row_id": row_id, "company_id": company,
                    "ticker": ticker, "market": market, "evidence": evidence, "method": method,
                    "reference_tickers": sorted(reference_tickers.get(company, ())) if company else [],
                    "ticker_original": original_ticker, "year": year, "source": source,
                    "date": day, "reason": reason, "candidate_company_ids": sorted(candidates)}

        def consultar(tarea):
            check_cancelled(ctx)
            try:
                return infer_company_llama(runtime, tarea[2], tarea[7]), False
            except (OSError, ValueError):
                return (None, None), True

        # Cada lote conserva el orden de la auditoría y acota las consultas en memoria.
        with closing(db.execute("""
                SELECT w.ordinal, r.source_row_id, json_extract(w.payload,'$.values.title'), d.day,
                       r.ticker, r.year, r.source
                FROM clean_work w JOIN audit_rows r USING(ordinal)
                LEFT JOIN observed_dates d USING(ordinal)
                WHERE w.duplicate=0 AND json_array_length(json_extract(w.payload,'$.exclusion_reasons'))=0
                ORDER BY w.ordinal
            """)) as rows, NamedTemporaryFile(dir=output.parent, delete=False) as stream, \
                ThreadPoolExecutor(max_workers=QWEN_PARALLEL) as pool:
            temporary = Path(stream.name)
            batch, tasks = [], []
            server_started = False

            def write_batch():
                nonlocal server_started
                if tasks and not server_started:
                    runtime.start(ctx)
                    ctx.emit(f"Etapa 3/5 · Consultando Qwen con {QWEN_PARALLEL} hilos por lotes")
                    server_started = True
                results = list(pool.map(consultar, tasks))
                check_cancelled(ctx)
                if any(failed for _, failed in results):
                    ctx.emit("Reintentando consultas fallidas del lote en serie…")
                    runtime.close()
                    runtime.start(ctx)
                resolved = {}
                for task, (response, failed) in zip(tasks, results, strict=True):
                    ordinal, row_id, title, day, original_ticker, year, source, candidates = task
                    check_cancelled(ctx)
                    if failed:
                        try:
                            response = _inferir_con_recuperacion(runtime, title, candidates, ctx)
                        except ValueError:
                            response = None, None
                    company, evidence, ticker, market, method = resolver_respuesta(
                        response, title, candidates, original_ticker, day)
                    reason = None if ticker else ("role_unresolved" if not company else
                                                  "date_unresolved" if not day else None)
                    resolved[ordinal] = proponer_item(
                        ordinal, row_id, company, evidence, ticker, market, method,
                        original_ticker, year, source, day, reason, candidates)
                for ordinal, item in batch:
                    if item is None:
                        item = resolved[ordinal]
                    counts["examined"] += 1
                    counts["proposed" if item["ticker"] else "pending"] += 1
                    counts["proposed_by_model"] += bool(item["ticker"] and item["method"] == "llama_cpp")
                    if item["company_id"] and len(samples[item["method"]]) < 10:
                        samples[item["method"]].append(item)
                    data = json_bytes(item) + b"\n"
                    stream.write(data)
                    digest.update(data)
                batch.clear()
                tasks.clear()
                done = counts["examined"]
                _informar(ctx, done, total_rows, f"Vínculo empresarial · {done:,}/{total_rows:,}")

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
                candidate_counts["none" if not candidates else "one" if len(candidates) == 1 else "multiple"] += 1
                if len(candidates) == 1:
                    company, evidence, method = next(iter(candidates)), title, "catalog_rule"
                elif not candidates and source_company is not None:
                    company, evidence, method = source_company, f"ticker {original_ticker}", "source_ticker"
                elif 2 <= len(candidates) <= 16 and len(title) <= 2000:
                    counts["queried"] += 1
                    if source_company is not None and source_company not in candidates:
                        market_ticker = next((m for comp, s, e, m in por_ticker.get(original_ticker, ())
                                              if comp == source_company), None)
                        candidates[source_company] = {"aliases": {(original_ticker.lower(),)},
                                                      "listings": {(original_ticker, market_ticker)}}
                    tasks.append((ordinal, row_id, title, day, original_ticker, year, source, candidates))
                    batch.append((ordinal, None))
                    if len(tasks) >= 256 or len(batch) >= 2000:
                        write_batch()
                    continue
                if company:
                    if company.startswith("orig:"):
                        ticker, market = original_ticker, None
                    elif company in candidates:
                        ticker, market = historical_company_listing(title, candidates[company]["listings"])
                    else:
                        ticker, market = original_ticker, next(
                            (m for comp, s, e, m in por_ticker.get(original_ticker, ()) if comp == company), None)
                if not ticker and original_ticker:
                    # T119 también ampara la anotación si hay varias clases o
                    # el titular excede los límites de consulta al modelo.
                    fallback = resolver_respuesta((None, None), title, candidates, original_ticker, day)
                    if fallback[2]:
                        company, evidence, ticker, market, method = fallback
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
                    reason = "role_unresolved" if candidates else "no_candidate"
                item = proponer_item(ordinal, row_id, company, evidence, ticker, market, method,
                                     original_ticker, year, source, day, reason, candidates)
                batch.append((ordinal, item))
                if len(batch) >= 2000:
                    write_batch()
            if batch:
                write_batch()
        check_cancelled(ctx)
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


def midnight_previous_day(value, formats):
    """D 00:00 con zona se atribuye a D-1, disponible al terminar ese día."""
    days = set()
    for fmt in formats:
        try:
            directives = set(re.findall(r"%([A-Za-z%])", fmt))
            stamp = parse_calendar_value(value.strip(), fmt, directives)
            if "Z" in directives and re.search(r"\b(?:UTC|GMT)\b", value):
                stamp = stamp.replace(tzinfo=timezone.utc)
            if stamp.tzinfo is not None and has_calendar_day(directives) and stamp.time().replace(tzinfo=None) == datetime.min.time():
                days.add((stamp.date() - timedelta(days=1)).isoformat())
        except (ValueError, OverflowError):
            pass
    return next(iter(days)) if len(days) == 1 else None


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
                date_causes = {c for c, field in item["issues"] if field == "date" and (c == "DATE_INVALID" or c in TIME_AMBIGUITY_CAUSES)}
                timestamp = resolved_timestamp(item["values"].get("date", ""), formats)
                previous_day = midnight_previous_day(item["values"].get("date", ""), formats) if date_causes == {"TIME_MIDNIGHT"} else None
                if previous_day and timestamp:
                    item["published_at"] = timestamp
                    item["published_date"] = previous_day
                    item["availability_rule"] = "midnight_previous_day_end"
                elif date_causes or not timestamp:
                    reasons.add("temporal_unresolved")
                else:
                    item["published_at"] = timestamp
                for code, field in item["issues"]:
                    rule = rules.get(code)
                    if not rule:
                        continue
                    action = rule["action"]
                    if code == "TITLE_REPEAT_CANDIDATE" and action == "pending_review":
                        item["flags"].append(code)
                        continue
                    if code == "TIME_MIDNIGHT" and previous_day and action != "exclude_scope":
                        continue
                    if action == "exclude_scope" and (rule["scope"] != "sentiment" or field == "title"):
                        reasons.add("decision:" + code)
                    elif action == "keep_and_flag":
                        item["flags"].append(code)
                    elif action in {"pending_review", "manual_company_assignment", "verify_publication_time"}:
                        reasons.add("unresolved_decision:" + code)
                coverage = rules.get("COVERAGE_UNKNOWN", {})
                if coverage.get("action") == "pending_review":
                    item["flags"].append("COVERAGE_UNKNOWN")
                if coverage.get("action") == "exclude_scope":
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
        db.execute("PRAGMA temp_store=FILE")
        db.set_progress_handler(lambda: int(ctx.cancel_event.is_set()), 10000)
        try:
            manifest = json.loads((report_ref.path.parent.parent / "manifest.json").read_bytes())
            config = manifest["effective_config"]
            if sha256(json_bytes(config)) != manifest["config_sha256"]:
                raise ValueError("La configuración auditada no coincide con su huella.")
            result = _clean_pipeline(db, {**report, "date_formats": config["date_formats"]}, rules, ctx, company_runtime)
            db.execute("CREATE TEMP TABLE interval_dispositions (ordinal INTEGER PRIMARY KEY,disposition TEXT NOT NULL)")
            with Path(result["evaluation_ref"]["path"]).open("rb") as stream:
                for line in stream:
                    item = json.loads(line)
                    db.execute("INSERT INTO interval_dispositions VALUES (?,?)", [item["ordinal"], item["disposition"]])
            effects_path = ctx.output_dir / "efectos_cobertura.csv"
            interval_count = 0
            with effects_path.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(["entity_type", "entity_id", "source_key", "interval_start", "interval_end", "status_before", "status_after",
                                 "observed_before", "accepted_after", "excluded_after", "duplicates_after", "unit"])
                query = """SELECT c.entity_type,c.entity_id,c.source_key,c.interval_start,c.interval_end,c.status,c.status,
                    count(d.ordinal),sum(CASE WHEN e.disposition='accepted' THEN 1 ELSE 0 END),
                    sum(CASE WHEN e.disposition='excluded' THEN 1 ELSE 0 END),sum(CASE WHEN e.disposition='duplicate' THEN 1 ELSE 0 END),c.unit
                    FROM coverage_issues c LEFT JOIN observed_dates d ON d.ticker=c.entity_id AND d.source IS json_extract(c.source_key,'$')
                    AND d.day>=c.interval_start AND d.day<c.interval_end
                    LEFT JOIN interval_dispositions e ON e.ordinal=d.ordinal
                    GROUP BY c.audit_id,c.entity_type,c.entity_id,c.source_key,c.interval_start,c.interval_end,c.code ORDER BY c.entity_id,c.interval_start"""
                with closing(db.execute(query)) as cursor:
                    for row in cursor:
                        check_cancelled(ctx)
                        writer.writerow(row)
                        interval_count += 1
            result["coverage_effects_ref"] = {"path": str(effects_path.resolve()), "sha256": _hash_archivo(effects_path), "intervals": interval_count}
        except sqlite3.OperationalError:
            check_cancelled(ctx)
            raise
        finally:
            db.set_progress_handler(None, 0)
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
        raise StageError("E_PLAN_STALE", "El impacto ya no coincide con el borrador y la auditoría. Vuelve a simular.")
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
        raise StageError("E_PLAN_STALE", "La política o el código cambió. Vuelve a ejecutar las mitigaciones.")
    for key in ("evaluation_ref", "groups_ref"):
        ref = preview[key]
        if _hash_archivo(Path(ref["path"])) != ref["sha256"]:
            raise ValueError("La evaluación de mitigaciones cambió.")
    if borrador_auditoria(report_ref, report) != rules:
        raise StageError("E_PLAN_STALE", "El borrador cambió durante la confirmación.")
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
    if preview.get("coverage_effects_ref"):
        ref = preview["coverage_effects_ref"]
        if _hash_archivo(Path(ref["path"])) != ref["sha256"]:
            raise StageError("E_PLAN_STALE", "El desglose por intervalo fue alterado.")
        plan["coverage_effects_ref"] = ref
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
    audit_manifest = json.loads(Path(manifest).read_bytes())
    source_path = Path(audit_manifest["effective_config"]["source_path"])
    if not source_path.is_file():
        alternative = DATA_DIR / source_path.name
        if alternative.is_file():
            source_path = alternative
    if not source_path.is_file() or _hash_archivo(source_path) != report["source_sha256"]:
        raise StageError("E_SOURCE_CHANGED", "El original auditado falta o cambió desde la auditoría.")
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
        raise StageError("E_PLAN_STALE", "El plan confirmado no coincide con la auditoría y su borrador.")
    impact = plan.get("impact_ref")
    if (not isinstance(impact, dict) or impact.get("sha256") != plan.get("impact_file_sha256")
            or _hash_archivo(Path(impact["path"])) != impact["sha256"]):
        raise ValueError("El impacto cambió desde la confirmación del plan.")
    if proposals := plan.get("company_proposals_ref"):
        if _hash_archivo(Path(proposals["path"])) != proposals["sha256"]:
            raise ValueError("Las propuestas empresariales cambiaron desde la confirmación.")
    if effects := plan.get("coverage_effects_ref"):
        if _hash_archivo(Path(effects["path"])) != effects["sha256"]:
            raise StageError("E_PLAN_STALE", "El efecto por intervalo cambió desde la confirmación.")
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

    # Generador propio: si el consumidor aborta (por ejemplo, un zip con números
    # de fila distintos), el finally cierra los ficheros antes de levantar el
    # error real en Windows, donde un handle abierto bloquearía la limpieza.
    fuentes = [leer(folder / "datos_normalizados.jsonl"),
               leer(folder / "exclusiones_analiticas.jsonl")]
    try:
        yield from heapq.merge(*fuentes, key=lambda item: item["ordinal"])
    finally:
        for fuente in fuentes:
            fuente.close()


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
                        item.get("published_date", day), item["published_at"], item.get("availability_rule", time_cause or "complete"), 1 if clean != title else 0))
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
        registry_conn.execute("UPDATE revisions SET status='retained' "
                              "WHERE revision_id=(SELECT revision_id FROM pointer WHERE singleton=1)")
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



def cobertura_finbert(connection) -> dict:
    total, linked, valid, eligible = connection.execute("""
        WITH linked AS (
            SELECT DISTINCT news_id FROM assignments WHERE validity_status = 'accepted'
        )
        SELECT count(*), count(linked.news_id),
               count(*) FILTER (WHERE trim(coalesce(n.title_clean, n.title_original, '')) <> ''),
               count(linked.news_id) FILTER (WHERE trim(coalesce(n.title_clean, n.title_original, '')) <> '')
        FROM news n LEFT JOIN linked USING (news_id)
    """).fetchone()
    return {"news_total": total, "news_without_accepted_link": total - linked,
            "news_without_title": total - valid, "news_eligible": valid,
            "news_eligible_with_link": eligible}


def indicio_idioma_titular(title: str) -> str:
    """Señal conservadora por escritura y palabras funcionales, sin excluir filas."""
    scripts = [unicodedata.name(c, "") for c in title if c.isalpha()]
    if scripts and sum(not name.startswith("LATIN ") for name in scripts) > len(scripts) / 2:
        return "escritura_no_latina"
    words = set(re.findall(r"[^\W\d_]+", title.casefold()))
    english = words & {"the", "and", "with", "from", "after", "their", "will", "its"}
    other = words & {"los", "las", "para", "sobre", "una", "sus", "des", "les", "avec", "dans",
                     "pour", "eine", "und", "nach", "com", "uma", "dos"}
    if len(english) >= 2 and len(other) < 2:
        return "indicios_ingles"
    if len(other) >= 2 and len(english) < 2:
        return "indicios_otro_idioma"
    return "indeterminado"


def _hay_no_puntuables(connection) -> bool:
    return bool(connection.execute("SELECT 1 FROM information_schema.tables WHERE table_catalog=current_database() AND table_schema='main' AND table_name='sentiment_unscored_titles'").fetchone())


def _no_puntuables(connection, measurement_id: str) -> int:
    return (connection.execute("SELECT count(*) FROM sentiment_unscored_titles WHERE measurement_id=?", [measurement_id]).fetchone()[0]
            if _hay_no_puntuables(connection) else 0)


def _errores_no_puntuables(connection, measurement_id: str) -> int:
    if not _hay_no_puntuables(connection):
        return 0
    invalid = connection.execute("""SELECT count(*) FROM sentiment_unscored_titles u
        LEFT JOIN news n USING(news_id) LEFT JOIN measurements m USING(measurement_id)
        WHERE u.measurement_id=? AND (n.news_id IS NULL OR m.system IS DISTINCT FROM 'finbert'
        OR (m.rules_json->>'unscored_title_policy') IS DISTINCT FROM 'zero_content_tokens_v1'
        OR u.reason IS DISTINCT FROM 'title_zero_content_tokens' OR u.token_count IS DISTINCT FROM 0
        OR u.input_sha256 IS DISTINCT FROM sha256(coalesce(n.title_clean,n.title_original))
        OR EXISTS (SELECT 1 FROM sentiment_titles t WHERE t.news_id=u.news_id AND t.measurement_id=u.measurement_id))""", [measurement_id]).fetchone()[0]
    invalid += connection.execute("""SELECT count(*) FROM sentiment_unscored_titles u
        JOIN assignments a USING(news_id) LEFT JOIN sentiment s ON s.news_id=a.news_id
        AND s.company_id=a.company_id AND s.measurement_id=u.measurement_id
        WHERE u.measurement_id=? AND a.validity_status='accepted' AND
        (s.status IS DISTINCT FROM 'not_scored' OR s.reason IS DISTINCT FROM u.reason
         OR s.token_count IS DISTINCT FROM 0 OR s.label IS NOT NULL OR s.p_positive IS NOT NULL
         OR s.p_negative IS NOT NULL OR s.p_neutral IS NOT NULL)""", [measurement_id]).fetchone()[0]
    return invalid


def calidad_medicion_finbert(connection, measurement_id: str, coverage: dict) -> dict:
    rows = connection.execute(
        "SELECT language_signal, count(*), count(*) FILTER (WHERE truncated) "
        "FROM sentiment_titles WHERE measurement_id=? GROUP BY 1 ORDER BY 1",
        [measurement_id]).fetchall()
    unscored = _no_puntuables(connection, measurement_id)
    if sum(row[1] for row in rows) + unscored != coverage["news_eligible"] or _errores_no_puntuables(connection, measurement_id):
        raise ValueError("Los titulares puntuados y no puntuables no explican los titulares aptos.")
    links = connection.execute("""
        SELECT a.assignment_source, count(*),
               count(*) FILTER (WHERE a.ticker_observed IS NOT NULL AND a.ticker_inferred IS NOT NULL
                                  AND a.ticker_observed <> a.ticker_inferred)
        FROM assignments a JOIN sentiment_titles t USING (news_id)
        WHERE t.measurement_id=? AND a.validity_status='accepted' GROUP BY 1 ORDER BY 1
    """, [measurement_id]).fetchall()
    return {"language_signals": {signal: count for signal, count, _ in rows}, "unscored_titles": unscored,
            "truncated_titles": sum(row[2] for row in rows),
            "links_by_method": {method: {"links": count, "ticker_disagreements": disagreements}
                                for method, count, disagreements in links}}


def preparar_datos(index: ArtifactRef, report_ref: ArtifactRef, report: dict,
                   rules: dict, ctx: ExecutionContext, *,
                   company_runtime: CompanyModelRuntime | None = None,
                   work_root: Path | None = None) -> StageResult:
    """Evalúa el borrador guardado y publica los datos admitidos."""
    if not report["audit_complete"]:
        raise ValueError("Completa la auditoría antes de preparar los datos.")
    manifest = report_ref.path.parent.parent / "manifest.json"
    preview = simular_impacto(index, report_ref, report, ctx, expected_rules=rules,
                             company_runtime=company_runtime)
    if preview["quality_gate"]["blocked"]:
        return StageResult(ctx.run_id, Status.BLOCKED, blockers=(
            f"La revisión supera el límite de exclusiones o no tiene noticias admitidas. "
            f"Consulta {ctx.output_dir / 'impacto_tratamientos.json'}.",))
    summary = normalizar_auditoria(manifest, ctx.output_dir / "impacto_tratamientos.json", ctx)
    load_ctx = replace(ctx, run_id=uuid4().hex, output_dir=ctx.output_dir / "carga")
    return cargar_datos_validados(manifest, summary.parent, load_ctx, work_root)


def base_duckdb_activa(work_root: Path | None = None, *,
                       ctx: ExecutionContext | None = None) -> Path:
    root = (work_root or DEFAULT_WORK_ROOT).resolve()
    registry = root / "publicacion.sqlite"
    if not registry.is_file():
        raise ValueError("No hay una base DuckDB activa. Ejecuta Preparar datos.")
    with closing(sqlite3.connect(registry.as_uri() + "?mode=ro", uri=True)) as connection:
        row = connection.execute(
            "SELECT r.revision_id, r.path, r.manifest_sha256 FROM pointer p "
            "JOIN revisions r ON r.revision_id = p.revision_id WHERE p.singleton = 1"
        ).fetchone()
    if row is None:
        raise ValueError("No hay una base DuckDB activa. Ejecuta Preparar datos.")
    revision_id, stored_path, digest = row
    folder = Path(stored_path).resolve()
    if folder != (root / "bases" / revision_id).resolve():
        raise ValueError("La ruta registrada de la revisión activa no es válida.")
    manifest_bytes = (folder / "revision_manifest.json").read_bytes()
    if sha256(manifest_bytes) != digest:
        raise ValueError("El manifiesto de la revisión activa no coincide con su huella.")
    manifest = json.loads(manifest_bytes)
    if manifest["revision_id"] != revision_id or manifest["status"] != "complete":
        raise ValueError("La revisión activa no está completa.")
    db_path = folder / "datos.duckdb"
    expected = next(item["sha256"] for item in manifest["outputs"] if item["name"] == db_path.name)
    if ctx:
        ctx.emit(f"Verificando revisión DuckDB {revision_id[:12]}…")
    if (hash_file(db_path, ctx) if ctx else _hash_archivo(db_path)) != expected:
        raise ValueError("La base DuckDB activa no coincide con su huella.")
    return db_path


def aplicar_sentimiento_finbert(db_path: Path, *, model_name: str = "ProsusAI/finbert",
                                scope: str = "title", batch_size: int = 32,
                                forzar: bool = False, ctx: ExecutionContext | None = None,
                                model_revision: str | None = None) -> dict:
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
    staged = ctx.output_dir / "sentimiento_parcial.duckdb"
    resume_path = ctx.output_dir / "sentimiento_parcial.json"
    stamp = fingerprint(db_path)
    identity = {"source_path": str(db_path), "source_fingerprint": list(stamp),
                "code_sha256": _hash_archivo(Path(__file__)), "model_name": model_name,
                "model_revision": model_revision, "scope": scope, "batch_size": batch_size}
    if staged.exists():
        if forzar:
            raise ValueError("No se puede forzar una copia parcial; utiliza otra carpeta de salida.")
        if not resume_path.is_file():
            raise ValueError("La copia parcial carece de identidad; se conserva para revisión.")
        saved = json.loads(resume_path.read_bytes())
        if any(saved.get(key) != value for key, value in identity.items()):
            raise ValueError("La copia parcial no corresponde a la fuente, código y modelo actuales.")
        source_hash = saved["source_sha256"]
    else:
        if resume_path.exists():
            resume_path.unlink()
        copying = ctx.output_dir / "sentimiento_copiando.duckdb"
        if copying.exists():
            copying.unlink()
        _copiar_duckdb_estable(db_path, copying)
        source_hash = hash_file(copying, ctx)
        check_unchanged(db_path, stamp)
        write_json(resume_path, {**identity, "source_sha256": source_hash})
        copying.rename(staged)
    result = _puntuar_copia_finbert(staged, model_name=model_name, scope=scope,
                                      batch_size=batch_size, forzar=forzar, ctx=ctx,
                                      model_revision=model_revision, source_hash=source_hash)
    check_cancelled(ctx)
    check_unchanged(db_path, stamp)
    import duckdb
    with closing(duckdb.connect(str(staged), read_only=True)) as connection:
            coverage = cobertura_finbert(connection)
            invalid = connection.execute(
                "SELECT count(*) FROM sentiment_titles WHERE measurement_id=? AND "
                "(label NOT IN ('positive','negative','neutral') OR "
                "p_positive IS NULL OR p_negative IS NULL OR p_neutral IS NULL OR "
                "NOT isfinite(p_positive) OR NOT isfinite(p_negative) OR NOT isfinite(p_neutral) OR "
                "p_positive NOT BETWEEN 0 AND 1 OR p_negative NOT BETWEEN 0 AND 1 OR "
                "p_neutral NOT BETWEEN 0 AND 1 OR abs(p_positive+p_negative+p_neutral-1)>0.00001)",
                [result["measurement_id"]]).fetchone()[0]
            if invalid:
                raise ValueError("La medición contiene probabilidades o etiquetas inválidas.")
            quality = calidad_medicion_finbert(connection, result["measurement_id"], coverage)
    staged.rename(output)
    resume_path.unlink()
    write_json(ctx.output_dir / "sentimiento_manifest.json", {
        "run_id": ctx.run_id, "status": "complete", "measurement_id": result["measurement_id"],
        "source": {"path": str(db_path), "sha256": source_hash},
        "output": {"path": str(output), "sha256": hash_file(output, ctx)},
        "code_sha256": _hash_archivo(Path(__file__)), "model": model_name,
        "scope": scope, "device": result.get("device"), "result": result, "coverage": coverage,
        "probability_sum_tolerance": 0.00001, "quality": quality,
    })
    consulta = consultar_sentimiento(output, result["measurement_id"])
    return {**result, **consulta, "device": result.get("device") or consulta.get("device"),
            "coverage": coverage, "quality": quality}


def asignar_sesiones(db_path: Path, ctx: ExecutionContext) -> dict:
    """Exporta asignaciones D05 para noticias con disponibilidad conocida."""
    import duckdb

    db_path = db_path.resolve(strict=True)
    ctx.output_dir.mkdir(parents=True, exist_ok=True)
    output = ctx.output_dir / "sesiones_noticias.csv"
    if output.exists():
        raise FileExistsError(output)
    stamp = fingerprint(db_path)
    source_hash = hash_file(db_path, ctx)
    with closing(duckdb.connect(str(db_path), read_only=True)) as connection:
        first, last, total, known = connection.execute(
            "SELECT min(published_at),max(published_at),count(*),count(published_at) FROM news"
        ).fetchone()
        if not known:
            raise ValueError("La base requiere fechas de disponibilidad.")
        calendar, version = _calendario_disponibilidad(first, last)
        openings = [opening for _, opening, _ in calendar]
        cursor = connection.execute(
            "SELECT news_id,published_at FROM news WHERE published_at IS NOT NULL ORDER BY news_id"
        )
        count = 0
        with TemporaryDirectory(dir=ctx.output_dir) as temporary:
            staged = Path(temporary) / output.name
            with staged.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(["news_id", "availability_utc", "entry_session", "open_utc", "rule"])
                while rows := cursor.fetchmany(1000):
                    for news_id, available in rows:
                        check_cancelled(ctx)
                        index = bisect_right(openings, available)
                        if index == len(openings):
                            raise ValueError("Calendario insuficiente para la disponibilidad.")
                        session, opening, _ = calendar[index]
                        writer.writerow([news_id, available.astimezone(timezone.utc).isoformat(), session,
                                         opening.isoformat(),
                                         "first_open_strictly_after"])
                        count += 1
                    _informar(ctx, count, known, f"Calendario NYSE · {count:,}/{known:,}")
            check_unchanged(db_path, stamp)
            check_cancelled(ctx)
            staged.rename(output)
    manifest = {"calendar": "XNYS", "timezone": "America/New_York",
                "calendar_package_version": version,
                "rule": "first_open_strictly_after", "rows": count, "without_availability": total - known,
                "source": {"path": str(db_path), "sha256": source_hash},
                "output": {"path": str(output), "sha256": _hash_archivo(output)}}
    write_json(ctx.output_dir / "sesiones_manifest.json", manifest)
    return manifest


def listar_mediciones(db_path: Path) -> list[tuple[str, str]]:
    import duckdb
    with closing(duckdb.connect(str(Path(db_path).resolve(strict=True)), read_only=True)) as con:
        return con.execute("SELECT measurement_id,system FROM measurements ORDER BY measurement_id").fetchall()


def exportar_sentimiento(db_path: Path, destino: Path, *, measurement_id: str | None = None) -> dict:
    """Exporta una medición guardada con claves de noticia y empresa."""
    import duckdb
    result = consultar_sentimiento(db_path, measurement_id)
    stamp = fingerprint(db_path)
    if destino.resolve() == db_path.resolve():
        raise ValueError("El destino debe ser un CSV distinto de la base.")
    destino.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with TemporaryDirectory(dir=destino.parent) as temporary:
        staged = Path(temporary) / "resultados.csv"
        with closing(duckdb.connect(str(db_path.resolve()), read_only=True)) as connection:
            if result["by_title"]:
                source = ("FROM sentiment_titles s JOIN news n USING(news_id) "
                          "LEFT JOIN assignments a ON a.news_id=s.news_id AND a.validity_status='accepted' ")
            else:
                source = ("FROM sentiment s JOIN news n USING(news_id) "
                          "JOIN assignments a ON a.news_id=s.news_id AND a.company_id=s.company_id ")
            sql = (
                "SELECT n.news_id,a.company_id,a.ticker_observed,a.ticker_inferred,"
                "n.title_original,COALESCE(n.title_clean,n.title_original),n.published_date,"
                "s.measurement_id,s.label,s.p_positive,s.p_negative,s.p_neutral,s.token_count,s.truncated," +
                ("'scored' AS status,NULL AS reason " if result["by_title"] else "s.status,s.reason ")
                + source +
                "WHERE s.measurement_id=?")
            params = [result["measurement_id"]]
            if result["by_title"]:
                sql += (" UNION ALL SELECT n.news_id,a.company_id,a.ticker_observed,a.ticker_inferred,"
                        "n.title_original,coalesce(n.title_clean,n.title_original),n.published_date,"
                        "s.measurement_id,s.label,s.p_positive,s.p_negative,s.p_neutral,s.token_count,s.truncated,s.status,s.reason "
                        "FROM sentiment s JOIN news n USING(news_id) JOIN assignments a ON a.news_id=s.news_id AND a.company_id=s.company_id "
                        "WHERE s.measurement_id=? AND NOT EXISTS (SELECT 1 FROM sentiment_titles t WHERE t.news_id=s.news_id AND t.measurement_id=s.measurement_id)")
                params.append(result["measurement_id"])
                if _hay_no_puntuables(connection):
                    sql += (" UNION ALL SELECT n.news_id,NULL,NULL,NULL,n.title_original,coalesce(n.title_clean,n.title_original),n.published_date,"
                            "u.measurement_id,NULL,NULL,NULL,NULL,u.token_count,false,'not_scored',u.reason "
                            "FROM sentiment_unscored_titles u JOIN news n USING(news_id) WHERE u.measurement_id=? "
                            "AND NOT EXISTS (SELECT 1 FROM assignments a WHERE a.news_id=u.news_id AND a.validity_status='accepted')")
                    params.append(result["measurement_id"])
            cursor = connection.execute(sql + " ORDER BY 1,2", params)
            with staged.open("w", encoding="utf-8-sig", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow([column[0] for column in cursor.description])
                while rows := cursor.fetchmany(1000):
                    writer.writerows(rows)
                    count += len(rows)
        if count != result["export_rows"]:
            raise ValueError("La exportación no coincide con la medición.")
        check_unchanged(db_path, stamp)
        staged.replace(destino)
    return {"path": str(destino), "rows": count, "sha256": _hash_archivo(destino)}


def consultar_sentimiento(db_path: Path, measurement_id: str | None = None) -> dict:
    """Lee una medición guardada y sus resultados sin ejecutar el modelo."""
    import duckdb
    db_path = db_path.resolve(strict=True)
    with closing(duckdb.connect(str(db_path), read_only=True)) as connection:
        measurements = connection.execute(
            "SELECT measurement_id,system,model_revision,rules_json FROM measurements ORDER BY measurement_id").fetchall()
        if measurement_id is None:
            if len(measurements) != 1:
                raise ValueError("Selecciona una base con una única medición o indica measurement_id.")
            measurement_id = measurements[0][0]
        selected = next((row for row in measurements if row[0] == measurement_id), None)
        if selected is None:
            raise ValueError("No se encontró la medición solicitada.")
        distribution = dict(connection.execute(
            "SELECT label,count(*) FROM sentiment WHERE measurement_id=? GROUP BY label ORDER BY label",
            [measurement_id]).fetchall())
        # selected = (measurement_id, system, model_revision, rules_json)
        rules = json.loads(selected[3] or "{}")
        by_title = rules.get("by_title", False)
        score_table = "sentiment_titles" if by_title else "sentiment"
        scope = rules.get("scope", "title")
        news = connection.execute(f"SELECT count(DISTINCT news_id) FROM {score_table} WHERE measurement_id=?",
                                  [measurement_id]).fetchone()[0]
        unscored = _no_puntuables(connection, measurement_id) if by_title else 0
        scored_titles = news
        news += unscored
        assignments = sum(distribution.values())
        export_rows = assignments
        if by_title:
            export_rows += connection.execute("""
                SELECT count(*) FROM sentiment_titles t WHERE measurement_id=? AND NOT EXISTS
                (SELECT 1 FROM sentiment s WHERE s.news_id=t.news_id AND s.measurement_id=t.measurement_id)
            """, [measurement_id]).fetchone()[0]
            if unscored:
                export_rows += connection.execute("""SELECT count(*) FROM sentiment_unscored_titles u
                    WHERE measurement_id=? AND NOT EXISTS (SELECT 1 FROM assignments a
                    WHERE a.news_id=u.news_id AND a.validity_status='accepted')""", [measurement_id]).fetchone()[0]
            distribution = dict(connection.execute(
                "SELECT label,count(*) FROM sentiment_titles WHERE measurement_id=? GROUP BY 1 ORDER BY 1",
                [measurement_id]).fetchall())
        examples = connection.execute(
            "SELECT n.title_original,s.label,s.p_positive,s.p_negative,s.p_neutral "
            f"FROM {score_table} s JOIN news n USING(news_id) WHERE s.measurement_id=? "
            "ORDER BY s.news_id LIMIT 12", [measurement_id]).fetchall()
    return {"measurement_id": measurement_id, "database_path": str(db_path),
            "scored_titles": scored_titles, "unscored_titles": unscored,
            "system": selected[1], "model": rules.get("model_name", selected[2]), "scope": scope, "by_title": by_title,
            "news": news, "assignments": assignments, "export_rows": export_rows,
            "device": "ejecución guardada", "distribution": distribution, "examples": examples}


def _puntuar_copia_finbert(db_path: Path, *, model_name: str = "ProsusAI/finbert",  # domain-complex
                                scope: str = "title", batch_size: int = 32,
                                forzar: bool = False, ctx: ExecutionContext | None = None,
                                model_revision: str | None = None, source_hash: str) -> dict:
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
                         "Faltan las dependencias de FinBERT. Reinicia con uv run software/frontend.py.",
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
    model = AutoModelForSequenceClassification.from_pretrained(model_name, revision=model_revision)
    if Path(model_name).is_dir():
        resolved_revision = sha256(json_bytes([
            [p.name, hash_file(p, ctx)] for p in sorted(Path(model_name).iterdir()) if p.is_file()]))
        tokenizer = AutoTokenizer.from_pretrained(model_name)
    else:
        resolved_revision = getattr(model.config, "_commit_hash", None)
        if not resolved_revision:
            raise ValueError("El modelo no proporciona una revisión inmutable verificable.")
        tokenizer = AutoTokenizer.from_pretrained(model_name, revision=resolved_revision)
    model.eval()
    if device >= 0:
        try:
            model.to(f"cuda:{device}")
        except torch.OutOfMemoryError:
            model.to("cpu")
            torch.cuda.empty_cache()
            device = -1
            ctx.emit("Memoria GPU insuficiente al cargar: alternativa CPU.")

    import hashlib as _hl
    code_sha = _hl.sha256(Path(__file__).read_bytes()).hexdigest()
    measurement_id = sha256(json_bytes([model_name, resolved_revision, scope, code_sha, "finbert_v3"]))
    ctx.emit(f"measurement_id = {measurement_id[:12]}…")

    checkpoint = None
    con = duckdb.connect(str(db_path))
    try:
        con.execute("""CREATE TABLE IF NOT EXISTS sentiment_titles (
            news_id VARCHAR NOT NULL, measurement_id VARCHAR NOT NULL,
            label VARCHAR NOT NULL, p_positive DOUBLE NOT NULL, p_negative DOUBLE NOT NULL,
            p_neutral DOUBLE NOT NULL, token_count BIGINT NOT NULL, truncated BOOLEAN NOT NULL,
            language_signal VARCHAR NOT NULL, PRIMARY KEY (news_id, measurement_id))""")
        con.execute("""CREATE TABLE IF NOT EXISTS sentiment_unscored_titles (
            news_id VARCHAR NOT NULL, measurement_id VARCHAR NOT NULL, reason VARCHAR NOT NULL,
            token_count BIGINT NOT NULL, input_sha256 VARCHAR NOT NULL,
            PRIMARY KEY (news_id,measurement_id))""")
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
            con.execute("DELETE FROM sentiment_titles WHERE measurement_id = ?", [measurement_id])
            con.execute("DELETE FROM sentiment_unscored_titles WHERE measurement_id = ?", [measurement_id])
            con.execute("DELETE FROM measurements WHERE measurement_id = ?", [measurement_id])

        total = con.execute("SELECT count(*) FROM news WHERE trim(coalesce(title_clean,title_original,'')) <> ''").fetchone()[0]
        if not total:
            raise ValueError("No hay titulares válidos en la base.")
        # FinBERT (ProsusAI) usa id2label con NEGATIVE/NEUTRAL/POSITIVE.
        id2label = getattr(model.config, "id2label", None) or {}
        # Normalizar a minúsculas.
        id2label = {int(k): str(v).lower() for k, v in id2label.items()}

        # Durable cache outside the disposable DuckDB copy. Each model batch is atomic.
        import sqlite3
        checkpoint = sqlite3.connect(str(ctx.output_dir / ("finbert-" + measurement_id + ".sqlite")))
        checkpoint.execute("PRAGMA synchronous=FULL")
        checkpoint.execute("CREATE TABLE IF NOT EXISTS scores (text TEXT PRIMARY KEY, result TEXT NOT NULL)")
        checkpoint.execute("CREATE TABLE IF NOT EXISTS seen (text TEXT PRIMARY KEY)")
        if forzar:
            checkpoint.execute("DELETE FROM scores")
            checkpoint.execute("DELETE FROM seen")
            checkpoint.commit()
        con.execute("""CREATE TABLE IF NOT EXISTS finbert_progress (
            singleton INTEGER PRIMARY KEY, measurement_id VARCHAR NOT NULL,
            source_sha256 VARCHAR NOT NULL, code_sha256 VARCHAR NOT NULL,
            last_rowid BIGINT NOT NULL, completed_news BIGINT NOT NULL,
            assignment_rows BIGINT NOT NULL, unscored_titles BIGINT NOT NULL)""")
        progress = con.execute("SELECT measurement_id,source_sha256,code_sha256,last_rowid,"
                               "completed_news,assignment_rows,unscored_titles "
                               "FROM finbert_progress WHERE singleton=1").fetchone()
        if progress:
            if progress[:3] != (measurement_id, source_hash, code_sha):
                raise ValueError("El punto de recuperación FinBERT no coincide con esta fuente o medición.")
            last_rowid, hechas, insertados, unscored_total = progress[3:]
            ctx.emit(f"Reanudando DuckDB desde {hechas:,} noticias confirmadas.")
        else:
            last_rowid, hechas, insertados, unscored_total = -1, 0, 0, 0
            con.execute("INSERT INTO finbert_progress VALUES (1,?,?,?,?,?,?,?)",
                        [measurement_id, source_hash, code_sha, -1, 0, 0, 0])
            con.commit()
        adaptations = []
        # A separate cursor preserves the bounded source stream while COPY writes on con.
        reader = con.cursor()
        reader.execute("SELECT rowid,news_id,coalesce(title_clean,title_original) FROM news "
                       "WHERE rowid > ? AND trim(coalesce(title_clean,title_original,'')) <> '' "
                       "ORDER BY rowid", [last_rowid])
        while block := reader.fetchmany(10000):
            check_cancelled(ctx)
            por_noticia = {nid: {"texto": text, "companies": []} for _, nid, text in block}
            # Resolve assignments in SQL against this bounded block, without a corpus-wide join in Python.
            ids = list(por_noticia)
            for nid, company in con.execute("SELECT news_id,company_id FROM assignments WHERE validity_status='accepted' AND news_id IN (SELECT unnest(?))", [ids]).fetchall():
                por_noticia[nid]["companies"].append(company)
            resultados = {}
            no_puntuables = {}
            # Cache por texto realmente puntuado dentro de la revisión del modelo.
            text_news = {}
            for nid, info in por_noticia.items():
                text_news.setdefault(info["texto"].strip(), []).append(nid)
            items = []
            for text, news_ids in text_news.items():
                saved = checkpoint.execute("SELECT result FROM scores WHERE text=?", [text]).fetchone()
                if saved is None:
                    items.append(text)
                    continue
                value = json.loads(saved[0])
                for nid in news_ids:
                    if value is None:
                        no_puntuables[nid] = sha256(por_noticia[nid]["texto"].encode("utf-8"))
                    else:
                        resultados[nid] = tuple(value)
                hechas += len(news_ids)
            ctx.emit(f"Recuperación/inferencia · {hechas:,}/{total:,} noticias")
            i, effective_batch, maximum_batch = 0, min(4, batch_size), batch_size
            while i < len(items):
                check_cancelled(ctx)
                batch_texts = items[i:i + effective_batch]
                enc_full = tokenizer(batch_texts, truncation=False, padding=False)
                all_lens = [len(ids) for ids in enc_full["input_ids"]]
                special_count = tokenizer.num_special_tokens_to_add()
                invalid_texts = [text for text, length in zip(batch_texts, all_lens, strict=True) if length <= special_count]
                textos = [text for text, length in zip(batch_texts, all_lens, strict=True) if length > special_count]
                full_lens = [length for length in all_lens if length > special_count]
                if not textos:
                    for text in invalid_texts:
                        for news_id in text_news[text]:
                            no_puntuables[news_id] = sha256(por_noticia[news_id]["texto"].encode("utf-8"))
                        hechas += len(text_news[text])
                    checkpoint.executemany("INSERT OR REPLACE INTO scores VALUES (?,?)",
                                           [(text, "null") for text in invalid_texts])
                    checkpoint.commit()
                    i += len(batch_texts)
                    _informar(ctx, hechas, total, f"Sentimiento · {hechas:,}/{total:,} noticias")
                    continue
                # Tokenizar para contar y detectar truncamiento.
                enc = tokenizer(textos, truncation=True, max_length=512, padding=True,
                                return_tensors="pt", return_length=True)
                # Detectar truncamiento: si algún texto tiene más de 512 tokens.
                truncated_flags = [fl > 512 for fl in full_lens]

                try:
                    with torch.no_grad():
                        outputs = model(**{key: value.to(model.device) for key, value in enc.items()
                                           if key in tokenizer.model_input_names})
                        probs = torch.softmax(outputs.logits, dim=-1).cpu()
                        del outputs
                except torch.OutOfMemoryError:
                    if device < 0:
                        raise
                    torch.cuda.empty_cache()
                    if effective_batch > 1:
                        effective_batch = max(1, effective_batch // 2)
                        maximum_batch = effective_batch
                        adaptations.append({"action": "reduce_batch", "batch_size": effective_batch})
                    else:
                        model.to("cpu")
                        device = -1
                        adaptations.append({"action": "cpu_fallback", "batch_size": 1})
                    ctx.emit("Memoria insuficiente: " + str(adaptations[-1]))
                    continue

                for j, text in enumerate(textos):
                    p = probs[j]
                    # Mapear índices a labels según id2label.
                    scores = _probabilidades_finbert(p, id2label)
                    p_pos = scores.get("positive", 0.0)
                    p_neg = scores.get("negative", 0.0)
                    p_neu = scores.get("neutral", 0.0)
                    label = max(scores, key=scores.get)
                    tc = min(full_lens[j], 512)
                    for news_id in text_news[text]:
                        resultados[news_id] = (label, p_pos, p_neg, p_neu, tc, truncated_flags[j])
                    hechas += len(text_news[text])
                for text in invalid_texts:
                    for news_id in text_news[text]:
                        no_puntuables[news_id] = sha256(por_noticia[news_id]["texto"].encode("utf-8"))
                    hechas += len(text_news[text])
                checkpoint.executemany("INSERT OR REPLACE INTO scores VALUES (?,?)",
                    [(text, json.dumps(resultados[text_news[text][0]])) for text in textos]
                    + [(text, "null") for text in invalid_texts])
                checkpoint.commit()
                i += len(batch_texts)
                effective_batch = min(maximum_batch, effective_batch * 2)
                _informar(ctx, hechas, total, f"Sentimiento · {hechas:,}/{total:,} noticias")

            checkpoint.executemany("INSERT OR IGNORE INTO seen VALUES (?)", [(text,) for text in text_news])
            checkpoint.commit()
            unscored_total += len(no_puntuables)
            # Bulk CSV import in bounded transactions; temporary scores survive a failed copy.
            title_rows, unscored_rows, assignment_rows = [], [], []
            def flush_scores():
                nonlocal insertados
                transfers = []
                try:
                    for table, values in (("sentiment_titles", title_rows),
                                          ("sentiment_unscored_titles", unscored_rows),
                                          ("sentiment", assignment_rows)):
                        if not values:
                            continue
                        transfer = db_path.parent / (table + ".csv")
                        with transfer.open("w", encoding="utf-8", newline="") as stream:
                            csv.writer(stream).writerows(values)
                        transfers.append((table, transfer))
                    con.execute("BEGIN TRANSACTION")
                    for table, transfer in transfers:
                        escaped = str(transfer).replace("'", "''")
                        con.execute(f"COPY {table} FROM '{escaped}' (FORMAT CSV, HEADER FALSE, NULL '')")
                    con.execute("UPDATE finbert_progress SET last_rowid=?,completed_news=?,"
                                "assignment_rows=?,unscored_titles=? WHERE singleton=1",
                                [block[-1][0], hechas, insertados + len(assignment_rows), unscored_total])
                    con.execute("COMMIT")
                except BaseException:
                    con.execute("ROLLBACK")
                    raise
                finally:
                    for _, transfer in transfers:
                        transfer.unlink(missing_ok=True)
                insertados += len(assignment_rows)
                title_rows.clear()
                unscored_rows.clear()
                assignment_rows.clear()
            for number, (news_id, info) in enumerate(por_noticia.items(), 1):
                check_cancelled(ctx)
                if news_id in no_puntuables:
                    unscored_rows.append([news_id, measurement_id, "title_zero_content_tokens", 0,
                                          no_puntuables[news_id]])
                    for company_id in info["companies"]:
                        assignment_rows.append([news_id, company_id, measurement_id, None, None, None,
                            None, None, None, 0, "not_scored", False, "title_zero_content_tokens"])
                else:
                    label, p_pos, p_neg, p_neu, tc, trunc = resultados[news_id]
                    title_rows.append([news_id, measurement_id, label, p_pos, p_neg, p_neu, tc, trunc,
                                       indicio_idioma_titular(info["texto"])])
                    for company_id in info["companies"]:
                        assignment_rows.append([news_id, company_id, measurement_id, label, p_pos, p_neg,
                            p_neu, int(label == "positive"), int(label == "negative"), tc, "ok", trunc, None])
            flush_scores()

            _informar(ctx, hechas, total, f"Guardado FinBERT · {hechas:,}/{total:,}")
        reader.close()
        unique_texts = checkpoint.execute("SELECT count(*) FROM seen").fetchone()[0]
        # Escribir measurement.
        con.execute("INSERT INTO measurements VALUES (?, ?, ?, ?, ?, ?)",
                    [measurement_id, "finbert", resolved_revision, resolved_revision,
                     json.dumps({"scope": scope, "batch_size": batch_size, "by_title": True,
                                 "model_name": model_name, "model_revision": resolved_revision,
                                 "max_length": 512, "truncation": True, "device": "cuda" if device >= 0 else "cpu",
                                 "adaptations": adaptations, "unique_texts": unique_texts,
                                 "unscored_title_policy": "zero_content_tokens_v1",
                                 "cache_rule": "exact_stripped_scored_text_model_revision_v1"}), code_sha])

        con.commit()
        ctx.emit(f"Sentimiento aplicado: {insertados:,} filas en sentiment.")
        return {"measurement_id": measurement_id, "status": "applied", "news": total,
                "assignments": insertados, "model": model_name, "scope": scope,
                "unscored_titles": unscored_total,
                "model_revision": resolved_revision, "unique_texts": unique_texts,
                "adaptations": adaptations, "device": "cuda" if device >= 0 else "cpu"}
    finally:
        if checkpoint is not None:
            checkpoint.close()
        try:
            con.close()
        except duckdb.Error as error:
            if ctx is not None:
                ctx.emit(f"Aviso: no se pudo cerrar la conexión de medición: {error}")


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
                r"%%|%j", lambda match, w=width: ordinal.zfill(w) if match[0] == "%j" else "%%", fmt,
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
    except (ValueError, StageError):
        pass
    else:
        raise AssertionError("Se aceptó un impacto alterado")
    normalized = normalizar_auditoria(ctx.output_dir / "manifest.json", impact, conf)
    return {"files": files, "report": report, "preview": preview, "impact": impact,
            "normalizacion": normalized.parent, "manifest": ctx.output_dir / "manifest.json"}



def _copiar_duckdb_estable(source: Path, destination: Path) -> None:
    """El bloqueo compartido de DuckDB excluye escritores durante la copia física."""
    import duckdb
    wal = Path(str(source) + ".wal")
    message = "Cierra el escritor y recupera el WAL con DuckDB antes de copiar la base."
    if wal.exists():
        raise StageError("E_DATABASE_LOCKED", message, Status.BLOCKED)
    try:
        reader = duckdb.connect(str(source), read_only=True)
    except (duckdb.ConnectionException, duckdb.IOException) as error:
        if "lock" in str(error).lower() or "different configuration" in str(error).lower():
            raise StageError("E_DATABASE_LOCKED", message, Status.BLOCKED) from error
        raise
    with closing(reader):
        if wal.exists():
            raise StageError("E_DATABASE_LOCKED", message, Status.BLOCKED)
        stamp = fingerprint(source)
        shutil.copyfile(source, destination)
        check_unchanged(source, stamp)
        if wal.exists():
            raise StageError("E_DATABASE_LOCKED", message, Status.BLOCKED)


def _copiar_base_trabajo(db_path: Path, ctx: ExecutionContext, suffix: str) -> Path:
    """Copia una base publicada a un fichero de trabajo sin tocar la original."""
    db_path = Path(db_path).resolve(strict=True)
    stamp = fingerprint(db_path)
    ctx.output_dir.mkdir(parents=True, exist_ok=True)
    output = ctx.output_dir / (suffix + ".duckdb")
    if output.exists():
        raise FileExistsError(output)
    with TemporaryDirectory(dir=ctx.output_dir) as temporary:
        staged = Path(temporary) / output.name
        _copiar_duckdb_estable(db_path, staged)
        check_unchanged(db_path, stamp)
        check_cancelled(ctx)
        staged.rename(output)
    return output


def poblar_news_sessions(db_path: Path, csv_path: Path, ctx: ExecutionContext) -> dict:
    """Carga la asignación temporal (CSV de asignar_sesiones) en news_sessions.

    El CSV producido por asignar_sesiones no incluye company_id: en ese caso se
    deriva de las asignaciones aceptadas de la base. Una noticia sin vínculo
    aceptado no entra en la unidad empresa-sesión; la noticia se conserva.
    """
    import duckdb
    db_path = _exigir_copia_trabajo(db_path)
    csv_path = Path(csv_path).resolve(strict=True)
    source_hash = hash_file(db_path, ctx)
    rows = 0
    sin_vinculo = 0
    with closing(duckdb.connect(str(db_path))) as connection:
        por_noticia: dict[str, list[str]] = {}
        for news_id, company_id in connection.execute(
                "SELECT news_id, company_id FROM assignments WHERE validity_status='accepted'").fetchall():
            por_noticia.setdefault(news_id, []).append(company_id)
        availability = dict(connection.execute("SELECT news_id,published_at FROM news").fetchall())
        first, last = connection.execute("SELECT min(published_at),max(published_at) FROM news").fetchone()
        if first is None:
            raise ValueError("La base requiere fechas de disponibilidad.")
        calendar, version = _calendario_disponibilidad(first, last)
        openings = [opening for _, opening, _ in calendar]
        sessions = {}
        csv_stamp = fingerprint(csv_path)
        check_cancelled(ctx)
        with csv_path.open("r", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream, strict=True)
            required = {"news_id", "entry_session"}
            if not required.issubset(reader.fieldnames or ()) or len(set(reader.fieldnames)) != len(reader.fieldnames):
                raise ValueError("El CSV requiere cabeceras únicas news_id y entry_session.")
            first_row = next(reader, None)
            if first_row is None:
                raise ValueError("El CSV de sesiones no contiene filas de datos; se conserva la asignación previa.")
            connection.execute("BEGIN TRANSACTION")
            try:
                connection.execute("DELETE FROM news_sessions WHERE mapping_revision='mapping_v1'")
                batch = []
                for row in chain([first_row], reader):
                    check_cancelled(ctx)
                    news_id = (row.get("news_id") or "").strip()
                    entry = (row.get("entry_session") or "").strip()
                    if not news_id or not entry or None in row or any(value is None for value in row.values()):
                        raise ValueError("Fila sin news_id/entry_session o con ancho inválido.")
                    if news_id not in availability:
                        raise ValueError("La asignación temporal referencia una noticia ausente.")
                    day = date.fromisoformat(entry)
                    instant = availability[news_id]
                    if instant is None:
                        raise ValueError(f"Noticia sin disponibilidad temporal: {news_id}.")
                    index = bisect_right(openings, instant)
                    rule = (row.get("rule") or "first_open_strictly_after").strip()
                    if index == len(calendar) or day != calendar[index][0] or rule != "first_open_strictly_after":
                        raise ValueError(f"Sesión incompatible con la primera apertura estrictamente posterior: {news_id}.")
                    _, opening, close = calendar[index]
                    for field, expected in (("availability_utc", instant), ("open_utc", opening)):
                        if field in row and datetime.fromisoformat(row[field].strip()) != expected:
                            raise ValueError(f"{field} no coincide con el calendario o la noticia: {news_id}.")
                    explicit = (row.get("company_id") or "").strip()
                    accepted = por_noticia.get(news_id, [])
                    if explicit and explicit not in accepted:
                        raise ValueError("La empresa explícita no tiene una asignación aceptada para esta noticia.")
                    companies = [explicit] if explicit else accepted
                    if not companies:
                        sin_vinculo += 1
                        continue
                    sessions[day] = (day, opening, close, version)
                    for company_id in companies:
                        batch.append((news_id, company_id, "mapping_v1", day, rule, "mapped", None))
                        rows += 1
                    if len(batch) >= 1000:
                        connection.executemany("INSERT INTO news_sessions VALUES (?,?,?,?,?,?,?)", batch)
                        batch.clear()
                if not rows:
                    raise ValueError("El CSV no aporta asignaciones aceptadas; se conserva la asignación previa.")
                if batch:
                    connection.executemany("INSERT INTO news_sessions VALUES (?,?,?,?,?,?,?)", batch)
                if sessions:
                    connection.executemany("INSERT OR REPLACE INTO sessions VALUES ('XNYS',?,?,?,?)", list(sessions.values()))
                check_unchanged(csv_path, csv_stamp)
                check_cancelled(ctx)
                connection.execute("COMMIT")
            except BaseException:
                connection.execute("ROLLBACK")
                raise
    return {"rows": rows, "without_company": sin_vinculo, "source": source_hash}


def importar_precios(db_path: Path, csv_path: Path, ctx: ExecutionContext,
                     price_revision: str = "manual") -> dict:
    """Importación atómica: precios finitos y positivos, sin elegir duplicados."""
    import duckdb
    import math
    db_path = _exigir_copia_trabajo(db_path)
    csv_path = Path(csv_path).resolve(strict=True)
    if not price_revision.strip():
        raise ValueError("Revisión de precios vacía.")
    stamp = fingerprint(csv_path)
    source_sha = hash_file(csv_path, ctx)
    rows = 0
    with closing(duckdb.connect(str(db_path))) as connection:
        check_cancelled(ctx)
        with csv_path.open("r", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream, strict=True)
            required = {"instrument_id", "session", "close"}
            if not required.issubset(reader.fieldnames or ()) or len(set(reader.fieldnames)) != len(reader.fieldnames):
                raise ValueError("El CSV requiere cabeceras únicas instrument_id, session y close.")
            first_row = next(reader, None)
            if first_row is None:
                raise ValueError("El CSV de precios no contiene filas de datos; se conserva la revisión previa.")
            connection.execute("BEGIN TRANSACTION")
            try:
                connection.execute("DELETE FROM prices WHERE price_revision=?", [price_revision])
                batch = []
                for row in chain([first_row], reader):
                    check_cancelled(ctx)
                    instrument = (row.get("instrument_id") or "").strip()
                    session = (row.get("session") or "").strip()
                    if not instrument or not session or None in row or any(value is None for value in row.values()):
                        raise ValueError("Fila sin instrumento/sesión o con ancho inválido.")
                    def number(key, current=row):
                        value = (current.get(key) or "").strip()
                        if not value:
                            return None
                        value = float(value)
                        if not math.isfinite(value) or value <= 0:
                            raise ValueError("Los precios deben ser positivos y finitos.")
                        return value
                    volume_raw = (row.get("volume") or "").strip()
                    volume = float(volume_raw) if volume_raw else None
                    if volume is not None and (not math.isfinite(volume) or volume < 0 or not volume.is_integer()):
                        raise ValueError("Volumen inválido.")
                    batch.append((price_revision, instrument, date.fromisoformat(session),
                                  (row.get("instrument_kind") or "equity").strip(), number("open"), number("close"),
                                  int(volume) if volume is not None else None,
                                  (row.get("adjustment_policy") or "unadjusted").strip(),
                                  (row.get("source_ref") or str(csv_path)).strip()))
                    rows += 1
                    if len(batch) >= 1000:
                        connection.executemany("INSERT INTO prices VALUES (?,?,?,?,?,?,?,?,?)", batch)
                        batch.clear()
                if batch:
                    connection.executemany("INSERT INTO prices VALUES (?,?,?,?,?,?,?,?,?)", batch)
                check_unchanged(csv_path, stamp)
                check_cancelled(ctx)
                connection.execute("COMMIT")
            except BaseException:
                connection.execute("ROLLBACK")
                raise
    return {"rows": rows, "price_revision": price_revision, "source_sha256": source_sha}


def _huella_tabla_cientifica(con, table):
    """Contenido estable, incluida la estructura, sin cargar la tabla en memoria."""
    quoted = '"' + table.replace('"', '""') + '"'
    digest = hashlib.sha256()
    digest.update(json_bytes(con.execute(f"DESCRIBE {quoted}").fetchall()))
    cursor = con.execute(f"SELECT * FROM {quoted} ORDER BY ALL")
    while rows := cursor.fetchmany(2000):
        for row in rows:
            digest.update(json_bytes([str(v) if v is not None else None for v in row]))
            digest.update(b"\n")
    return digest.hexdigest()


_SQL_PUNTUACION_INVALIDA = """(label IN ('positive','negative','neutral')
    AND p_positive BETWEEN 0 AND 1 AND p_negative BETWEEN 0 AND 1 AND p_neutral BETWEEN 0 AND 1
    AND abs(p_positive+p_negative+p_neutral-1)<=0.00001) IS NOT TRUE"""


def _errores_proyeccion(con, mid, system):
    projection_errors = con.execute("""SELECT count(*) FROM sentiment s
        LEFT JOIN sentiment_titles t ON s.news_id=t.news_id AND s.measurement_id=t.measurement_id
        WHERE s.measurement_id=? AND s.status IN ('ok','scored') AND
        (t.news_id IS NULL OR s.label IS DISTINCT FROM t.label OR
         s.p_positive IS DISTINCT FROM t.p_positive OR s.p_negative IS DISTINCT FROM t.p_negative OR
         s.p_neutral IS DISTINCT FROM t.p_neutral OR s.token_count IS DISTINCT FROM t.token_count OR
         s.truncated IS DISTINCT FROM t.truncated OR NOT EXISTS
         (SELECT 1 FROM assignments a WHERE a.news_id=s.news_id AND a.company_id=s.company_id AND a.validity_status='accepted'))""", [mid]).fetchone()[0]
    missing_projection = con.execute("""SELECT count(*) FROM sentiment_titles t JOIN assignments a USING(news_id)
        WHERE t.measurement_id=? AND a.validity_status='accepted' AND NOT EXISTS
        (SELECT 1 FROM sentiment s WHERE s.news_id=a.news_id AND s.company_id=a.company_id AND s.measurement_id=t.measurement_id AND s.status IN ('ok','scored'))""", [mid]).fetchone()[0]
    if system == "loughran_mcdonald":
        projection_errors += con.execute("""SELECT count(*) FROM sentiment WHERE measurement_id=? AND status IN ('ok','scored') AND
            (positive_count IS NULL OR negative_count IS NULL OR token_count IS NULL OR token_count<=0 OR
             positive_count<0 OR negative_count<0 OR positive_count+negative_count>token_count OR
             abs(p_positive-positive_count::DOUBLE/token_count)>1e-12 OR
             abs(p_negative-negative_count::DOUBLE/token_count)>1e-12)""", [mid]).fetchone()[0]
    return projection_errors + missing_projection


def _validar_mediciones_publicables(con, tables):
    """Comprueba las puntuaciones y su proyección a las empresas aceptadas."""
    if "sentiment_unscored_titles" in tables and con.execute("""SELECT 1 FROM sentiment_unscored_titles u
            LEFT JOIN measurements m USING(measurement_id) WHERE m.measurement_id IS NULL LIMIT 1""").fetchone():
        raise StageError("E_INVARIANT", "Titular no puntuable sin medición.", Status.BLOCKED)
    if con.execute(f"""SELECT 1 FROM sentiment s
            LEFT JOIN measurements m USING(measurement_id)
            LEFT JOIN news n USING(news_id)
            LEFT JOIN companies c USING(company_id)
            LEFT JOIN assignments a ON s.news_id=a.news_id AND s.company_id=a.company_id
                AND a.validity_status='accepted'
            WHERE m.measurement_id IS NULL OR n.news_id IS NULL OR c.company_id IS NULL
                OR a.news_id IS NULL OR (s.status IN ('ok','scored') AND ({_SQL_PUNTUACION_INVALIDA})) LIMIT 1""").fetchone():
        raise StageError("E_INVARIANT", "Puntuación sin medición, noticia o vínculo empresarial aceptado.", Status.BLOCKED)
    if "sentiment_titles" in tables and con.execute(f"""SELECT 1 FROM sentiment_titles t
            LEFT JOIN measurements m USING(measurement_id) LEFT JOIN news n USING(news_id)
            WHERE n.news_id IS NULL OR m.measurement_id IS NULL
               OR coalesce(m.rules_json->>'by_title','false') <> 'true' OR ({_SQL_PUNTUACION_INVALIDA})
               OR (token_count > 0) IS NOT TRUE LIMIT 1""").fetchone():
        raise StageError("E_INVARIANT", "Titular puntuado sin noticia o medición por titular.", Status.BLOCKED)
    for mid, system, rules in con.execute("SELECT measurement_id,system,rules_json FROM measurements").fetchall():
        by_title = json.loads(rules or "{}").get("by_title", False)
        if by_title:
            has_scores = "sentiment_titles" in tables and con.execute(
                "SELECT 1 FROM sentiment_titles WHERE measurement_id=? LIMIT 1", [mid]).fetchone()
            has_scores = has_scores or _no_puntuables(con, mid)
        else:
            has_scores = con.execute("SELECT 1 FROM sentiment WHERE measurement_id=? AND status IN ('ok','scored') LIMIT 1",
                                     [mid]).fetchone()
        if not has_scores:
            raise StageError("E_DATA_PENDING", f"La medición {mid} carece de puntuaciones.", Status.BLOCKED)
        if not by_title:
            continue
        # FinBERT puntúa texto no vacío. El tokenizador léxico de LM requiere
        # al menos una letra [a-z] tras convertir el titular a minúsculas.
        eligible = ("regexp_matches(lower(coalesce(title_clean,title_original)), '[a-z]')"
                    if system == "loughran_mcdonald" else "trim(coalesce(title_clean,title_original,'')) <> ''")
        explained = "SELECT news_id FROM sentiment_titles WHERE measurement_id=?"
        params = [mid]
        if _hay_no_puntuables(con):
            explained += " UNION ALL SELECT news_id FROM sentiment_unscored_titles WHERE measurement_id=?"
            params.append(mid)
        if con.execute(f"""WITH eligible AS (SELECT news_id FROM news WHERE {eligible}),
                scored AS ({explained})
                SELECT 1 FROM eligible e FULL JOIN scored s USING(news_id)
                WHERE e.news_id IS NULL OR s.news_id IS NULL LIMIT 1""", params).fetchone():
            raise StageError("E_INVARIANT", f"Los titulares puntuados de {mid} difieren de los aptos.", Status.BLOCKED)
        if _errores_proyeccion(con, mid, system) or _errores_no_puntuables(con, mid):
            raise StageError("E_INVARIANT", f"La proyección empresarial de {mid} no coincide con los titulares.", Status.BLOCKED)


def _validar_paneles_publicables(con, tables):
    if "scientific_panels" not in tables:
        raise StageError("E_CONFIG_PENDING", "Falta el registro de paneles científicos.", Status.BLOCKED)
    def ids(table):
        return {row[0] for row in con.execute(f"SELECT DISTINCT measurement_id FROM {table}").fetchall()}
    mids = ids("panel")
    if (mids != ids("scientific_panels") or mids != ids("aggregates") or not mids <= ids("measurements")
            or ("aggregate_membership" in tables and not ids("aggregate_membership") <= mids)):
        raise StageError("E_INVARIANT", "Las mediciones del panel, sus agregados y su registro difieren.", Status.BLOCKED)
    for mid in mids:
        cfg = _estado_panel(con, mid)
        if cfg.get("measurement_id", mid) != mid:
            raise StageError("E_INVARIANT", "La configuración pertenece a otra medición.", Status.BLOCKED)


def publicar_revision_cientifica(db_path, parent_revision_id, stage, ctx, *, work_root=None):
    """Publica una hija física; dataset_revision conserva la identidad de origen.

    El commit SQLite es el punto de publicación. Un fallo de notificación posterior
    no revierte una revisión confirmada; base_duckdb_activa reconstruye su estado.
    """
    import duckdb
    allowed = {
        "calendar": {"sessions", "prices", "news_sessions"},
        "measurement": {"measurements", "sentiment", "sentiment_titles", "sentiment_unscored_titles", "annotations", "adjudications", "annotation_batch_items"},
        "panel": {"sessions", "aggregates", "panel", "scientific_panels", "aggregate_membership", "coverage_evidence"},
    }
    if stage not in allowed or not isinstance(parent_revision_id, str) or not parent_revision_id:
        raise ValueError("Etapa científica o padre inválidos.")
    root = Path(work_root or DEFAULT_WORK_ROOT).resolve()
    registry = root / "publicacion.sqlite"
    if not registry.is_file():
        raise StageError("E_REVISION_STALE", "No existe registro del padre.", Status.BLOCKED)
    source = _exigir_copia_trabajo(Path(db_path))
    registry_con = sqlite3.connect(registry, timeout=0, isolation_level=None)
    try:
        registry_con.execute("BEGIN IMMEDIATE")
    except sqlite3.OperationalError as error:
        registry_con.close()
        if getattr(error, "sqlite_errorcode", None) in (sqlite3.SQLITE_BUSY, sqlite3.SQLITE_LOCKED):
            raise StageError("E_DATABASE_LOCKED", "Otra publicación mantiene el escritor único.") from None
        raise
    target = root / "bases" / uuid4().hex
    committed = moved = False
    try:
        pointer = registry_con.execute("SELECT revision_id FROM pointer WHERE singleton=1").fetchone()
        if pointer != (parent_revision_id,):
            raise StageError("E_REVISION_STALE", "El padre dejó de ser la revisión activa.", Status.BLOCKED)
        parent = base_duckdb_activa(root, ctx=ctx)
        # Comprueba también revisiones inactivas del registro explícito aislado.
        if any((Path(row[0]) / "datos.duckdb").resolve() == source for row in registry_con.execute("SELECT path FROM revisions")):
            raise ValueError("La fuente debe ser una copia de trabajo, no una revisión publicada.")
        parent_manifest_path = parent.parent / "revision_manifest.json"
        parent_manifest_sha = _hash_archivo(parent_manifest_path)
        parent_manifest = json.loads(parent_manifest_path.read_bytes())
        source_stamp = fingerprint(source)
        check_cancelled(ctx)
        with TemporaryDirectory(prefix="scientific-stage-", dir=root) as temporary:
            staging = Path(temporary) / "revision"
            staging.mkdir()
            staged_db = staging / "datos.duckdb"
            _copiar_duckdb_estable(source, staged_db)
            check_unchanged(source, source_stamp)
            check_cancelled(ctx)
            with closing(duckdb.connect(str(parent), read_only=True)) as old, closing(duckdb.connect(str(staged_db), read_only=True)) as new:
                population = _identidad_poblacion(old)
                if population != _identidad_poblacion(new):
                    raise StageError("E_REVISION_STALE", "La copia no preserva la población/identidad de origen del padre.", Status.BLOCKED)
                parent_tables = {r[0] for r in old.execute("SHOW TABLES").fetchall()}
                child_tables = {r[0] for r in new.execute("SHOW TABLES").fetchall()}
                for table in sorted(parent_tables - allowed[stage]):
                    check_cancelled(ctx)
                    if table not in child_tables or _huella_tabla_cientifica(old, table) != _huella_tabla_cientifica(new, table):
                        raise StageError("E_REVISION_STALE", "La copia cambió insumos fuera de su etapa: " + table, Status.BLOCKED)
                if child_tables - parent_tables - allowed[stage]:
                    raise StageError("E_INVARIANT", "La copia añade tablas fuera del alcance científico declarado.", Status.BLOCKED)
                required = {"calendar": ("sessions", "news_sessions"), "measurement": ("measurements",),
                            "panel": ("panel",)}[stage]
                for table in required:
                    if not new.execute(f"SELECT count(*) FROM {table}").fetchone()[0]:
                        raise StageError("E_DATA_PENDING",
                                         f"La etapa no contiene productos científicos ({table}).", Status.BLOCKED)
                if stage == "measurement":
                    _validar_mediciones_publicables(new, child_tables)
                if stage == "panel":
                    _validar_paneles_publicables(new, child_tables)
                counts = {table: new.execute('SELECT count(*) FROM "' + table.replace('"', '""') + '"').fetchone()[0] for table in sorted(child_tables)}
            source_sha = _hash_archivo(staged_db)
            manifest = {"schema_version": BASE_SCHEMA_VERSION, "revision_id": target.name, "status": "complete",
                "parent_revision_id": parent_revision_id, "stage": stage, "run_id": ctx.run_id,
                "audit_id": parent_manifest["audit_id"], "source_sha256": parent_manifest["source_sha256"],
                "plan_sha256": parent_manifest["plan_sha256"], "counts": counts,
                "dataset_revision_policy": "preserved_origin_identity; physical_revision_in_manifest",
                "inputs": {"working_copy_sha256": source_sha, "parent_manifest_sha256": parent_manifest_sha,
                           "parent_database_sha256": _hash_archivo(parent), "population_sha256": population},
                "outputs": [{"name": "datos.duckdb", "sha256": source_sha, "bytes": staged_db.stat().st_size}],
                "created_at": datetime.now(timezone.utc).isoformat()}
            digest = write_json(staging / "revision_manifest.json", manifest)
            check_cancelled(ctx)
            staging.rename(target)
            moved = True
        registry_con.execute("UPDATE revisions SET status='retained' WHERE revision_id=?", [parent_revision_id])
        registry_con.execute("INSERT INTO revisions VALUES (?,'active',?,?,?,?,?,?)", [target.name, str(target), digest,
            manifest["created_at"], manifest["audit_id"], manifest["source_sha256"], manifest["plan_sha256"]])
        registry_con.execute("UPDATE pointer SET revision_id=? WHERE singleton=1", [target.name])
        check_cancelled(ctx)
        registry_con.execute("COMMIT")
        committed = True
    except BaseException:
        if not committed:
            try:
                registry_con.execute("ROLLBACK")
            except sqlite3.Error:
                pass
            if moved:
                for name in ("datos.duckdb", "revision_manifest.json"):
                    (target / name).unlink(missing_ok=True)
                target.rmdir()
        raise
    finally:
        registry_con.close()
    # Otro escritor puede activar una descendiente tras liberar el registro.
    # El resultado de esta operación conserva su propia revisión inmutable.
    verified = target / "datos.duckdb"
    if (_hash_archivo(target / "revision_manifest.json") != digest or
            _hash_archivo(verified) != source_sha):
        raise ValueError("La revisión científica publicada no coincide con sus huellas.")
    ctx.emit(f"Revisión científica {target.name[:12]} activada.")
    return {"status": "complete", "revision_id": target.name, "parent_revision_id": parent_revision_id, "stage": stage,
        "database_path": str(verified), "manifest_path": str(target / "revision_manifest.json"), "manifest_sha256": digest,
        "database_sha256": source_sha, "counts": counts}


def _verificar_publicacion_cientifica():
    import duckdb
    import shutil
    import sys
    from unittest import TestCase
    from unittest.mock import patch
    with TemporaryDirectory(prefix="tfm-scientific-publication-") as temporary:
        # En macOS /var/folders es un enlace a /private/var/folders; el parche
        # de cancelación compara rutas, así que hay que resolver antes de usarlo.
        root = Path(temporary).resolve()
        context = lambda name: ExecutionContext(name, root / name, Event(), lambda _: None)
        flow = _flujo_tratamientos_sintetico(root)
        initial = cargar_datos_validados(flow["manifest"], flow["normalizacion"], context("initial"), work_root=root)
        assert initial.status == Status.SUCCEEDED, initial.blockers
        parent_db = base_duckdb_activa(root)
        parent_id = parent_db.parent.name
        source = root / "working.duckdb"
        def comprobar_bloqueo(copy, parent, stage, code):
            with TestCase().assertRaises(StageError) as rejected:
                publicar_revision_cientifica(copy, parent, stage, context("rejected"), work_root=root)
            assert rejected.exception.code == code, rejected.exception
            assert base_duckdb_activa(root).parent.name == parent

        shutil.copyfile(parent_db, source)
        with closing(duckdb.connect(str(source))) as con:
            original_population = _identidad_poblacion(con)
        exported = asignar_sesiones(source, context("calendar-export"))
        assert poblar_news_sessions(source, Path(exported["output"]["path"]), context("calendar-import"))["rows"] > 0
        # Salida abrupta después de COMMIT: la cotización solo existe en el WAL.
        crash = """import duckdb, os, sys
con = duckdb.connect(sys.argv[1])
con.execute("INSERT INTO prices VALUES ('manual','sec:1','2020-05-04','company',10,11,1,'unadjusted','fixture')")
os._exit(0)
"""
        subprocess.run([sys.executable, "-c", crash, str(source)], check=True, timeout=30)
        assert Path(str(source) + ".wal").is_file()
        comprobar_bloqueo(source, parent_id, "calendar", "E_DATABASE_LOCKED")
        lexicon = root / "lexicon.csv"
        lexicon.write_text("word,sentiment\nbeats,positive\n", encoding="utf-8")
        for copy_attempt in (
                lambda: _copiar_base_trabajo(source, context("working"), "copy"),
                lambda: aplicar_sentimiento_diccionario(source, lexicon, ctx=context("lm-wal")),
                lambda: aplicar_sentimiento_finbert(source, ctx=context("finbert-wal"))):
            with TestCase().assertRaises(StageError) as rejected:
                copy_attempt()
            assert rejected.exception.code == "E_DATABASE_LOCKED"
        with closing(duckdb.connect(str(source))) as con:
            assert con.execute("SELECT close FROM prices").fetchone() == (11.0,)
        physical_copy = shutil.copyfile
        def intentar_escribir(origen, destino):
            with TestCase().assertRaises(duckdb.ConnectionException):
                duckdb.connect(str(origen)).close()
            return physical_copy(origen, destino)
        with patch.object(shutil, "copyfile", side_effect=intentar_escribir):
            _copiar_base_trabajo(source, context("locked-snapshot"), "copy")
        first = publicar_revision_cientifica(source, parent_id, "calendar", context("calendar"), work_root=root)
        first_db = Path(first["database_path"])
        assert first_db == base_duckdb_activa(root) and first_db != parent_db
        with closing(duckdb.connect(str(first_db), read_only=True)) as con:
            assert con.execute("SELECT close FROM prices").fetchone() == (11.0,)
            assert _identidad_poblacion(con) == original_population
            assert con.execute("SELECT revision_id FROM dataset_revision").fetchone()[0] == parent_id
        wiped = root / "sin-mapeos.duckdb"
        shutil.copyfile(source, wiped)
        with closing(duckdb.connect(str(wiped))) as con:
            con.execute("DELETE FROM news_sessions")
        try:
            publicar_revision_cientifica(wiped, first["revision_id"], "calendar", context("sin-mapeos"),
                                         work_root=root)
        except StageError as error:
            assert error.code == "E_DATA_PENDING"
        else:
            raise AssertionError("Se publicó una etapa calendar sin mapeos temporales")
        assert base_duckdb_activa(root) == first_db
        shutil.copyfile(first_db, source)
        with closing(duckdb.connect(str(source))) as con:
            con.execute("INSERT INTO measurements VALUES ('m','finbert','fixture','fixture','{}','fixture')")
        try:
            publicar_revision_cientifica(source, first["revision_id"], "measurement", context("sin-puntuaciones"),
                                         work_root=root)
        except StageError as error:
            assert error.code == "E_DATA_PENDING"
        else:
            raise AssertionError("Se publicó una medición sin puntuaciones")
        assert base_duckdb_activa(root) == first_db
        with closing(duckdb.connect(str(source))) as con:
            con.execute("INSERT INTO sentiment VALUES ('n1','c1','m','positive',0.9,0.1,0.0,1,0,10,'ok',false,NULL)")
        comprobar_bloqueo(source, first["revision_id"], "measurement", "E_INVARIANT")
        with closing(duckdb.connect(str(source))) as con:
            # Medición histórica por empresa, sin tabla de puntuaciones por titular.
            con.execute("DELETE FROM sentiment")
            con.execute("""INSERT INTO sentiment SELECT news_id,company_id,'m','positive',.9,.1,0,1,0,10,'ok',false,NULL
                         FROM assignments WHERE validity_status='accepted' LIMIT 1""")
        second = publicar_revision_cientifica(source, first["revision_id"], "measurement", context("measurement"), work_root=root)
        second_db = Path(second["database_path"])
        assert base_duckdb_activa(root) == second_db
        try:
            publicar_revision_cientifica(source, first["revision_id"], "measurement", context("stale"), work_root=root)
        except StageError as error:
            assert error.code == "E_REVISION_STALE"
        else:
            raise AssertionError("Se publicó desde un padre obsoleto")
        assert base_duckdb_activa(root) == second_db
        for published in (parent_db, first_db, second_db):
            try:
                publicar_revision_cientifica(published, second["revision_id"], "measurement", context("published"), work_root=root)
            except ValueError:
                pass
            else:
                raise AssertionError("Se aceptó una revisión publicada como copia")
        shutil.copyfile(second_db, source)
        with closing(duckdb.connect(str(source))) as con:
            con.execute("UPDATE news SET title_original='Altered population'")
        try:
            publicar_revision_cientifica(source, second["revision_id"], "measurement", context("population"), work_root=root)
        except StageError as error:
            assert error.code == "E_REVISION_STALE"
        else:
            raise AssertionError("Se publicó una población ajena al padre")
        assert base_duckdb_activa(root) == second_db
        shutil.copyfile(second_db, source)
        with closing(sqlite3.connect(root / "publicacion.sqlite", timeout=0, isolation_level=None)) as blocker:
            blocker.execute("BEGIN IMMEDIATE")
            try:
                publicar_revision_cientifica(source, second["revision_id"], "measurement", context("locked"), work_root=root)
            except StageError as error:
                assert error.code == "E_DATABASE_LOCKED"
            else:
                raise AssertionError("Dos escritores publicaron simultáneamente")
            blocker.execute("ROLLBACK")
        before = sorted(p.name for p in (root / "bases").iterdir())
        cancelled = context("cancel-before")
        cancelled.cancel_event.set()
        try:
            publicar_revision_cientifica(source, second["revision_id"], "measurement", cancelled, work_root=root)
        except StageError as error:
            assert error.code == "E_CANCELLED"
        else:
            raise AssertionError("Se ignoró cancelación previa")
        original_write = write_json
        late = context("cancel-staging")
        def cancel_manifest(path, value):
            result = original_write(path, value)
            if Path(path).name == "revision_manifest.json":
                late.cancel_event.set()
            return result
        with patch(f"{__name__}.write_json", side_effect=cancel_manifest):
            try:
                publicar_revision_cientifica(source, second["revision_id"], "measurement", late, work_root=root)
            except StageError as error:
                assert error.code == "E_CANCELLED"
            else:
                raise AssertionError("Se ignoró cancelación tras staging")
        assert sorted(p.name for p in (root / "bases").iterdir()) == before
        assert base_duckdb_activa(root) == second_db
        # La carpeta ya movida tampoco sobrevive a un rollback precommit.
        moved_cancel = context("cancel-moved")
        original_rename = Path.rename
        def cancel_after_move(path, destination):
            result = original_rename(path, destination)
            if Path(destination).parent == root / "bases":
                moved_cancel.cancel_event.set()
            return result
        with patch.object(Path, "rename", cancel_after_move):
            try:
                publicar_revision_cientifica(source, second["revision_id"], "measurement", moved_cancel, work_root=root)
            except StageError as error:
                assert error.code == "E_CANCELLED"
            else:
                raise AssertionError("Se ignoró cancelación entre move y commit")
        assert sorted(p.name for p in (root / "bases").iterdir()) == before
        assert base_duckdb_activa(root) == second_db
        def fail_manifest(path, value):
            if Path(path).name == "revision_manifest.json":
                raise OSError("Fallo de manifiesto simulado")
            return original_write(path, value)
        with patch(f"{__name__}.write_json", side_effect=fail_manifest):
            try:
                publicar_revision_cientifica(source, second["revision_id"], "measurement", context("disk"), work_root=root)
            except OSError:
                pass
            else:
                raise AssertionError("Se ignoró fallo de escritura")
        assert base_duckdb_activa(root) == second_db
        # Tras commit la notificación puede fallar: el registro es la autoridad.
        postcommit = context("postcommit")
        def fail_notice(message):
            if message.startswith("Revisión científica"):
                raise OSError("Notificación interrumpida tras commit")
        postcommit = ExecutionContext("postcommit", root / "postcommit", Event(), fail_notice)
        try:
            publicar_revision_cientifica(source, second["revision_id"], "measurement", postcommit, work_root=root)
        except OSError:
            pass
        else:
            raise AssertionError("No se inyectó interrupción postcommit")
        recovered = base_duckdb_activa(root)
        assert recovered != second_db and recovered.is_file()
        with closing(sqlite3.connect(root / "publicacion.sqlite")) as registry:
            assert registry.execute("SELECT count(*) FROM revisions WHERE status='active'").fetchone()[0] == 1
            assert registry.execute("SELECT count(*) FROM revisions").fetchone()[0] == 4
        # La segunda publicación se intercala justo después de liberar el
        # escritor de la primera, antes de que esta construya su respuesta.
        shutil.copyfile(recovered, source)
        original_connect = sqlite3.connect
        interleaved = []
        class InterleavedConnection:
            def __init__(self, connection):
                self.connection = connection

            def __getattr__(self, name):
                return getattr(self.connection, name)

            def close(self):
                self.connection.close()
                if not interleaved:
                    interleaved.append(None)
                    active = base_duckdb_activa(root)
                    competing_source = root / "competing.duckdb"
                    shutil.copyfile(active, competing_source)
                    interleaved[0] = publicar_revision_cientifica(
                        competing_source, active.parent.name, "measurement",
                        context("interleaved-second"), work_root=root)

        def connect_interleaved(*args, **kwargs):
            connection = original_connect(*args, **kwargs)
            if kwargs.get("isolation_level", "") is None:
                return InterleavedConnection(connection)
            return connection

        with patch.object(sqlite3, "connect", side_effect=connect_interleaved):
            first_result = publicar_revision_cientifica(
                source, recovered.parent.name, "measurement",
                context("interleaved-first"), work_root=root)
        second_result = interleaved[0]
        assert second_result["parent_revision_id"] == first_result["revision_id"]
        assert base_duckdb_activa(root) == Path(second_result["database_path"])
        assert Path(first_result["database_path"]).parent.name == first_result["revision_id"]
        assert _hash_archivo(Path(first_result["database_path"])) == first_result["database_sha256"]
        active = base_duckdb_activa(root)
        parent = active.parent.name
        measured = aplicar_sentimiento_diccionario(active, lexicon, ctx=context("lm"))
        mid = measured["measurement_id"]
        scored_db = Path(measured["database_path"])
        shutil.copyfile(scored_db, source)
        with closing(duckdb.connect(str(source))) as con:
            con.execute("DELETE FROM sentiment WHERE measurement_id=?", [mid])
        comprobar_bloqueo(source, parent, "measurement", "E_INVARIANT")
        # El productor puede puntuar toda una población que carece de empresas.
        shutil.copyfile(parent_db, source)
        with closing(duckdb.connect(str(source))) as con:
            con.execute("DELETE FROM assignments")
        unlinked = aplicar_sentimiento_diccionario(source, lexicon, ctx=context("unlinked-lm"))
        assert unlinked["scored_titles"] > 0 and unlinked["assignments"] == 0
        with closing(duckdb.connect(unlinked["database_path"], read_only=True)) as con:
            _validar_mediciones_publicables(con, {r[0] for r in con.execute("SHOW TABLES").fetchall()})
        titles = publicar_revision_cientifica(scored_db, parent, "measurement", context("titles"), work_root=root)
        parent = titles["revision_id"]
        shutil.copyfile(scored_db, source)
        with closing(duckdb.connect(str(source))) as con:
            con.execute("UPDATE sentiment_titles SET measurement_id='orphan'")
        comprobar_bloqueo(source, parent, "measurement", "E_INVARIANT")
        shutil.copyfile(Path(titles["database_path"]), source)
        cfg = {"confirmed": True, "decision_revision": "D08-test", "purpose": "synthetic",
               "aggregation": "title_mean", "mapping_revision": "mapping_v1", "price_revision": "manual",
               "coverage_revision": None, "company_ids": ["sec:1"], "start": "2020-05-04", "end": "2020-05-04",
               "calendar_id": "XNYS", "adjustment_policy": "unadjusted", "return_kind": "simple",
               "coverage_policy": "observed_news_only"}
        construir_panel(source, mid, context("build-panel"), config=cfg)
        fresh_panel = root / "fresh-panel.duckdb"
        shutil.copyfile(source, fresh_panel)
        with closing(duckdb.connect(str(source))) as con:
            con.execute("DROP TABLE scientific_panels")
        comprobar_bloqueo(source, parent, "panel", "E_CONFIG_PENDING")
        shutil.copyfile(fresh_panel, source)
        with closing(duckdb.connect(str(source))) as con:
            con.execute("UPDATE sessions SET calendar_revision='modified' WHERE session='2020-05-04'")
        comprobar_bloqueo(source, parent, "panel", "E_REVISION_STALE")
        shutil.copyfile(fresh_panel, source)
        with closing(duckdb.connect(str(source))) as con:
            con.execute("UPDATE scientific_panels SET measurement_id='other'")
        comprobar_bloqueo(source, parent, "panel", "E_INVARIANT")
        result = publicar_revision_cientifica(fresh_panel, parent, "panel", context("fresh-panel"), work_root=root)
        assert base_duckdb_activa(root).parent.name == result["revision_id"]
    return 0


def _config_cientifica(config, decision, required):
    if (not isinstance(config, dict) or config.get("confirmed") is not True or
            not isinstance(config.get("decision_revision"), str) or not config["decision_revision"].strip() or
            config.get("purpose") not in ("synthetic", "study") or any(k not in config for k in required)):
        raise StageError("E_CONFIG_PENDING", f"{decision}: falta configuración confirmada y versionada.", Status.BLOCKED)
    return config


def leer_config_cientifica(path: Path) -> dict:
    value = json.loads(Path(path).read_bytes())
    if not isinstance(value, dict):
        raise ValueError("La configuración científica debe ser un objeto JSON.")
    return value


STUDY_PERIOD = ("2010-01-01", "2019-12-31")
RIDGE_STUDY_CUTS = ("2015-12-31", "2017-12-31")


def guardar_plantillas_cientificas(output_dir: Path) -> dict:
    output_dir = Path(output_dir)
    p10 = {"confirmed": False, "decision_revision": "PROPUESTA-T144-D10", "purpose": "study",
        "estimator": "ols", "covariance": "cluster_two_way", "covariance_adjustment": "none",
        "fixed_effects": "absorb_company", "controls": ["news_count"], "hac_lags": 5, "hac_lags_long": 20,
        "inference_rule": "Principal: efectos de empresa absorbidos y dos vías, sin recorte. Sensibilidad A: efectos dummy con recorte PSD. Sensibilidad B: cluster_firm_hac con 5 rezagos en r_1 y 20 en r_20/r_1_20. Sensibilidad C: críticos t(min(G_empresa,G_fecha)−1). Manda el contraste principal; las sensibilidades solo califican la robustez. Publicar psd_diagnostics y expected_signs en todos los ajustes.",
        "benchmark": "none", "targets": ["r_1", "r_20", "r_1_20"], "delta_positive": .01, "delta_negative": .01,
        "alternative": "two_sided", "alpha": .05, "multiplicity": "bonferroni", "reference_distribution": "normal",
        "panel_decision_revision": "PROPUESTA-T144-D04-D06-D08", "min_clusters": 30, "sample_policy": "common",
        "increment_policy": "report_extrapolation", "coverage_policy": "observed_news_only", "require_reference": False,
        "reference_evaluation_ref": None}
    drafts = {
        "p09_config.json": {"confirmed": False, "decision_revision": "PROPUESTA-T144-D04-D06-D08", "purpose": "study",
            "aggregation": "title_mean", "mapping_revision": "mapping_v1", "price_revision": "pendiente_adquisicion",
            "coverage_revision": None, "coverage_policy": "observed_news_only", "company_ids": [],
            "start": STUDY_PERIOD[0], "end": STUDY_PERIOD[1], "calendar_id": "XNYS",
            "adjustment_policy": "total_return_adjusted_same_factor_ohlc", "return_kind": "simple"},
        "p10_config.json": p10,
        "p10_t_config.json": {**p10, "reference_distribution": "t_clusters",
                              "decision_revision": "PROPUESTA-T144-D10-T165"},
        "p11_config.json": {"confirmed": False, "decision_revision": "PROPUESTA-T144-D11", "purpose": "study",
            "dictionary_measurement_id": None, "finbert_measurement_id": None, "baseline_features": ["news_count"],
            "target": "r_1", "lambda_grid": [.01, .1, 1., 10., 100.], "train_end": RIDGE_STUDY_CUTS[0],
            "validation_end": RIDGE_STUDY_CUTS[1], "panel_decision_revision": p10["panel_decision_revision"],
            "fit_intercept": True, "scale": True, "refit": True, "boundary_policy": "purge_equal"}}
    if any((output_dir / name).exists() for name in drafts):
        raise FileExistsError("Ya hay plantillas en el destino; no se sobrescriben decisiones.")
    output_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    for name, draft in drafts.items():
        path = output_dir / name
        write_json(path, draft)
        paths.append(str(path))
    return {"status": "draft_unapproved", "paths": paths,
            "pending": "Aprobación, población histórica, precios auditados e identificadores de medición reales."}


def _calendario_xnys(start, end):
    import exchange_calendars as calendars
    import pandas as pd
    calendar = calendars.get_calendar("XNYS", start=start, end=end)
    rows = []
    for session, row in calendar.schedule.iterrows():
        def instant(value):
            stamp = pd.Timestamp(value)
            return (stamp.tz_localize("UTC") if stamp.tzinfo is None else stamp.tz_convert("UTC")).to_pydatetime()
        rows.append((session.date(), instant(row["open"]), instant(row["close"])))
    return rows, calendars.__version__


POBLACION_PRECIO_FIELDS = ("instrument_id", "session", "open", "close", "instrument_kind",
                          "adjustment_policy", "source_ref")
POBLACION_PRECIO_POLICY = "total_return_adjusted_same_factor_ohlc"


def _precios_yahoo_poblacion(company: str, symbol: str, source: dict, ctx: ExecutionContext):
    """Proyecta un original Yahoo diario sin alterar su identidad ni fechas."""
    from zoneinfo import ZoneInfo

    chart = leer_config_cientifica(Path(source["path"]))["chart"]
    if chart.get("error") is not None or not isinstance(chart.get("result"), list) or len(chart["result"]) != 1:
        raise ValueError(f"{symbol}: respuesta Yahoo sin una serie utilizable.")
    series = chart["result"][0]
    meta = series["meta"]
    kind = "benchmark" if company == "SPY" else "equity"
    provider_kind = "ETF" if kind == "benchmark" else "EQUITY"
    if (meta.get("symbol"), meta.get("currency"), meta.get("instrumentType"), meta.get("dataGranularity")) != (
            symbol, "USD", provider_kind, "1d"):
        raise ValueError(f"{symbol}: símbolo, moneda, clase o frecuencia incompatibles.")
    dates = series["timestamp"]
    if not dates:
        raise ValueError(f"{symbol}: serie diaria vacía.")
    exchange_zone = ZoneInfo(meta["exchangeTimezoneName"])
    indicators = series["indicators"]
    quote = indicators["quote"][0]
    for timestamp, opening, close, adjusted in zip(
            dates, quote["open"], quote["close"], indicators["adjclose"][0]["adjclose"], strict=True):
        check_cancelled(ctx)
        day = datetime.fromtimestamp(timestamp, exchange_zone).date().isoformat()
        adjusted_open = opening * (adjusted / close) if all(
            isinstance(value, (float, int)) and not isinstance(value, bool) and value > 0
            for value in (opening, close, adjusted)) else None
        yield dict(zip(POBLACION_PRECIO_FIELDS, (
            company, day, "" if adjusted_open is None else str(adjusted_open),
            "" if adjusted_open is None else str(adjusted), kind, POBLACION_PRECIO_POLICY, source["sha256"]
        ), strict=True))


def _validar_expediente_historico(dossier, archived, *, text_cache=None):
    """Verifica originales y pasajes; no sustituye el juicio histórico del expediente.

    La evaluación explícita distingue hechos documentados e interpretación. Ni
    una ficha JSON propia ni un snapshot actual bastan para cerrar el periodo.
    """
    from html.parser import HTMLParser

    review = dossier.get("historical_review")
    pending = {"status": "pending", "policy": "archived_passages_v1", "missing": []}
    if (not isinstance(review, dict) or review.get("schema_version") != 1
            or review.get("study_period") != list(STUDY_PERIOD)
            or not all(isinstance(review.get(key), str) and review[key].strip()
                       for key in ("assessed_by", "assessed_at"))):
        return {**pending, "missing": ["historical_review_missing_or_invalid"]}
    try:
        date.fromisoformat(review["assessed_at"])
    except ValueError:
        return {**pending, "missing": ["historical_assessment_date_invalid"]}
    required = ({"identity", "exclusion"} if dossier.get("identity_status") == "rejected"
                else {"identity", "instrument", "domicile", "continuity"})
    claims = review.get("claims")
    if not isinstance(claims, list) or not claims:
        return {**pending, "missing": ["historical_claims_missing"]}
    cache = {} if text_cache is None else text_cache
    checked, problems, supported = [], [], set()
    normalize = lambda value: " ".join(unicodedata.normalize("NFKC", value).split())

    class VisibleHTML(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.parts, self.hidden = [], 0

        def handle_starttag(self, tag, attrs):
            if tag in ("script", "style"):
                self.hidden += 1

        def handle_endtag(self, tag):
            if tag in ("script", "style"):
                self.hidden = max(0, self.hidden - 1)

        def handle_data(self, data):
            if not self.hidden:
                self.parts.append(data)

    for claim in claims:
        if not isinstance(claim, dict) or claim.get("attribute") not in required:
            problems.append("historical_claim_invalid")
            continue
        attribute = claim["attribute"]
        try:
            first, last = (date.fromisoformat(value) for value in claim.get("period", ()))
            period_valid = first <= last and first <= date.fromisoformat(STUDY_PERIOD[1]) and last >= date.fromisoformat(STUDY_PERIOD[0])
            if dossier.get("identity_status") != "rejected":
                period_valid = period_valid and first <= date.fromisoformat(STUDY_PERIOD[0]) and last >= date.fromisoformat(STUDY_PERIOD[1])
        except (ValueError, TypeError):
            period_valid = False
        if not period_valid or not isinstance(claim.get("finding"), str) or len(claim["finding"].strip()) < 20:
            problems.append(attribute + ":historical_period_or_finding_incomplete")
            continue
        passages = claim.get("passages")
        if not isinstance(passages, list) or not passages:
            problems.append(attribute + ":archived_passages_missing")
            continue
        valid = True
        saved = []
        for passage in passages:
            if not isinstance(passage, dict):
                problems.append(attribute + ":passage_invalid")
                valid = False
                continue
            document, locator, quote = passage.get("document"), passage.get("locator"), passage.get("quote")
            if (not isinstance(document, dict) or document.get("format") not in ("pdf", "html")
                    or document.get("document_type") not in ("annual_report", "regulatory_filing", "issuer_release", "exchange_notice", "fund_prospectus")
                    or not isinstance(document.get("source_url"), str)
                    or not re.match(r"https?://[^/]+/", document["source_url"])
                    or not isinstance(locator, dict) or not isinstance(quote, str) or len(normalize(quote)) < 20):
                problems.append(attribute + ":primary_document_or_locator_missing")
                valid = False
                continue
            try:
                date.fromisoformat(document["document_date"])
            except (KeyError, ValueError, TypeError):
                problems.append(attribute + ":document_date_missing")
                valid = False
                continue
            try:
                ref = archived(document)
            except FileNotFoundError:
                problems.append(attribute + ":primary_document_not_archived")
                valid = False
                continue
            page = locator.get("pdf_page", locator.get("page"))
            if page is not None and type(page) is not int:
                problems.append(attribute + ":page_invalid")
                valid = False
                continue
            key = (ref["path"], ref["sha256"], document["format"], page)
            if key not in cache:
                raw = Path(ref["path"]).read_bytes()
                if document["format"] == "pdf":
                    if not raw.startswith(b"%PDF-") or type(page) is not int or page < 1:
                        text = None
                    else:
                        try:
                            from pypdf import PdfReader
                        except ImportError:
                            problems.append(attribute + ":pdf_reader_unavailable")
                            valid = False
                            continue
                        reader = PdfReader(io.BytesIO(raw))
                        text = reader.pages[page - 1].extract_text() if page <= len(reader.pages) else None
                else:
                    if not re.search(br"<(?:!doctype\s+html|html|body|div|p|head)\b", raw[:8192], re.I):
                        text = None
                    else:
                        encoding = document.get("encoding", "utf-8")
                        parser = VisibleHTML()
                        parser.feed(raw.decode(encoding))
                        text = " ".join(parser.parts)
                cache[key] = normalize(text) if text else None
            text = cache[key]
            section = locator.get("section")
            if (text is None or normalize(quote) not in text
                    or (document["format"] == "html" and (not isinstance(section, str) or not section.strip()
                                                          or normalize(section) not in text))):
                problems.append(attribute + ":passage_not_found_in_original")
                valid = False
            else:
                saved.append({**passage, "document": ref})
        if valid:
            supported.add(attribute)
            checked.append({**claim, "passages": saved})
    problems.extend(attribute + ":historical_claim_missing" for attribute in sorted(required - supported))
    return {"status": "pending" if problems else "complete", "policy": "archived_passages_v1",
            "missing": sorted(set(problems)), "claims": checked,
            "assessed_by": review["assessed_by"], "assessed_at": review["assessed_at"],
            "assessment_scope": "Documentary assessment with locally reproducible passages; not external certification."}


def leer_poblacion_definitiva(path: Path) -> dict:
    """Acepta únicamente el cierre completo generado por el selector."""
    payload = path.read_bytes()
    frozen = json.loads(payload)
    report = leer_config_cientifica(path.with_name("revision_poblacion.json"))
    if (not isinstance(frozen, dict) or report.get("status") != "complete" or report.get("blockers")
            or report.get("frozen_sha256") != sha256(payload)):
        raise ValueError("La población requiere un informe de cierre completo que coincida con su huella.")
    companies = frozen["companies"]
    eligible = [item for item in report["reviews"] if item["status"] == "eligible"]
    if companies != eligible or len(eligible) != 50:
        raise ValueError("El manifiesto no conserva las 50 empresas elegibles del informe.")
    if (report.get("historical_evidence_policy") != "archived_passages_v1"
            or any(item.get("historical_validation", {}).get("status") != "complete"
                   for item in report["reviews"])):
        raise ValueError("La población requiere reacreditar los dictámenes con originales y pasajes históricos.")
    evidence_path = Path(report["evidence"]["path"])
    if _hash_archivo(evidence_path) != report["evidence"]["sha256"]:
        raise ValueError("La huella del expediente histórico cambió desde el cierre.")
    dossiers = leer_config_cientifica(evidence_path)["companies"]
    texts = {}
    original_stamps = {}
    def historical_reference(ref):
        original = (evidence_path.parent / ref["path"]).resolve(strict=True)
        if original not in original_stamps:
            stamp = fingerprint(original)
            digest = _hash_archivo(original)
            check_unchanged(original, stamp)
            original_stamps[original] = (stamp, digest)
        if original_stamps[original][1] != str(ref["sha256"]).lower():
            raise ValueError("La huella de un original histórico cambió desde el cierre.")
        return {**ref, "path": str(original), "sha256": original_stamps[original][1]}
    for item in report["reviews"]:
        verified = _validar_expediente_historico(dossiers[item["company_id"]], historical_reference, text_cache=texts)
        if verified != item["historical_validation"] or verified["status"] != "complete":
            raise ValueError("La evidencia histórica no reproduce el dictamen archivado del cierre.")
    for original, (stamp, _) in original_stamps.items():
        check_unchanged(original, stamp)
    return frozen


def verificar_expedientes(evidence_path: Path, salida: Path, ranking: Path | None = None,
                          ctx: ExecutionContext | None = None) -> dict:
    """Precomprueba expedientes y originales sin abrir DuckDB ni consultar precios.

    No sustituye a ``cerrar_poblacion_estudio``: solo determina qué candidatas
    tienen la documentación lista, cuáles están listas para descarte y cuáles
    siguen pendientes. La cobertura XNYS y la compatibilidad de paneles se
    comprueban en el cierre definitivo.
    """
    evidence_path = evidence_path.resolve(strict=True)
    salida = salida.resolve()
    evidence = leer_config_cientifica(evidence_path).get("companies")
    if not isinstance(evidence, dict) or not evidence:
        raise ValueError("El fichero de expedientes debe contener un objeto companies no vacío.")

    ranked_ids = symbols = None
    if ranking is not None:
        ranking = ranking.resolve(strict=True)
        manifest = leer_config_cientifica(ranking)
        if (manifest.get("start"), manifest.get("end")) != STUDY_PERIOD or manifest.get("mapping_revision") != "mapping_v1":
            raise ValueError("La clasificación no corresponde al periodo y mapeo del estudio.")
        rank_csv = ranking.parent / "noticias_por_empresa.csv"
        pair_csv = ranking.parent / "noticias_por_empresa_e_instrumento.csv"
        for path in (rank_csv, pair_csv):
            if _hash_archivo(path) != manifest["rankings"][path.name]:
                raise ValueError(f"Huella incorrecta en la clasificación: {path.name}.")
        with rank_csv.open(encoding="utf-8-sig", newline="") as stream:
            ranked_ids = [row["empresa"] for row in csv.DictReader(stream, strict=True)]
        if not ranked_ids or len(set(ranked_ids)) != len(ranked_ids):
            raise ValueError("Identificadores duplicados o ausentes en la clasificación.")
        symbols = {}
        with pair_csv.open(encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream, strict=True):
                symbols.setdefault(row["empresa"], set()).add(row["ticker_historico_propuesto"])
        if set(symbols) != set(ranked_ids):
            raise ValueError("La clasificación por instrumento no concuerda con las empresas.")

    def archived(item):
        if (not isinstance(item, dict) or not isinstance(item.get("path"), str)
                or not re.fullmatch(r"[a-fA-F0-9]{64}", str(item.get("sha256", "")))):
            raise ValueError("Se requiere una ruta de evidencia y su SHA-256.")
        path = (evidence_path.parent / item["path"]).resolve(strict=True)
        digest = _hash_archivo(path)
        if digest != str(item["sha256"]).lower():
            raise ValueError(f"Huella incorrecta en el original: {path.name}.")
        return {**item, "path": str(path), "sha256": digest}

    def check_refs(key, *, required=False):
        refs = dossier.get(key)
        if refs is None:
            return not required
        if not isinstance(refs, list) or not refs:
            return False
        try:
            for ref in refs:
                archived(ref)
        except (OSError, ValueError):
            return False
        return True

    candidates, counts = {}, {"ready_to_include": 0, "ready_to_exclude": 0, "pending": 0}
    texts = {}
    for company, dossier in evidence.items():
        if ranked_ids is not None and company not in ranked_ids:
            raise ValueError(f"Identificador fuera de la clasificación: {company}.")
        missing, errors = [], []
        if not isinstance(dossier, dict):
            candidates[company] = {"status": "pending", "missing": ["dossier_invalid"],
                                   "historical_validation": None, "errors": []}
            counts["pending"] += 1
            continue
        identity = dossier.get("identity_status", "pending")
        if identity not in ("verified", "rejected", "pending"):
            missing.append("identity_status_invalid")
            identity = "pending"
        try:
            historical = _validar_expediente_historico(dossier, archived, text_cache=texts)
        except (OSError, ValueError) as error:
            historical = {"status": "pending", "policy": "archived_passages_v1",
                          "missing": ["archived_reference_invalid"]}
            errors.append(str(error))
        missing.extend(historical.get("missing", []))
        status = "pending"
        if identity == "pending":
            missing.append("identity_pending")
        elif historical["status"] != "complete":
            pass
        else:
            if not check_refs("identity_evidence", required=True):
                missing.append("identity_evidence_missing_or_invalid")
            if not check_refs("continuity_evidence"):
                missing.append("continuity_evidence_invalid")
            if not check_refs("price_evidence"):
                missing.append("price_evidence_invalid")
            if dossier.get("price_status") == "pending":
                missing.append("price_verification_pending")
            if not missing:
                if identity == "rejected":
                    reason = dossier.get("reason")
                    if not (isinstance(reason, str) and reason.strip()):
                        missing.append("reason_missing")
                    else:
                        status = "ready_to_exclude"
                elif company.startswith("orig:"):
                    missing.append("historical_identity_not_reconciled")
                elif not isinstance(dossier.get("domicile"), str) or not dossier["domicile"].strip():
                    missing.append("domicile_missing")
                elif not isinstance(dossier.get("instrument_kind"), str) or not dossier["instrument_kind"].strip():
                    missing.append("instrument_kind_missing")
                elif dossier["domicile"] != "US" or dossier["instrument_kind"] != "common_stock":
                    status = "ready_to_exclude"
                elif symbols is not None and dossier.get("ticker") not in symbols[company]:
                    missing.append("historical_ticker_not_reconciled")
                elif (symbols is not None and len(symbols[company]) > 1
                      and not dossier.get("continuity_evidence")):
                    missing.append("instrument_continuity_pending")
                else:
                    status = "ready_to_include"
        entry = {"status": status, "missing": sorted(set(missing)),
                 "historical_validation": historical, "errors": errors}
        candidates[company] = entry
        counts[status] += 1

    report = {"status": "blocked" if counts["pending"] else "complete",
              "policy": "archived_passages_v1", "code_sha256": _hash_archivo(Path(__file__)),
              "evidence": {"path": str(evidence_path), "sha256": _hash_archivo(evidence_path)},
              "ranking": {"path": str(ranking), "sha256": _hash_archivo(ranking)} if ranking else None,
              "counts": counts, "candidates": candidates,
              "note": "Estado documental únicamente: no verifica precios, cobertura XNYS, 50 empresas, SPY ni paneles; comprobar con cerrar-poblacion."}
    salida.parent.mkdir(parents=True, exist_ok=True)
    write_json(salida, report)
    if ctx is not None:
        ctx.emit(f"Verificación de expedientes: {counts}.")
    return report


def cerrar_poblacion_estudio(ranking_path: Path, evidence_path: Path, prices_path: Path,
                            inputs_path: Path, ctx: ExecutionContext) -> dict:
    """Cierra D04/D06 con un expediente por candidata y cobertura XNYS recalculada."""
    import math

    target = ctx.output_dir.resolve()
    if target.exists():
        raise FileExistsError(target)
    ranking_path, evidence_path, prices_path, inputs_path = (
        path.resolve(strict=True) for path in (ranking_path, evidence_path, prices_path, inputs_path))
    stamps = {}

    def reference(path, expected=None):
        path = path.resolve(strict=True)
        if path not in stamps:
            stamp = fingerprint(path)
            digest = hash_file(path, ctx)
            check_unchanged(path, stamp)
            stamps[path] = stamp, digest
        digest = stamps[path][1]
        if expected is not None and digest != expected:
            raise ValueError(f"Huella incorrecta: {path}.")
        return {"path": str(path), "sha256": digest}

    def archived(item, parent):
        if not isinstance(item, dict) or not isinstance(item.get("path"), str) or not re.fullmatch(
                r"[a-fA-F0-9]{64}", str(item.get("sha256", ""))):
            raise ValueError("Se requiere una ruta de evidencia y su SHA-256.")
        return {**item, **reference(parent / item["path"], item["sha256"].lower())}

    ranking_ref = reference(ranking_path)
    ranking = leer_config_cientifica(ranking_path)
    if (ranking.get("start"), ranking.get("end")) != STUDY_PERIOD or ranking.get("mapping_revision") != "mapping_v1":
        raise ValueError("La clasificación no corresponde al periodo y mapeo del estudio.")
    csv_rank = ranking_path.parent / "noticias_por_empresa.csv"
    rank_csv_ref = archived({"path": str(csv_rank), "sha256": ranking["rankings"][csv_rank.name]},
                            ranking_path.parent)
    pair_path = ranking_path.parent / "noticias_por_empresa_e_instrumento.csv"
    pair_ref = archived({"path": str(pair_path), "sha256": ranking["rankings"][pair_path.name]},
                        ranking_path.parent)
    database_path = (ranking_path.parent / ranking["database"]).resolve(strict=True)
    database_wal = database_path.with_name(database_path.name + ".wal")
    if database_wal.exists():
        raise ValueError("La base con calendario tiene un WAL pendiente.")
    database = archived({"path": str(database_path), "sha256": ranking["database_sha256"]}, ranking_path.parent)
    with csv_rank.open(encoding="utf-8-sig", newline="") as stream:
        ranks = [(row["empresa"], int(row["noticias_canonicas"])) for row in csv.DictReader(stream, strict=True)]
    ranked_ids = {company for company, _ in ranks}
    if (len(ranks) != ranking["ranked_companies"] or len(ranked_ids) != len(ranks)
            or any(not company or count <= 0 for company, count in ranks)
            or ranks != sorted(ranks, key=lambda row: (-row[1], row[0]))):
        raise ValueError("Identidades duplicadas, recuentos inválidos u orden incorrecto en la clasificación.")
    with pair_path.open(encoding="utf-8-sig", newline="") as stream:
        pairs = [(row["empresa"], row["ticker_historico_propuesto"]) for row in csv.DictReader(stream, strict=True)]
    symbols = {}
    for company, symbol in pairs:
        symbols.setdefault(company, set()).add(symbol)
    if (len(set(pairs)) != len(pairs) or len(pairs) != ranking["ranked_pairs"] or set(symbols) != ranked_ids
            or any(not symbol for _, symbol in pairs)):
        raise ValueError("La clasificación por instrumento no concuerda con las empresas.")

    evidence_ref = reference(evidence_path)
    evidence = leer_config_cientifica(evidence_path).get("companies")
    if not isinstance(evidence, dict) or not evidence.keys() <= ranked_ids:
        raise ValueError("El expediente debe contener un objeto companies con identificadores de la clasificación.")
    price_input = reference(prices_path)
    calendar, version = _calendario_xnys(date(2009, 12, 1), date(2020, 2, 28))
    expected = {day for day, _, _ in calendar}
    if not expected:
        raise ValueError("El calendario XNYS no devolvió sesiones.")
    prices, invalid, seen = {}, {}, set()
    originals = {}
    with ExitStack() as stack:
        if prices_path.suffix.lower() == ".json":
            source_manifest = leer_config_cientifica(prices_path)
            if source_manifest.get("window") != ["2009-12-01", "2020-02-28"]:
                raise ValueError("La adquisición declarada debe cubrir diciembre de 2009 a febrero de 2020.")
            series = source_manifest.get("series")
            if not isinstance(series, dict) or not series.keys() <= ranked_ids | {"SPY"}:
                raise ValueError("El manifiesto de originales requiere un objeto series por ID de la clasificación o SPY.")
            for company, item in series.items():
                ref = archived(item, prices_path.parent)
                symbol = item.get("symbol")
                if not isinstance(symbol, str) or not symbol.strip():
                    raise ValueError(f"Falta el símbolo de Yahoo para {company}.")
                if company == "SPY" and symbol != "SPY":
                    raise ValueError("El símbolo de referencia debe ser SPY.")
                if company != "SPY" and symbol not in symbols[company]:
                    relation = item.get("symbol_evidence")
                    if not isinstance(relation, list) or not relation:
                        raise ValueError(f"Falta evidencia para enlazar el símbolo de Yahoo {symbol} con {company}.")
                    ref["symbol_evidence"] = [archived(entry, prices_path.parent) for entry in relation]
                originals[company] = ref
            fields = POBLACION_PRECIO_FIELDS
            reader = chain.from_iterable(_precios_yahoo_poblacion(company, ref["symbol"], ref, ctx)
                                         for company, ref in originals.items())
        else:
            stream = stack.enter_context(prices_path.open(encoding="utf-8-sig", newline=""))
            reader = csv.DictReader(stream, strict=True)
            fields = reader.fieldnames or []
            if not set(POBLACION_PRECIO_FIELDS).issubset(fields) or len(fields) != len(set(fields)):
                raise ValueError("El CSV de precios requiere cabeceras únicas y procedencia y ajuste explícitos.")
        for row in reader:
            check_cancelled(ctx)
            if None in row or any(value is None for value in row.values()):
                raise ValueError("Fila de precios con ancho inválido.")
            company, day = row["instrument_id"], date.fromisoformat(row["session"])
            if not company or company != company.strip():
                raise ValueError("Instrumento vacío o no canónico en el CSV de precios.")
            if (company not in ranked_ids and company != "SPY") or day not in expected:
                continue
            key = company, day
            if key in seen:
                raise ValueError(f"Precio duplicado para {company} en {day}.")
            seen.add(key)
            kind = "benchmark" if company == "SPY" else "equity"
            try:
                valid_prices = all(math.isfinite(value) and value > 0
                                   for value in (float(row["open"]), float(row["close"])))
                volume = row.get("volume", "").strip()
                valid_volume = not volume or 0 <= int(volume) < 2**63
            except ValueError:
                valid_prices = valid_volume = False
            if not (valid_prices and valid_volume and row["instrument_kind"] == kind
                    and row["adjustment_policy"] == POBLACION_PRECIO_POLICY and row["source_ref"].strip()):
                invalid[company] = invalid.get(company, 0) + 1
                continue
            prices.setdefault(company, {})[day] = row

    reviews, selected, pending = [], [], []
    historical_texts = {}
    for order, (company, news) in enumerate(ranks, 1):
        check_cancelled(ctx)
        dossier = evidence.get(company, {})
        if not isinstance(dossier, dict):
            raise ValueError(f"Expediente inválido para {company}.")
        days = prices.get(company, {})
        item = {"rank": order, "company_id": company, "canonical_news": news,
                "ranked_tickers": sorted(symbols[company]), "status": "pending",
                "usable_sessions": len(days), "invalid_price_rows": invalid.get(company, 0),
                "coverage": len(days) / len(expected)}
        reviews.append(item)
        identity = dossier.get("identity_status", "pending")
        market = dossier.get("price_status", "complete" if company in originals else "pending")
        if company in originals and market == "unavailable":
            raise ValueError(f"{company} tiene un original archivado y figura sin serie.")
        if identity not in ("verified", "rejected", "pending") or market not in ("complete", "unavailable", "pending"):
            raise ValueError(f"Estado no admitido en el expediente de {company}.")
        historical = _validar_expediente_historico(
            dossier, lambda ref: archived(ref, evidence_path.parent), text_cache=historical_texts)
        item["historical_validation"] = historical
        if identity != "pending" and historical["status"] != "complete":
            identity = "pending"
            item["reason"] = "historical_evidence_pending"
        if identity == "pending":
            item.setdefault("reason", "identity_pending")
        else:
            identity_refs = dossier.get("identity_evidence")
            if not isinstance(identity_refs, list) or not identity_refs:
                raise ValueError(f"Falta evidencia archivada de identidad para {company}.")
            item["identity_evidence"] = [archived(ref, evidence_path.parent) for ref in identity_refs]
            if identity == "rejected":
                reason = dossier.get("reason")
                if not isinstance(reason, str) or not reason.strip():
                    raise ValueError(f"Falta el motivo del descarte de {company}.")
                item.update(status="excluded", reason=reason)
            elif company.startswith("orig:"):
                item["reason"] = "historical_identity_not_reconciled"
            elif dossier.get("domicile") != "US" or dossier.get("instrument_kind") != "common_stock":
                if not dossier.get("domicile") or not dossier.get("instrument_kind"):
                    raise ValueError(f"Falta domicilio o clase de instrumento en {company}.")
                item.update(status="excluded", reason="not_us_common_stock")
            elif not isinstance(dossier.get("ticker"), str) or dossier["ticker"] not in symbols[company]:
                item["reason"] = "historical_ticker_not_reconciled"
            elif len(symbols[company]) > 1 and not dossier.get("continuity_evidence"):
                item["reason"] = "instrument_continuity_pending"
            else:
                item["ticker"] = dossier["ticker"]
                item["domicile"] = dossier["domicile"]
                item["instrument_kind"] = dossier["instrument_kind"]
                if continuity := dossier.get("continuity_evidence"):
                    if not isinstance(continuity, list):
                        raise ValueError(f"Evidencia de continuidad inválida para {company}.")
                    item["continuity_evidence"] = [archived(ref, evidence_path.parent) for ref in continuity]
                if market == "pending":
                    item["reason"] = "price_verification_pending"
                else:
                    if company in originals:
                        item["price_evidence"] = [originals[company]]
                    else:
                        price_refs = dossier.get("price_evidence")
                        if not isinstance(price_refs, list) or not price_refs:
                            raise ValueError(f"Falta evidencia archivada de cotización para {company}.")
                        item["price_evidence"] = [archived(ref, evidence_path.parent) for ref in price_refs]
                    source_hashes = {ref["sha256"] for ref in item["price_evidence"]}
                    if any(not source_hashes.intersection(re.findall(r"[a-f0-9]{64}", row["source_ref"].lower()))
                           for row in days.values()):
                        raise ValueError(f"Una cotización de {company} carece de vínculo con su original archivado.")
                    if market == "unavailable":
                        if days:
                            raise ValueError(f"Hay cotizaciones utilizables para {company}, declarado sin serie.")
                        item.update(status="excluded", reason="price_series_unavailable")
                    elif 100 * len(days) < 95 * len(expected):
                        item.update(status="excluded", reason="coverage_below_95_percent")
                    else:
                        item.update(status="eligible", reason="criteria_met")
                        selected.append(item)
        if item["status"] == "pending":
            pending.append(company)
        if len(selected) == 50:
            break

    blockers = []
    if pending:
        blockers.append("unresolved_higher_ranked_candidates")
    if len(selected) < 50:
        blockers.append("fewer_than_50_eligible_companies")
    if not prices.get("SPY"):
        blockers.append("spy_prices_missing")
    elif 100 * len(prices["SPY"]) < 95 * len(expected):
        blockers.append("spy_coverage_below_95_percent")
    inputs_ref = reference(inputs_path)
    inputs = leer_config_cientifica(inputs_path)
    report = {"status": "blocked" if blockers else "complete", "blockers": blockers,
              "code_sha256": _hash_archivo(Path(__file__)),
              "historical_evidence_policy": "archived_passages_v1",
              "spy_coverage": len(prices.get("SPY", {})) / len(expected),
              "period": STUDY_PERIOD, "calendar": "XNYS", "calendar_version": version,
              "expected_sessions": len(expected), "minimum_coverage": .95,
              "eligible_count": len(selected), "reviewed_count": len(reviews), "pending": pending,
              "ranking": ranking_ref, "ranked_companies": rank_csv_ref, "ranked_pairs": pair_ref,
              "evidence": evidence_ref, "price_input": price_input, "inputs": inputs_ref, "reviews": reviews}
    target.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=target.parent) as temp:
        staged = Path(temp) / "poblacion"
        staged.mkdir()
        if not blockers:
            lm = archived(inputs["lm"], inputs_path.parent)
            spy = archived(inputs["benchmark_spy"]["raw"], inputs_path.parent)
            if any(spy["sha256"] not in re.findall(r"[a-f0-9]{64}", row["source_ref"].lower())
                   for row in prices["SPY"].values()):
                raise ValueError("Una cotización de SPY carece de vínculo con su original archivado.")
            finbert = inputs["finbert"]
            if not isinstance(finbert, dict) or finbert.get("id") != "ProsusAI/finbert" or not finbert.get("revision") or not finbert.get("files"):
                raise ValueError("Falta la revisión archivada de FinBERT.")
            finbert = {**finbert, "files": [archived(ref, inputs_path.parent) for ref in finbert["files"]]}
            price_output = staged / "precios_congelados.csv"
            with price_output.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=fields)
                writer.writeheader()
                for company in [item["company_id"] for item in selected] + ["SPY"]:
                    writer.writerows(row for _, row in sorted(prices[company].items()))
            price_hash = hash_file(price_output, ctx)
            frozen = {"schema_version": 1, "period": STUDY_PERIOD, "companies": selected,
                      "database": database, "ranking": ranking_ref, "evidence": evidence_ref,
                      "lm": lm, "finbert": finbert, "benchmark_spy": spy,
                      "prices": {"path": str(target / price_output.name), "sha256": price_hash,
                                 "revision": f"D06-{price_hash[:16]}"}}
            report["frozen_sha256"] = write_json(staged / "poblacion_congelada.json", frozen)
        write_json(staged / "revision_poblacion.json", report)
        for path, (stamp, _) in stamps.items():
            check_unchanged(path, stamp)
        if database_wal.exists():
            raise ValueError("La base con calendario adquirió un WAL durante la revisión.")
        check_cancelled(ctx)
        if target.exists():
            raise FileExistsError(target)
        staged.rename(target)
    return {"status": report["status"], "blockers": blockers, "eligible_count": len(selected),
            "reviewed_count": len(reviews), "report": str(target / "revision_poblacion.json"),
            "population": str(target / "poblacion_congelada.json") if not blockers else None}



def _calendario_disponibilidad(first, last):
    start = first.astimezone(timezone.utc).date() - timedelta(days=7)
    end = last.astimezone(timezone.utc).date() + timedelta(days=40)
    return _calendario_xnys(start, end)


def importar_cobertura(db_path: Path, csv_path: Path, coverage_revision: str, ctx: ExecutionContext) -> dict:
    import duckdb
    if not coverage_revision.strip():
        raise ValueError("Revisión de cobertura vacía.")
    report_name = "cobertura_importada.json"
    if (ctx.output_dir / report_name).exists():
        raise FileExistsError(ctx.output_dir / report_name)
    db_path = _exigir_copia_trabajo(db_path)
    csv_path = Path(csv_path).resolve(strict=True)
    source_stamp = fingerprint(csv_path)
    source_sha = hash_file(csv_path, ctx)
    check_unchanged(csv_path, source_stamp)
    rows = []
    with csv_path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        fields = reader.fieldnames or ()
        if not {"company_id", "session", "status", "source_ref"}.issubset(fields) or len(set(fields)) != len(fields):
            raise ValueError("Cobertura requiere cabeceras únicas company_id, session, status y source_ref.")
        for row in reader:
            check_cancelled(ctx)
            if None in row or any(value is None for value in row.values()):
                raise ValueError("Fila de cobertura con ancho inválido.")
            if row["status"] not in ("complete", "gap", "unknown") or not row["source_ref"].strip() or not row["company_id"].strip():
                raise ValueError("Estado o evidencia de cobertura inválidos.")
            rows.append((coverage_revision, row["company_id"], date.fromisoformat(row["session"]), row["status"], row["source_ref"]))
    if not rows:
        raise ValueError("El CSV de cobertura no contiene filas de datos; se conserva la revisión previa.")
    with closing(duckdb.connect(str(db_path))) as con:
        con.execute("BEGIN TRANSACTION")
        try:
            con.execute("CREATE TABLE IF NOT EXISTS coverage_evidence (coverage_revision VARCHAR,company_id VARCHAR,session DATE,status VARCHAR,source_ref VARCHAR,PRIMARY KEY(coverage_revision,company_id,session))")
            for row in rows:
                if not con.execute("SELECT 1 FROM companies WHERE company_id=?", [row[1]]).fetchone():
                    raise ValueError("Empresa de cobertura ajena a la base.")
            con.execute("DELETE FROM coverage_evidence WHERE coverage_revision=?", [coverage_revision])
            con.executemany("INSERT INTO coverage_evidence VALUES (?,?,?,?,?)", rows)
            check_cancelled(ctx)
            check_unchanged(csv_path, source_stamp)
            coverage_sha = _huella_tabla_cientifica(con, "coverage_evidence")
            with _informe_cambio_cientifico(report_name, {"status": "complete",
                    "source": {"path": str(csv_path), "sha256": source_sha}, "database_path": str(db_path),
                    "coverage_revision": coverage_revision, "rows": len(rows),
                    "evidence_csv_sha256": source_sha, "coverage_data_sha256": coverage_sha}, ctx) as report:
                check_cancelled(ctx)
                check_unchanged(csv_path, source_stamp)
                con.execute("COMMIT")
        except BaseException:
            con.execute("ROLLBACK")
            raise
    return report


def _huella_panel(con, mid):
    digest = hashlib.sha256()
    for table, ordering in (("aggregates", "company_id,entry_session,aggregate_revision"), ("panel", "company_id,entry_session,panel_revision")):
        cursor = con.execute(f"SELECT * FROM {table} WHERE measurement_id=? ORDER BY {ordering}", [mid])
        while rows := cursor.fetchmany(2000):
            for row in rows:
                digest.update(json_bytes([str(v) if v is not None else None for v in row]))
                digest.update(b"\n")
    exists = con.execute("SELECT count(*) FROM information_schema.tables WHERE table_name='aggregate_membership'").fetchone()[0]
    digest.update(b"membership_present" if exists else b"membership_absent")
    if exists:
        cursor = con.execute("SELECT * FROM aggregate_membership WHERE measurement_id=? ORDER BY company_id,entry_session,news_id,aggregate_revision", [mid])
        while rows := cursor.fetchmany(2000):
            for row in rows:
                digest.update(json_bytes([str(v) if v is not None else None for v in row]))
                digest.update(b"\n")
    return digest.hexdigest()


def _huella_insumos_panel(con, mid, cfg):
    digest = hashlib.sha256()
    digest.update(_identidad_poblacion(con).encode())
    queries = [("SELECT * FROM measurements WHERE measurement_id=?", [mid]),
               ("SELECT * FROM sentiment WHERE measurement_id=? ORDER BY news_id,company_id", [mid])]
    if "start" in cfg and "end" in cfg:
        queries.append(("SELECT * FROM sessions WHERE calendar_id=? AND session BETWEEN ? AND ? ORDER BY session",
                        [cfg.get("calendar_id", "XNYS"), date.fromisoformat(cfg["start"]), date.fromisoformat(cfg["end"]) + timedelta(days=90)]))
    else:
        queries.append(("SELECT * FROM sessions ORDER BY calendar_id,session", []))
    if "mapping_revision" in cfg:
        queries.append(("SELECT * FROM news_sessions WHERE mapping_revision=? ORDER BY company_id,news_id", [cfg["mapping_revision"]]))
    if "price_revision" in cfg:
        queries.append(("SELECT * FROM prices WHERE price_revision=? ORDER BY instrument_id,session", [cfg["price_revision"]]))
    if cfg.get("coverage_revision") is not None:
        queries.append(("SELECT * FROM coverage_evidence WHERE coverage_revision=? ORDER BY company_id,session", [cfg["coverage_revision"]]))
    for query, params in queries:
        cursor = con.execute(query, params)
        while rows := cursor.fetchmany(2000):
            for row in rows:
                digest.update(json_bytes([str(v) if v is not None else None for v in row]))
                digest.update(b"\n")
    return digest.hexdigest()


def _estado_panel(con, mid):
    try:
        row = con.execute("SELECT config_json,data_sha256 FROM scientific_panels WHERE measurement_id=?", [mid]).fetchone()
    except Exception as error:
        raise StageError("E_CONFIG_PENDING", "El panel no tiene configuración científica trazable.", Status.BLOCKED) from error
    if not row or _huella_panel(con, mid) != row[1]:
        raise StageError("E_INVARIANT", "Panel ausente, duplicado o modificado desde su construcción.", Status.BLOCKED)
    cfg = json.loads(row[0])
    if cfg.get("input_sha256") != _huella_insumos_panel(con, mid, cfg):
        raise StageError("E_REVISION_STALE", "Los insumos del panel cambiaron; hay que reconstruirlo.", Status.BLOCKED)
    return cfg


def construir_panel(db_path: Path, measurement_id: str, ctx: ExecutionContext, *, config: dict | None = None) -> dict:
    import duckdb
    import math
    cfg = _config_cientifica(config, "D04/D06/D08", ("aggregation", "mapping_revision", "price_revision", "coverage_revision",
        "company_ids", "start", "end", "calendar_id", "adjustment_policy", "return_kind", "coverage_policy"))
    if (ctx.output_dir / "panel_manifest.json").exists():
        raise FileExistsError(ctx.output_dir / "panel_manifest.json")
    if cfg["aggregation"] not in ("title_mean", "pooled_tokens") or cfg["calendar_id"] != "XNYS" or cfg["return_kind"] != "simple":
        raise ValueError("Agregación/calendario/retorno no soportado explícitamente.")
    if cfg["coverage_policy"] not in ("require_complete", "observed_news_only"):
        raise ValueError("Política de cobertura no soportada.")
    companies = cfg["company_ids"]
    if not isinstance(companies, list) or not companies or len(set(companies)) != len(companies):
        raise ValueError("La población debe declarar empresas únicas.")
    start, end = date.fromisoformat(cfg["start"]), date.fromisoformat(cfg["end"])
    if start > end:
        raise ValueError("Periodo de panel invertido.")
    calendar, calendar_version = _calendario_xnys(start - timedelta(days=31), end + timedelta(days=90))
    calendar_index = {day: i for i, (day, _, _) in enumerate(calendar)}
    grid = [day for day, _, _ in calendar if start <= day <= end]
    if not grid:
        raise ValueError("La población no contiene sesiones.")
    previous_open = calendar[calendar_index[grid[0]] - 1][1]
    final_open = calendar[calendar_index[grid[-1]]][1]
    db_path = _exigir_copia_trabajo(db_path)
    cfg = {**cfg, "measurement_id": measurement_id, "calendar_version": calendar_version}
    coverage_counts, without_price, inserted = {}, 0, 0
    with closing(duckdb.connect(str(db_path))) as con:
        # Las lecturas y la huella deben pertenecer al mismo snapshot de DuckDB.
        con.execute("BEGIN TRANSACTION")
        meta = con.execute("SELECT system FROM measurements WHERE measurement_id=?", [measurement_id]).fetchone()
        if not meta:
            raise ValueError("Medición inexistente.")
        if cfg["aggregation"] == "pooled_tokens" and meta[0] != "loughran_mcdonald":
            raise ValueError("La razón agrupada de tokens solo se aplica al diccionario.")
        for company in companies:
            if not con.execute("SELECT 1 FROM companies WHERE company_id=?", [company]).fetchone():
                raise ValueError("Empresa ajena a la base.")
        mapped = con.execute("""SELECT ns.company_id,ns.entry_session,ns.news_id,s.status,s.p_positive,s.p_negative,
            s.p_neutral,s.positive_count,s.negative_count,s.token_count,ns.status,n.published_at,n.published_date FROM news_sessions ns
            JOIN news n ON n.news_id=ns.news_id
            JOIN assignments a ON ns.news_id=a.news_id AND ns.company_id=a.company_id AND a.validity_status='accepted'
            LEFT JOIN sentiment s ON s.news_id=ns.news_id AND s.company_id=ns.company_id AND s.measurement_id=?
            WHERE ns.mapping_revision=? AND (ns.entry_session BETWEEN ? AND ? OR ns.entry_session IS NULL OR ns.status<>'mapped') ORDER BY 1,2,3""",
            [measurement_id, cfg["mapping_revision"], start, end]).fetchall()
        groups, seen, unresolved = {}, set(), set()
        for (company,) in con.execute("""SELECT DISTINCT a.company_id FROM assignments a JOIN news n USING(news_id)
                WHERE a.validity_status='accepted' AND NOT EXISTS (SELECT 1 FROM news_sessions ns
                WHERE ns.news_id=a.news_id AND ns.company_id=a.company_id AND ns.mapping_revision=?)
                AND ((n.published_at>=? AND n.published_at<?) OR (n.published_at IS NULL AND
                (n.published_date IS NULL OR n.published_date BETWEEN ? AND ?)))""",
                [cfg["mapping_revision"], previous_open, final_open, previous_open.date(), end]).fetchall():
            if company in companies:
                unresolved.add(company)
        for row in mapped:
            if row[0] not in companies:
                continue
            if row[10] != "mapped" or row[1] is None:
                if ((row[11] is not None and previous_open <= row[11] < final_open) or
                        (row[11] is None and (row[12] is None or previous_open.date() <= row[12] <= end))):
                    unresolved.add(row[0])
                continue
            key = row[:3]
            if key in seen or row[1] not in calendar_index:
                raise StageError("E_INVARIANT", "Asignación duplicada o sesión ajena al calendario.", Status.BLOCKED)
            index = calendar_index[row[1]]
            if row[11] is None:
                raise StageError("E_INVARIANT",
                                 "La asignación no tiene disponibilidad temporal (published_at); "
                                 "corrige el dato en origen antes de reconstruir el panel.", Status.BLOCKED)
            if index == 0 or not calendar[index - 1][1] <= row[11] < calendar[index][1]:
                raise StageError("E_INVARIANT", "Asignación temporal incompatible con D05. Vuelve a importar las sesiones.", Status.BLOCKED)
            seen.add(key)
            groups.setdefault(row[:2], []).append(row)
        evidence = {}
        if cfg["coverage_revision"] is not None:
            try:
                evidence = {(c, day): (status, ref) for c, day, status, ref in con.execute(
                    "SELECT company_id,session,status,source_ref FROM coverage_evidence WHERE coverage_revision=?", [cfg["coverage_revision"]]).fetchall()}
            except duckdb.CatalogException as error:
                raise ValueError("No existe la evidencia de cobertura indicada.") from error
            if not evidence:
                raise ValueError("Revisión de cobertura vacía o inexistente.")
        prices = {}
        for c, day, op, close, policy in con.execute("SELECT instrument_id,session,open,close,adjustment_policy FROM prices WHERE price_revision=?", [cfg["price_revision"]]).fetchall():
            if (c, day) in prices:
                raise StageError("E_INVARIANT", "Precios duplicados.", Status.BLOCKED)
            prices[(c, day)] = (op, close, policy)
        try:
            con.execute("CREATE TABLE IF NOT EXISTS scientific_panels (measurement_id VARCHAR PRIMARY KEY,config_json JSON NOT NULL,data_sha256 VARCHAR NOT NULL)")
            con.execute("CREATE TABLE IF NOT EXISTS aggregate_membership (aggregate_revision VARCHAR,measurement_id VARCHAR,company_id VARCHAR,entry_session DATE,news_id VARCHAR,PRIMARY KEY(aggregate_revision,measurement_id,company_id,entry_session,news_id))")
            con.execute("DELETE FROM aggregate_membership WHERE measurement_id=?", [measurement_id])
            con.execute("DELETE FROM aggregates WHERE measurement_id=?", [measurement_id])
            con.execute("DELETE FROM panel WHERE measurement_id=?", [measurement_id])
            for day, op, close in calendar:
                con.execute("INSERT OR REPLACE INTO sessions VALUES ('XNYS',?,?,?,?)", [day, op, close, calendar_version])
            cfg["input_sha256"] = _huella_insumos_panel(con, measurement_id, cfg)
            revision = sha256(json_bytes(cfg))
            for company in companies:
                for day in grid:
                    check_cancelled(ctx)
                    rows = groups.get((company, day), [])
                    source_status, ref = evidence.get((company, day), ("unknown", None))
                    if source_status not in ("complete", "gap", "unknown") or (source_status != "unknown" and not ref):
                        raise ValueError("Evidencia de cobertura inválida.")
                    scored = []
                    for row in rows:
                        if row[3] in ("ok", "scored"):
                            if any(v is None or not math.isfinite(v) or not 0 <= v <= 1 for v in row[4:7]) or abs(sum(row[4:7]) - 1) > .00001:
                                raise StageError("E_INVARIANT", "Puntuación no válida en el agregado.", Status.BLOCKED)
                            if meta[0] == "loughran_mcdonald" and (any(v is None for v in row[7:10]) or row[9] <= 0 or
                                    row[7] < 0 or row[8] < 0 or row[7] + row[8] > row[9] or
                                    not math.isclose(row[4], row[7] / row[9], abs_tol=1e-12) or
                                    not math.isclose(row[5], row[8] / row[9], abs_tol=1e-12)):
                                raise StageError("E_INVARIANT", "Recuentos y frecuencias léxicas incompatibles.", Status.BLOCKED)
                            scored.append(row)
                    status = ("temporal_gap" if company in unresolved else "score_gap" if len(scored) != len(rows)
                              else "no_news" if not rows and source_status == "complete" else source_status)
                    eligible = "eligible" if status in ("complete", "no_news") else "incomplete"
                    if cfg["coverage_policy"] == "observed_news_only" and status == "unknown" and rows and len(scored) == len(rows):
                        eligible = "eligible_observed"
                    pos = neg = neu = None
                    if rows and len(scored) == len(rows) and status != "temporal_gap":
                        if cfg["aggregation"] == "title_mean":
                            pos, neg, neu = (sum(r[k] for r in scored) / len(scored) for k in (4, 5, 6))
                        else:
                            if any(r[9] is None or r[9] <= 0 or r[7] is None or r[8] is None or r[7] < 0 or r[8] < 0 or r[7] + r[8] > r[9] for r in scored):
                                raise StageError("E_INVARIANT", "Recuentos léxicos inválidos.", Status.BLOCKED)
                            denom = sum(r[9] for r in scored)
                            pos, neg = sum(r[7] for r in scored) / denom, sum(r[8] for r in scored) / denom
                            neu = 1 - pos - neg
                    elif status == "no_news":
                        pos = neg = 0.0
                    con.execute("INSERT INTO aggregates VALUES (?,?,?,?,?,?,?,?,?,?)", [revision, company, day, measurement_id, pos, neg, neu, len(rows), status, eligible])
                    for row in rows:
                        con.execute("INSERT INTO aggregate_membership VALUES (?,?,?,?,?)", [revision, measurement_id, company, day, row[2]])
                    i = calendar_index[day]
                    end20 = calendar[i + 19][0]
                    p0, p20 = prices.get((company, day)), prices.get((company, end20))
                    def valid(price, column):
                        return (price is not None and price[2] == cfg["adjustment_policy"] and
                                price[column] is not None and math.isfinite(price[column]) and price[column] > 0)
                    valid_open, valid_close = valid(p0, 0), valid(p0, 1)
                    valid_end_close = valid(p20, 1)
                    r1 = r20 = segment = None
                    if valid_open and valid_close:
                        r1 = p0[1] / p0[0] - 1
                    if valid_open and valid_end_close:
                        r20 = p20[1] / p0[0] - 1
                    if valid_close and valid_end_close:
                        segment = p20[1] / p0[1] - 1
                    # Diagnóstico de entrada incompleta: falta apertura o cierre
                    # compatible, aunque algún objetivo largo sea calculable.
                    if not (valid_open and valid_close):
                        without_price += 1
                    con.execute("INSERT INTO panel VALUES (?,?,?,?,?,?,?,?,?)", [revision, company, day, measurement_id, day, end20, r1, r20, segment])
                    coverage_counts[status] = coverage_counts.get(status, 0) + 1
                    inserted += 1
            panel_sha = _huella_panel(con, measurement_id)
            con.execute("INSERT OR REPLACE INTO scientific_panels VALUES (?,?,?)", [measurement_id, json.dumps(cfg), panel_sha])
            with _informe_cambio_cientifico("panel_manifest.json", {"status": "complete", "rows": inserted,
                    "source": {"path": str(db_path), "sha256": cfg["input_sha256"], "sha256_scope": "panel_inputs"},
                    "measurement_id": measurement_id, "aggregate_revision": revision, "config": cfg,
                    "coverage_counts": coverage_counts, "without_entry_price": without_price,
                    "panel_data_sha256": panel_sha}, ctx) as report:
                check_cancelled(ctx)
                con.execute("COMMIT")
        except BaseException:
            con.execute("ROLLBACK")
            raise
    return report


def ajustar_covarianza_psd(covariance, *, method="clip_eigenvalues_to_zero") -> dict:
    """Ajusta una covarianza a PSD de forma explícita y auditable."""
    import numpy as np
    v = np.asarray(covariance, dtype=float)
    if v.ndim != 2 or v.shape[0] != v.shape[1] or not np.isfinite(v).all():
        raise ValueError("Dimensiones o valores del contraste inválidos.")
    v = (v + v.T) / 2
    eigvals, eigvecs = np.linalg.eigh(v)
    scale = float(np.max(np.abs(eigvals)))
    tolerance = 1e-10 * scale
    info = {"method": method, "eigenvalues": eigvals.tolist(),
            "min_eigenvalue": float(eigvals.min()), "max_eigenvalue": float(eigvals.max()),
            "scale": scale, "tolerance": tolerance,
            "negative_eigenvalues": int((eigvals < -tolerance).sum()), "adjusted": False}
    if info["negative_eigenvalues"] == 0:
        info["covariance"] = v.tolist()
        return info
    if method != "clip_eigenvalues_to_zero":
        raise ValueError("Ajuste de covarianza no soportado.")
    clipped = np.clip(eigvals, 0.0, None)
    adjusted = eigvecs @ np.diag(clipped) @ eigvecs.T
    adjusted = (adjusted + adjusted.T) / 2
    info["adjusted"] = True
    info["max_absolute_adjustment"] = float(np.max(np.abs(adjusted - v)))
    info["covariance"] = adjusted.tolist()
    return info


def _betacf(a: float, b: float, x: float) -> float:
    """Fracción continua de la beta incompleta (Numerical Recipes)."""
    tiny = 1e-300
    qab, qap, qam = a + b, a + 1., a - 1.
    c, d = 1., 1. - qab * x / qap
    if abs(d) < tiny:
        d = tiny
    d = 1. / d
    h = d
    for m in range(1, 201):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1. + aa * d
        if abs(d) < tiny:
            d = tiny
        c = 1. + aa / c
        if abs(c) < tiny:
            c = tiny
        d = 1. / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1. + aa * d
        if abs(d) < tiny:
            d = tiny
        c = 1. + aa / c
        if abs(c) < tiny:
            c = tiny
        d = 1. / d
        delta = d * c
        h *= delta
        if abs(delta - 1.) < 3e-14:
            break
    return h


def _beta_incompleta_regularizada(a: float, b: float, x: float) -> float:
    """Beta incompleta regularizada I_x(a,b); evita añadir SciPy solo para la t."""
    import math
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    factor = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) +
                      a * math.log(x) + b * math.log1p(-x))
    if x < (a + 1.) / (a + b + 2.):
        return factor * _betacf(a, b, x) / a
    return 1. - factor * _betacf(b, a, 1. - x) / b


def _p_t_bilateral(t: float, df: int) -> float:
    """p bilateral de Student-t con df grados de libertad."""
    return float(_beta_incompleta_regularizada(df / 2, .5, df / (df + t * t)))


class _CovarianzaNoPSD(ValueError):
    def __init__(self, adjustment):
        super().__init__("La covarianza no es simétrica semidefinida positiva.")
        self.adjustment = adjustment


def contraste_lineal(beta, covariance, weights, *, alternative="two_sided",
                     covariance_adjustment="none", reference_distribution="normal", df_clusters=None) -> dict:
    import numpy as np
    import math
    b, v, c = np.asarray(beta, dtype=float), np.asarray(covariance, dtype=float), np.asarray(weights, dtype=float)
    if b.ndim != 1 or c.shape != b.shape or v.shape != (len(b), len(b)) or not all(np.isfinite(x).all() for x in (b, v, c)):
        raise ValueError("Dimensiones o valores del contraste inválidos.")
    eigvals = np.linalg.eigvalsh((v + v.T) / 2)
    scale = float(np.max(np.abs(eigvals)))
    tolerance = 1e-10 * scale
    asimetria = float(np.max(np.abs(v - v.T))) > 1e-10 * float(np.max(np.abs(v)))
    adjustment = {"method": "none", "adjusted": False, "eigenvalues": eigvals.tolist(),
                  "min_eigenvalue": float(eigvals.min()),
                  "negative_eigenvalues": int((eigvals < -tolerance).sum()),
                  "scale": scale, "tolerance": tolerance, "covariance": v.tolist()}
    if asimetria or adjustment["min_eigenvalue"] < -tolerance:
        if covariance_adjustment == "none":
            raise _CovarianzaNoPSD({**adjustment, "covariance": None})
        adjustment = ajustar_covarianza_psd(v, method=covariance_adjustment)
        v = np.asarray(adjustment["covariance"], dtype=float)
    with np.errstate(over="ignore", invalid="ignore"):
        estimate, variance = float(c @ b), float(c @ v @ c)
    if alternative not in ("two_sided", "less", "greater"):
        raise ValueError("Alternativa de contraste desconocida.")
    finite = math.isfinite(estimate) and math.isfinite(variance)
    se = math.sqrt(variance) if finite and variance > 0 else None
    z = estimate / se if se is not None else None
    if z is None or not math.isfinite(z):
        reason = "Contraste con un resultado no finito." if not finite or z is not None else "Contraste sin varianza positiva."
        return {"status": "blocked", "reason": reason, "estimate": estimate if math.isfinite(estimate) else None,
                "variance": variance if math.isfinite(variance) else None, "se": None, "statistic": None, "p": None,
                "covariance_adjustment": adjustment}
    if reference_distribution == "normal":
        p = (math.erfc(abs(z) / math.sqrt(2)) if alternative == "two_sided" else
             .5 * math.erfc((-z if alternative == "less" else z) / math.sqrt(2)))
    elif reference_distribution == "t_clusters":
        if not isinstance(df_clusters, int) or df_clusters < 1:
            raise ValueError("La referencia t requiere grados de libertad de clúster positivos.")
        p_two = _p_t_bilateral(z, df_clusters)
        half = .5 * p_two
        p = p_two if alternative == "two_sided" else (half if (alternative == "greater") == (z >= 0) else 1. - half)
    else:
        raise ValueError("Distribución de referencia no soportada.")
    # P(Z<=z) para less y P(Z>=z) para greater; referencia declarada explícitamente.
    return {"status": "complete", "estimate": estimate, "variance": variance, "se": se,
            "statistic": z, "p": p, "alternative": alternative, "reference_distribution": reference_distribution,
            "df_clusters": df_clusters if reference_distribution == "t_clusters" else None,
            "covariance_adjustment": adjustment}


def _estimar_ols(X, y, covariance, groups, *, correction_k=None, hac_lags=5, hac_sessions=None):
    import numpy as np
    X, y = np.asarray(X, dtype=float), np.asarray(y, dtype=float)
    if X.ndim != 2 or y.shape != (len(X),) or not np.isfinite(X).all() or not np.isfinite(y).all():
        raise ValueError("Matriz de análisis inválida.")
    n, k = X.shape
    dof_k = k if correction_k is None else int(correction_k)
    if dof_k < k or dof_k >= n:
        raise ValueError("Corrección de muestra finita fuera de rango.")
    beta, _, rank, singular = np.linalg.lstsq(X, y, rcond=None)
    if rank < k or n <= dof_k:
        raise StageError("E_MATRIX_SINGULAR", "Matriz sin rango o grados de libertad suficientes.", Status.BLOCKED)
    inverse_design = np.linalg.pinv(X)
    inv = inverse_design @ inverse_design.T
    residuals = y - X @ beta
    hac_time_index = None
    if covariance == "classic":
        v = inv * float(residuals @ residuals) / (n - dof_k)
    elif covariance == "hc1":
        scores = inverse_design * residuals[None, :]
        v = scores @ scores.T * n / (n - dof_k)
    elif covariance in ("cluster_company", "cluster_two_way"):
        if groups is None or len(groups) != n or len(set(groups)) < 2:
            raise StageError("E_CONFIG_PENDING", "La covarianza agrupada requiere al menos dos empresas.", Status.BLOCKED)
        def clustered(keys):
            labels = sorted(set(keys))
            if len(labels) < 2:
                raise StageError("E_CONFIG_PENDING", "La covarianza requiere dos grupos por dimensión.", Status.BLOCKED)
            sums = []
            for label in labels:
                mask = np.array([key == label for key in keys])
                sums.append(inverse_design[:, mask] @ residuals[mask])
            sums = np.asarray(sums)
            count = len(sums)
            return (sums.T @ sums) * count / (count - 1) * (n - 1) / (n - dof_k)
        if covariance == "cluster_two_way":
            if any(not isinstance(key, tuple) or len(key) != 2 for key in groups):
                raise ValueError("La agrupación bidimensional necesita claves empresa/fecha.")
            v = clustered([g[0] for g in groups]) + clustered([g[1] for g in groups]) - clustered(groups)
        else:
            v = clustered(groups)
    elif covariance == "cluster_firm_hac":
        if groups is None or len(groups) != n or any(not isinstance(key, tuple) or len(key) != 2 for key in groups):
            raise ValueError("La sensibilidad HAC necesita claves empresa/fecha.")
        observed = {day for _, day in groups}
        periods = sorted(observed if hac_sessions is None else hac_sessions)
        positions = {day: i for i, day in enumerate(periods)}
        if len(positions) != len(periods) or not observed.issubset(positions):
            raise StageError("E_INVARIANT", "El calendario HAC contiene duplicados o no cubre la muestra.", Status.BLOCKED)
        date_codes = [positions[day] for _, day in groups]
        n_dates = len(periods)
        hac_time_index = {"unit": "observed_date" if hac_sessions is None else "XNYS_session",
                          "periods": n_dates, "observed_periods": len(observed)}
        if hac_lags < 0 or hac_lags >= n_dates:
            raise ValueError("El número de rezagos HAC debe ser menor que el número de fechas.")
        scores = inverse_design * residuals[None, :]
        by_date = np.zeros((n_dates, k), dtype=float)
        np.add.at(by_date, date_codes, scores.T)
        v = by_date.T @ by_date
        for lag in range(1, hac_lags + 1):
            weight = 1 - lag / (hac_lags + 1)
            cross = by_date[lag:].T @ by_date[:-lag]
            v += weight * (cross + cross.T)
        g_firms = len({firm for firm, _ in groups})
        if g_firms < 2:
            raise StageError("E_CONFIG_PENDING", "La sensibilidad HAC requiere al menos dos empresas.", Status.BLOCKED)
        v = (v + v.T) / 2 * g_firms / (g_firms - 1) * (n - 1) / (n - dof_k)
    else:
        raise ValueError("Covarianza no soportada.")
    return {"beta": beta.tolist(), "covariance": ((v + v.T) / 2).tolist(), "n": n,
            "rank": int(rank), "dof": n - dof_k, "rss": float(residuals @ residuals),
            "correction_k": dof_k, "hac_lags": hac_lags if covariance == "cluster_firm_hac" else None,
            "hac_time_index": hac_time_index,
            "singular_values": singular.tolist(), "covariance_type": covariance}


def _validar_referencia_analisis(con, reference, mid, protocol_revision):
    if not isinstance(reference, dict) or reference.get("status") != "complete" or reference.get("schema_version") != 1:
        raise StageError("E_CONFIG_PENDING", "Referencia final incompleta.", Status.BLOCKED)
    path = Path(reference["path"])
    if _hash_archivo(path) != reference["sha256"]:
        raise StageError("E_INVARIANT", "La evaluación de referencia fue alterada.", Status.BLOCKED)
    report = json.loads(path.read_bytes())
    if (report.get("run_id") != reference.get("producer_run_id") or report.get("status") != "complete" or
            report.get("phase") != "evaluation" or report.get("protocol_revision") != protocol_revision or
            report.get("population_sha256") != _identidad_poblacion(con) or mid not in (report.get("metrics") or {})):
        raise StageError("E_CONFIG_PENDING", "Evaluación piloto, incompleta o incompatible con la población/medición.", Status.BLOCKED)
    try:
        batch_ref = report["batch_ref"]
        batch = _verificar_tanda(con, ArtifactRef(Path(batch_ref["path"]), batch_ref["sha256"],
            batch_ref["schema_version"], batch_ref["producer_run_id"], batch_ref["status"]))
    except (KeyError, ValueError, OSError) as error:
        raise StageError("E_REVISION_STALE", "La tanda de referencia ya no es verificable.", Status.BLOCKED) from error
    if (batch["items"] != report.get("items") or batch["protocol_revision"] != protocol_revision or
            batch["phase"] != "evaluation"):
        raise StageError("E_REVISION_STALE", "La tanda no corresponde a la evaluación final.", Status.BLOCKED)
    annotation_rows, adjudication_rows = [], []
    for item in report["items"]:
        key = (item["news_id"], item["company_id"])
        rows = con.execute("SELECT evaluator_id,label,is_pilot,comment FROM annotations WHERE protocol_revision=? AND round_id=? AND news_id=? AND company_id=? ORDER BY evaluator_id",
                           [protocol_revision, batch["batch_id"], *key]).fetchall()
        adjudication = con.execute("SELECT final_label,reason FROM adjudications WHERE protocol_revision=? AND round_id=? AND news_id=? AND company_id=?",
                                   [protocol_revision, batch["batch_id"], *key]).fetchone()
        annotation_rows.append([*key, rows])
        adjudication_rows.append([*key, adjudication])
    if (sha256(json_bytes(annotation_rows)) != report.get("annotation_sha256") or
            sha256(json_bytes(adjudication_rows)) != report.get("adjudication_sha256")):
        raise StageError("E_REVISION_STALE", "Las referencias o adjudicaciones cambiaron después de evaluarse.", Status.BLOCKED)
    metadata = con.execute("SELECT * FROM measurements WHERE measurement_id=?", [mid]).fetchone()
    evaluated = report.get("measurements", {}).get(mid, {})
    if list(metadata or []) != evaluated.get("metadata"):
        raise StageError("E_REVISION_STALE", "La medición cambió después de evaluarse.", Status.BLOCKED)
    predictions = {}
    for item in report["items"]:
        key = (item["news_id"], item["company_id"])
        row = con.execute("SELECT label,status FROM sentiment WHERE measurement_id=? AND news_id=? AND company_id=?", [mid, *key]).fetchone()
        if not row or row[1] not in ("ok", "scored"):
            raise StageError("E_REVISION_STALE", "La evaluación ya no tiene las mismas predicciones.", Status.BLOCKED)
        predictions[key] = row[0]
    if sha256(json_bytes(sorted(predictions.items()))) != evaluated.get("prediction_sha256"):
        raise StageError("E_REVISION_STALE", "Las predicciones cambiaron después de evaluarse.", Status.BLOCKED)
    return reference


def _filas_asociaciones_comunes(con, mid, target, targets, comparison_ids):
    """Interseca las claves elegibles de todas las mediciones y horizontes."""
    allowed = {"r_1", "r_20", "r_1_20"}
    if target not in allowed or not targets or not set(targets) <= allowed:
        raise ValueError("Horizontes de comparación inválidos.")
    ids = list(comparison_ids)
    if not ids or mid not in ids or len(set(ids)) != len(ids):
        raise ValueError("Mediciones de comparación inválidas.")
    complete = " AND ".join("p." + name + " IS NOT NULL" for name in targets)
    return con.execute(f"""WITH eligible AS (
        SELECT p.company_id,p.entry_session,p.measurement_id,a.positive_indicator,a.negative_indicator,a.news_count,p.{target} AS y
        FROM panel p JOIN aggregates a ON p.company_id=a.company_id AND p.entry_session=a.entry_session
        AND p.measurement_id=a.measurement_id AND p.panel_revision=a.aggregate_revision
        WHERE p.measurement_id IN ({','.join('?' for _ in ids)})
        AND a.eligibility_status IN ('eligible','eligible_observed')
        AND a.positive_indicator IS NOT NULL AND a.negative_indicator IS NOT NULL AND {complete}),
        common AS (SELECT company_id,entry_session FROM eligible GROUP BY 1,2
                   HAVING count(DISTINCT measurement_id)=?)
        SELECT e.company_id,e.entry_session,e.positive_indicator,e.negative_indicator,e.news_count,e.y
        FROM eligible e JOIN common c USING(company_id,entry_session)
        WHERE e.measurement_id=? ORDER BY 1,2""", [*ids, len(ids), mid]).fetchall()


def analizar_asociaciones(db_path: Path, measurement_id: str, ctx: ExecutionContext, *, config: dict | None = None) -> dict:
    import duckdb
    import math
    import numpy as np
    cfg = _config_cientifica(config, "D10", ("estimator", "covariance", "fixed_effects", "controls", "benchmark", "targets",
        "delta_positive", "delta_negative", "alternative", "alpha", "multiplicity", "reference_distribution", "panel_decision_revision", "min_clusters",
        "sample_policy", "increment_policy", "coverage_policy"))
    cfg = {**cfg, "covariance_adjustment": cfg.get("covariance_adjustment", "none"),
           "hac_lags": cfg.get("hac_lags", 5), "hac_lags_long": cfg.get("hac_lags_long", 20)}
    if (cfg["estimator"] != "ols" or cfg["fixed_effects"] not in ("none", "company", "absorb_company") or
            cfg["benchmark"] != "none" or cfg["reference_distribution"] not in ("normal", "t_clusters")):
        raise ValueError("Estimador/efectos/benchmark/distribución no implementados; no se sustituyen silenciosamente.")
    if cfg["covariance"] not in ("classic", "hc1", "cluster_company", "cluster_two_way", "cluster_firm_hac") or cfg["multiplicity"] not in ("none", "bonferroni"):
        raise ValueError("Covarianza o multiplicidad no implementada.")
    if cfg["covariance_adjustment"] not in ("none", "clip_eigenvalues_to_zero"):
        raise ValueError("Ajuste de covarianza no soportado.")
    if (not isinstance(cfg["hac_lags"], int) or cfg["hac_lags"] < 0 or
            not isinstance(cfg["hac_lags_long"], int) or cfg["hac_lags_long"] < 0):
        raise ValueError("Los rezagos HAC deben ser enteros no negativos.")
    if cfg["sample_policy"] != "common" or cfg["increment_policy"] not in ("report_extrapolation", "require_feasible"):
        raise ValueError("Se requieren claves comunes y una política explícita para incrementos fuera de soporte.")
    targets = cfg["targets"]
    if not isinstance(targets, list) or not targets or len(set(targets)) != len(targets) or not set(targets) <= {"r_1", "r_20", "r_1_20"}:
        raise ValueError("Horizontes inválidos.")
    if cfg["controls"] not in ([], ["news_count"]):
        raise ValueError("Solo se soporta el control explícito news_count; los demás requieren ampliar el contrato.")
    for key in ("delta_positive", "delta_negative", "alpha"):
        if not isinstance(cfg[key], (int, float)) or not math.isfinite(cfg[key]) or cfg[key] <= 0:
            raise ValueError("Incrementos/alpha deben ser positivos y finitos.")
    if cfg["alpha"] >= 1 or not isinstance(cfg["min_clusters"], int) or cfg["min_clusters"] < 2:
        raise ValueError("Alpha o mínimo de grupos inválidos.")
    db_path = Path(db_path).resolve(strict=True)
    stamp = fingerprint(db_path)
    result, matrices = {}, {}
    blocked_reason = None
    with closing(duckdb.connect(str(db_path), read_only=True)) as con:
        panel_cfg = _estado_panel(con, measurement_id)
        reference = cfg.get("reference_evaluation_ref")
        if reference is not None:
            reference = _validar_referencia_analisis(con, reference, measurement_id, cfg.get("reference_protocol_revision"))
        elif cfg.get("require_reference"):
            raise StageError("E_CONFIG_PENDING", "Se declaró referencia obligatoria y no se aportó evaluación final.", Status.BLOCKED)
        if panel_cfg["decision_revision"] != cfg["panel_decision_revision"] or panel_cfg["purpose"] != cfg["purpose"]:
            raise StageError("E_CONFIG_PENDING", "D10 no corresponde a la configuración/población del panel.", Status.BLOCKED)
        if panel_cfg.get("coverage_policy") != cfg["coverage_policy"]:
            raise StageError("E_CONFIG_PENDING", "La política de cobertura no coincide con el panel.", Status.BLOCKED)
        comparison_ids = cfg.get("comparison_measurement_ids")
        if comparison_ids is None and cfg["purpose"] == "synthetic":
            comparison_ids = [measurement_id]
        elif comparison_ids is None:
            candidates = con.execute("SELECT sp.measurement_id,m.system FROM scientific_panels sp JOIN measurements m USING(measurement_id) WHERE m.system IN ('finbert','loughran_mcdonald')").fetchall()
            candidates = [(mid, system) for mid, system in candidates
                          if json.loads(con.execute("SELECT config_json FROM scientific_panels WHERE measurement_id=?", [mid]).fetchone()[0]).get("decision_revision") == cfg["panel_decision_revision"]]
            if len(candidates) != 2 or {system for _, system in candidates} != {"finbert", "loughran_mcdonald"}:
                raise StageError("E_CONFIG_PENDING", "D10 requiere los dos paneles comparables LM y FinBERT; declara comparison_measurement_ids si hay varias mediciones.", Status.BLOCKED)
            comparison_ids = sorted(mid for mid, _ in candidates)
        if (not isinstance(comparison_ids, list) or measurement_id not in comparison_ids
                or len(set(comparison_ids)) != len(comparison_ids)):
            raise ValueError("Mediciones comunes inválidas.")
        comparison_systems = []
        for other in comparison_ids:
            other_cfg = _estado_panel(con, other)
            keys = ("decision_revision", "purpose", "company_ids", "start", "end", "calendar_id", "aggregation", "mapping_revision", "price_revision", "coverage_revision", "coverage_policy", "adjustment_policy", "return_kind")
            if any(other_cfg.get(key) != panel_cfg.get(key) for key in keys):
                raise StageError("E_CONFIG_PENDING", "Los paneles de comparación tienen especificaciones distintas.", Status.BLOCKED)
            comparison_systems.append(con.execute("SELECT system FROM measurements WHERE measurement_id=?", [other]).fetchone()[0])
        if cfg["purpose"] == "study" and (len(comparison_ids) != 2 or set(comparison_systems) != {"finbert", "loughran_mcdonald"}):
            raise StageError("E_CONFIG_PENDING", "El estudio requiere comparar LM y FinBERT sobre las mismas claves.", Status.BLOCKED)
        cfg = {**cfg, "comparison_measurement_ids": comparison_ids}
        hac_sessions = None
        if cfg["covariance"] == "cluster_firm_hac" and panel_cfg.get("calendar_id") == "XNYS":
            hac_sessions = [str(day) for (day,) in con.execute(
                "SELECT session FROM sessions WHERE calendar_id='XNYS' AND session BETWEEN ? AND ? ORDER BY session",
                [panel_cfg["start"], panel_cfg["end"]]).fetchall()]
        for target in targets:
            rows = _filas_asociaciones_comunes(con, measurement_id, target, targets, comparison_ids)
            keys = [(r[0], str(r[1])) for r in rows]
            if len(set(keys)) != len(keys):
                raise StageError("E_INVARIANT", "El JOIN duplica claves del panel.", Status.BLOCKED)
            if not rows:
                raise StageError("E_DATA_PENDING", "No hay filas elegibles con cobertura y objetivo para " + target, Status.BLOCKED)
            companies = sorted({r[0] for r in rows})
            if cfg["covariance"] in ("cluster_company", "cluster_two_way", "cluster_firm_hac") and len(companies) < cfg["min_clusters"]:
                raise StageError("E_CONFIG_PENDING", "No hay suficientes grupos según D10.", Status.BLOCKED)
            if cfg["covariance"] == "cluster_two_way" and len({r[1] for r in rows}) < cfg["min_clusters"]:
                raise StageError("E_CONFIG_PENDING", "No hay suficientes fechas para agrupación bidimensional.", Status.BLOCKED)
            names = (["positive", "negative"] + cfg["controls"] if cfg["fixed_effects"] == "absorb_company"
                     else ["intercept", "positive", "negative"] + cfg["controls"])
            if cfg["fixed_effects"] == "company":
                names += ["company:" + c for c in companies[1:]]
            X, y = [], []
            for row in rows:
                if cfg["fixed_effects"] == "absorb_company":
                    values = [row[2], row[3]] + ([row[4]] if cfg["controls"] else [])
                else:
                    values = [1., row[2], row[3]] + ([row[4]] if cfg["controls"] else [])
                    if cfg["fixed_effects"] == "company":
                        values += [float(row[0] == c) for c in companies[1:]]
                X.append(values)
                y.append(row[5])
            if cfg["fixed_effects"] == "absorb_company":
                per_company = {}
                for index, row in enumerate(rows):
                    per_company.setdefault(row[0], []).append(index)
                for members in per_company.values():
                    mean_x = [sum(X[i][j] for i in members) / len(members) for j in range(len(names))]
                    mean_y = sum(y[i] for i in members) / len(members)
                    for i in members:
                        X[i] = [value - mean for value, mean in zip(X[i], mean_x)]
                        y[i] -= mean_y
            k_full = 3 + len(cfg["controls"]) + (len(companies) - 1 if cfg["fixed_effects"] != "none" else 0)
            if cfg["covariance"] in ("cluster_two_way", "cluster_firm_hac"):
                cluster_keys = [(r[0], str(r[1])) for r in rows]
            else:
                cluster_keys = [r[0] for r in rows]
            df_clusters = min(len(companies), len({r[1] for r in rows})) - 1
            hac_lags = cfg["hac_lags_long"] if target in ("r_20", "r_1_20") else cfg["hac_lags"]
            fit = _estimar_ols(X, y, cfg["covariance"], cluster_keys,
                               correction_k=k_full, hac_lags=hac_lags, hac_sessions=hac_sessions)
            weights = [0.] * len(names)
            weights[names.index("positive")] = cfg["delta_positive"]
            weights[names.index("negative")] = cfg["delta_negative"]
            try:
                contrast = contraste_lineal(fit["beta"], fit["covariance"], weights, alternative=cfg["alternative"],
                                            covariance_adjustment=cfg["covariance_adjustment"],
                                            reference_distribution=cfg["reference_distribution"],
                                            df_clusters=df_clusters)
            except _CovarianzaNoPSD as error:
                contrast = {"status": "blocked", "variance": None, "covariance_adjustment": error.adjustment}
                blocked_reason = str(error)
            if contrast["status"] != "complete":
                blocked_reason = blocked_reason or contrast["reason"]
                contrast.update(code="E_MATRIX_SINGULAR", reason=blocked_reason)
            else:
                contrast["p_adjusted"] = min(1., contrast["p"] * (len(targets) if cfg["multiplicity"] == "bonferroni" else 1))
                contrast["reject"] = contrast["p_adjusted"] < cfg["alpha"]
            support = {"positive_min": min(r[2] for r in rows), "positive_max": max(r[2] for r in rows),
                       "negative_min": min(r[3] for r in rows), "negative_max": max(r[3] for r in rows)}
            support["extrapolation"] = (cfg["delta_positive"] > support["positive_max"] - support["positive_min"] or
                                        cfg["delta_negative"] > support["negative_max"] - support["negative_min"])
            support["joint_increment_exceeds_simplex_rows"] = sum(r[2] + r[3] + cfg["delta_positive"] + cfg["delta_negative"] > 1 for r in rows)
            if not blocked_reason and cfg["increment_policy"] == "require_feasible" and (support["extrapolation"] or support["joint_increment_exceeds_simplex_rows"]):
                raise StageError("E_CONFIG_PENDING", "Incrementos fuera del soporte factible observado.", Status.BLOCKED)
            adjustment = contrast["covariance_adjustment"]
            c_vector = np.asarray(weights, dtype=float)
            with np.errstate(over="ignore", invalid="ignore"):
                original_variance = float(c_vector @ np.asarray(fit["covariance"], dtype=float) @ c_vector)
            diagnostics = {
                "eigenvalues": adjustment["eigenvalues"],
                "min_eigenvalue": adjustment["min_eigenvalue"],
                "negative_eigenvalues": adjustment["negative_eigenvalues"],
                "scale": adjustment.get("scale"),
                "tolerance": adjustment.get("tolerance"),
                "contrast_variance_original": original_variance if math.isfinite(original_variance) else None,
                "contrast_variance_effective": contrast["variance"],
                "reference_distribution": cfg["reference_distribution"],
                "df_clusters": df_clusters if cfg["reference_distribution"] == "t_clusters" else None,
                "omitted_company": companies[0] if cfg["fixed_effects"] == "company" else None,
                "design_sha256": sha256(json_bytes({"keys": keys, "X": X, "y": y})),
            }
            result[target] = {**fit, "coefficient_names": names, "contrast": contrast,
                              "covariance_adjustment": adjustment,
                              "covariance_original": fit["covariance"],
                              "covariance_effective": adjustment["covariance"],
                              "covariance_contract": {
                                  "original": "covariance_original: matriz agrupada sin ajustar (compatible con versiones anteriores).",
                                  "effective": "covariance_effective: matriz usada por el contraste; reflejada en covariance_adjustment.covariance.",
                                  "note": "En un contraste completo, la varianza, el error estándar y el p-valor proceden de la matriz efectiva."},
                              "psd_diagnostics": diagnostics,
                              "support_diagnostics": support,
                              "expected_signs": fit["beta"][names.index("positive")] > 0 and fit["beta"][names.index("negative")] < 0}
            matrices[target] = {"keys": keys, "coefficient_names": names, "X": X, "y": y}
            if blocked_reason:
                break
    check_unchanged(db_path, stamp)
    ctx.output_dir.mkdir(parents=True, exist_ok=True)
    matrix_path = ctx.output_dir / "matriz_analisis.json"
    if matrix_path.exists():
        raise FileExistsError(matrix_path)
    matrix_hash = write_json(matrix_path, matrices)
    reference_note = ("Referencia t de Student con min(G_empresa, G_fecha) − 1 grados de libertad."
                      if cfg["reference_distribution"] == "t_clusters" else
                      "Referencia normal asintótica. La inferencia puede ser imprecisa con pocos grupos.")
    report = _guardar_evaluacion(db_path, "analisis_asociaciones.json", {
        "status": "blocked" if blocked_reason else "complete", "measurement_id": measurement_id,
        "targets_not_run": [target for target in targets if target not in result],
        "n": {target: data["n"] for target, data in result.items()}, "config": cfg, "results": result,
        "reference_evaluation_ref": reference,
        "matrix_ref": {"path": str(matrix_path), "sha256": matrix_hash},
        "limitations": [reference_note, "El diseño observacional limita la interpretación causal."]}, ctx, expected_stamp=stamp)
    if blocked_reason:
        raise StageError("E_MATRIX_SINGULAR", f"{blocked_reason} Informe: {report['report_path']}", Status.BLOCKED)
    return report


def aplicar_sentimiento_diccionario(db_path: Path, dict_path: Path,
                                    ctx: ExecutionContext | None = None, *, block_size: int = 10000) -> dict:
    """Puntua titulares con el diccionario Loughran-McDonald.

    Escala nativa: recuentos de palabras positivas y negativas divididos por
    el número de palabras del titular; no es una probabilidad de FinBERT ni
    debe combinarse con ella. La regla de negación queda pendiente de decisión
    metodológica y no se aplica aquí."""
    import duckdb
    db_path = Path(db_path).resolve(strict=True)
    dict_path = Path(dict_path).resolve(strict=True)
    dictionary_stamp = fingerprint(dict_path)
    dictionary_sha = _hash_archivo(dict_path)
    # Cargar diccionario
    words_pos = set()
    words_neg = set()
    with dict_path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        fields = [(f or "").strip().lower() for f in reader.fieldnames or []]
        if (len(set(fields)) != len(fields) or not ({"word", "term"} & set(fields)) or
                not ("sentiment" in fields or ({"positive", "pos"} & set(fields) and {"negative", "neg"} & set(fields)))):
            raise ValueError("El diccionario requiere word/term y sentiment o columnas positive/negative.")
        for raw in reader:
            if None in raw or any(value is None for value in raw.values()):
                raise ValueError("Fila de diccionario con ancho inválido.")
            row = {key.strip().lower(): value for key, value in raw.items()}
            word = (row.get("word") or row.get("term") or "").strip().lower()
            if not word:
                raise ValueError("Palabra vacía en el diccionario.")
            pos_flag = False
            neg_flag = False
            if "sentiment" in fields:
                val = row["sentiment"].strip().lower()
                if val not in {"positive", "pos", "1", "negative", "neg", "-1", "neutral", "0"}:
                    raise ValueError("Polaridad desconocida en el diccionario.")
                pos_flag = val in {"positive", "pos", "1"}
                neg_flag = val in {"negative", "neg", "-1"}
            else:
                import math
                def flag(key, alternative, current=row):
                    value = float((current.get(key, current.get(alternative)) or "0").strip() or "0")
                    if not math.isfinite(value) or not value.is_integer():
                        raise ValueError("Indicador léxico no finito o no entero.")
                    return value > 0
                pos_flag = flag("positive", "pos")
                neg_flag = flag("negative", "neg")
            if pos_flag:
                words_pos.add(word)
            if neg_flag:
                words_neg.add(word)
    check_unchanged(dict_path, dictionary_stamp)
    if not words_pos and not words_neg:
        raise ValueError("El diccionario no contiene palabras de polaridad utilizables.")
    if words_pos & words_neg:
        raise ValueError("El diccionario contiene palabras en ambas polaridades.")
    if not isinstance(block_size, int) or isinstance(block_size, bool) or block_size < 1:
        raise ValueError("El bloque LM debe ser un entero positivo.")
    if ctx is None:
        ctx = ExecutionContext("dict", Path(gettempdir()) / "tfm_dict", Event(), lambda _: None)
    ctx.output_dir.mkdir(parents=True, exist_ok=True)
    output = ctx.output_dir / "diccionario.duckdb"
    staged = ctx.output_dir / "diccionario_parcial.duckdb"
    identity_path = ctx.output_dir / "diccionario_parcial.json"
    manifest_path = ctx.output_dir / "diccionario_manifest.json"
    stamp = fingerprint(db_path)
    code_sha = _hash_archivo(Path(__file__))
    expected = {"schema_version": 1, "source_path": str(db_path),
                "source_fingerprint": list(stamp), "dictionary_sha256": dictionary_sha,
                "storage_code_sha256": code_sha}
    if output.exists() and manifest_path.exists():
        published = json.loads(manifest_path.read_bytes())
        if (published.get("status") != "complete"
                or published.get("source_fingerprint") != list(stamp)
                or published.get("dictionary", {}).get("sha256") != dictionary_sha
                or published.get("storage_code_sha256") != code_sha
                or _hash_archivo(output) != published["output"]["sha256"]):
            raise ValueError("La medición LM publicada no corresponde a esta ejecución.")
        return {**published["result"], "database_path": str(output)}
    if staged.exists() or output.exists():
        if not identity_path.exists():
            raise ValueError("La base LM parcial carece de identidad; se conserva.")
        identity = json.loads(identity_path.read_bytes())
        if any(identity.get(key) != value for key, value in expected.items()):
            raise ValueError("El punto de recuperación LM no coincide con fuente, diccionario o código.")
    else:
        if identity_path.exists():
            raise ValueError("Existe identidad LM sin base parcial; revisar los artefactos conservados.")
        copying = ctx.output_dir / "diccionario_copiando.duckdb"
        copying.unlink(missing_ok=True)
        _copiar_duckdb_estable(db_path, copying)
        source_hash = hash_file(copying, ctx)
        check_unchanged(db_path, stamp)
        identity = {**expected, "source_sha256": source_hash, "origin_code_sha256": code_sha,
                    "measurement_id": sha256(json_bytes(["loughran_mcdonald", code_sha,
                                                          dictionary_sha, "dict_v2"])),
                    "adopted_legacy": False}
        write_json(identity_path, identity)
        copying.rename(staged)
    origin_code = identity["origin_code_sha256"]
    measurement_id = identity["measurement_id"]
    if measurement_id != sha256(json_bytes(["loughran_mcdonald", origin_code, dictionary_sha, "dict_v2"])):
        raise ValueError("La identidad de la medición LM no reproduce su algoritmo original.")
    source_hash = identity["source_sha256"]
    working = staged if staged.exists() else output
    rules = {"scope": "title", "by_title": True, "positive_words": len(words_pos),
             "negative_words": len(words_neg), "dictionary_sha256": dictionary_sha,
             "scale": "lexical_frequency", "label_rule": "positive_if_pos_gt_neg_negative_if_neg_gt_pos_else_neutral",
             "negation": "not_applied", "negation_status": "exploratory_pending_D07"}

    def score(title):
        tokens = re.findall(r"[a-z]+(?:'[a-z]+)?", (title or "").lower())
        n = len(tokens)
        if not n:
            return None
        pos = sum(t in words_pos for t in tokens)
        neg = sum(t in words_neg for t in tokens)
        label = "positive" if pos > neg else ("negative" if neg > pos else "neutral")
        return label, pos / n, neg / n, (n - pos - neg) / n, pos, neg, n

    with closing(duckdb.connect(str(working))) as con:
        con.execute("""CREATE TABLE IF NOT EXISTS sentiment_titles (
            news_id VARCHAR NOT NULL, measurement_id VARCHAR NOT NULL,
            label VARCHAR NOT NULL, p_positive DOUBLE NOT NULL, p_negative DOUBLE NOT NULL,
            p_neutral DOUBLE NOT NULL, token_count BIGINT NOT NULL, truncated BOOLEAN NOT NULL,
            language_signal VARCHAR NOT NULL, PRIMARY KEY (news_id, measurement_id))""")
        row = con.execute("SELECT * FROM measurements WHERE measurement_id=?", [measurement_id]).fetchone()
        if row:
            if (row[1:4] != ("loughran_mcdonald", dictionary_sha, "lexical_regex_v1")
                    or row[5] != origin_code or json.loads(row[4]) != rules):
                raise ValueError("Las reglas de la medición LM existente no coinciden.")
        else:
            if identity.get("adopted_legacy"):
                raise ValueError("No aparece la medición original en la base adoptada.")
            con.execute("INSERT INTO measurements VALUES (?,?,?,?,?,?)",
                        [measurement_id, "loughran_mcdonald", dictionary_sha, "lexical_regex_v1", json.dumps(rules), origin_code])
        con.execute("CREATE TABLE IF NOT EXISTS lm_progress (singleton INTEGER PRIMARY KEY, payload JSON, processed_news BIGINT)")
        saved = con.execute("SELECT payload FROM lm_progress WHERE singleton=1").fetchone()
        if saved:
            progress = json.loads(saved[0])
            if (progress["measurement_id"], progress["source_sha256"], progress["storage_code_sha256"]) != (measurement_id, source_hash, code_sha):
                raise ValueError("El cursor LM no pertenece a esta medición.")
        else:
            baseline = con.execute("SELECT count(*) FROM sentiment_titles WHERE measurement_id=?", [measurement_id]).fetchone()[0]
            count, unscored = con.execute("SELECT count(*),count(*) FILTER(WHERE status='not_scored') FROM sentiment WHERE measurement_id=?", [measurement_id]).fetchone()
            progress = {"measurement_id": measurement_id, "source_sha256": source_hash,
                        "storage_code_sha256": code_sha, "phase": "titles", "last_rowid": -1,
                        "processed_news": 0, "baseline_titles": baseline,
                        "last_news_id": None, "last_company_id": None,
                        "assignments_done": count, "unscored_assignments": unscored}
            con.execute("INSERT INTO lm_progress VALUES (1,?,0)", [json.dumps(progress)])
        total_news = con.execute("SELECT count(*) FROM news WHERE trim(coalesce(title_clean,title_original,''))<>''").fetchone()[0]

        def commit_block(table, values):
            transfer = ctx.output_dir / "lm_transfer.csv"
            try:
                if values:
                    with transfer.open("w", encoding="utf-8", newline="") as stream:
                        csv.writer(stream).writerows(values)
                con.execute("BEGIN TRANSACTION")
                try:
                    if values:
                        escaped = str(transfer).replace("'", "''")
                        con.execute(f"COPY {table} FROM '{escaped}' (FORMAT CSV, HEADER FALSE, NULL '')")
                    con.execute("INSERT OR REPLACE INTO lm_progress VALUES (1,?,?)",
                                [json.dumps(progress), progress["processed_news"]])
                    con.execute("COMMIT")
                except BaseException:
                    con.execute("ROLLBACK")
                    raise
            finally:
                transfer.unlink(missing_ok=True)

        if progress["phase"] == "titles":
            ctx.emit(f"LM recuperado: {progress['baseline_titles']:,} titulares previos; cursor {progress['last_rowid']}.")
            with closing(con.cursor()) as reader:
                reader.execute("""SELECT n.rowid,n.news_id,coalesce(n.title_clean,n.title_original)
                    FROM news n WHERE n.rowid>? AND trim(coalesce(n.title_clean,n.title_original,''))<>''
                    AND NOT EXISTS (SELECT 1 FROM sentiment_titles t WHERE t.news_id=n.news_id AND t.measurement_id=?)
                    ORDER BY n.rowid""", [progress["last_rowid"], measurement_id])
                while block := reader.fetchmany(block_size):
                    check_cancelled(ctx)
                    values = []
                    for _, nid, title in block:
                        value = score(title)
                        if value is not None:
                            label, pp, pn, pu, _, _, n = value
                            values.append((nid,measurement_id,label,pp,pn,pu,n,False,indicio_idioma_titular(title)))
                    progress["last_rowid"] = block[-1][0]
                    progress["processed_news"] += len(block)
                    commit_block("sentiment_titles",values)
                    done = progress["baseline_titles"]+progress["processed_news"]
                    _informar(ctx,done,total_news,f"LM · titulares procesados · {done:,}/{total_news:,}")
            progress["phase"] = "assignments"
            commit_block("sentiment_titles",[])
        if progress["phase"] == "assignments":
            total_assignments = con.execute("SELECT count(*) FROM (SELECT DISTINCT news_id,company_id FROM assignments WHERE validity_status='accepted')").fetchone()[0]
            with closing(con.cursor()) as reader:
                reader.execute("""WITH accepted AS (SELECT DISTINCT news_id,company_id FROM assignments WHERE validity_status='accepted')
                    SELECT a.news_id,a.company_id,coalesce(n.title_clean,n.title_original),
                           t.label,t.p_positive,t.p_negative,t.p_neutral,t.token_count
                    FROM accepted a LEFT JOIN news n ON n.news_id=a.news_id
                    LEFT JOIN sentiment_titles t ON t.news_id=a.news_id AND t.measurement_id=?
                    WHERE (?::VARCHAR IS NULL OR a.news_id>? OR (a.news_id=? AND a.company_id>?))
                    AND NOT EXISTS (SELECT 1 FROM sentiment s WHERE s.measurement_id=? AND s.news_id=a.news_id AND s.company_id=a.company_id)
                    ORDER BY a.news_id,a.company_id""",
                    [measurement_id,progress["last_news_id"],progress["last_news_id"],progress["last_news_id"],progress["last_company_id"],measurement_id])
                while block := reader.fetchmany(block_size):
                    check_cancelled(ctx)
                    values = []
                    for nid,cid,title,label,pp,pn,pu,tokens in block:
                        value = score(title)
                        if value is None:
                            values.append((nid,cid,measurement_id,None,None,None,None,None,None,None,"not_scored",False,"title_missing_or_zero_lexical_tokens"))
                            progress["unscored_assignments"] += 1
                        else:
                            expected_label,p_pos,p_neg,p_neu,pos,neg,n = value
                            if (label,pp,pn,pu,tokens) != (expected_label,p_pos,p_neg,p_neu,n):
                                raise ValueError("La puntuación LM guardada no reproduce el titular y diccionario.")
                            values.append((nid,cid,measurement_id,label,pp,pn,pu,pos,neg,n,"scored",False,None))
                    progress["last_news_id"],progress["last_company_id"] = block[-1][:2]
                    progress["assignments_done"] += len(block)
                    commit_block("sentiment",values)
                    done = progress["assignments_done"]
                    _informar(ctx,done,total_assignments,f"LM · asignaciones confirmadas · {done:,}/{total_assignments:,}")
            progress["phase"] = "complete"
            commit_block("sentiment",[])
        scored_titles = con.execute("SELECT count(*) FROM sentiment_titles WHERE measurement_id=?", [measurement_id]).fetchone()[0]
        if identity.get("target_scored_titles") is not None and scored_titles != identity["target_scored_titles"]:
            raise ValueError("El total LM no coincide con el conjunto puntuable preservado.")
        con.execute("CHECKPOINT")
    check_cancelled(ctx)
    check_unchanged(db_path,stamp)
    check_unchanged(dict_path,dictionary_stamp)
    result = {"measurement_id":measurement_id,"assignments":progress["assignments_done"]-progress["unscored_assignments"],
              "unscored_assignments":progress["unscored_assignments"],"scored_titles":scored_titles,
              "positive_words":len(words_pos),"negative_words":len(words_neg),"database_path":str(output)}
    if working != output:
        working.rename(output)
    write_json(manifest_path,{"status":"complete","run_id":ctx.run_id,"result":result,
               "source":{"path":str(db_path),"sha256":source_hash},"source_fingerprint":list(stamp),
               "dictionary":{"path":str(dict_path),"sha256":dictionary_sha},
               "output":{"path":str(output),"sha256":hash_file(output,ctx)},
               "code_sha256":origin_code,"storage_code_sha256":code_sha,
               "adopted_legacy":identity.get("adopted_legacy",False),"block_size":block_size})
    identity_path.unlink()
    return result



def _ridge_improvement(reference, text):
    return {"absolute": reference - text, "relative": (reference - text) / reference if reference else None}


def _ridge_fit(x, y, lam, intercept, scale):
    import numpy as np
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    if x.ndim != 2 or len(y) < 2 or not np.isfinite(x).all() or not np.isfinite(y).all():
        raise ValueError("Muestra o matriz Ridge inválida/insuficiente.")
    mean = x.mean(axis=0) if scale else np.zeros(x.shape[1])
    std = x.std(axis=0) if scale else np.ones(x.shape[1])
    std[std == 0] = 1
    z = (x - mean) / std
    if intercept:
        z = np.column_stack((np.ones(len(z)), z))
    if z.shape[1] == 0:
        raise ValueError("Referencia sin predictores requiere intercepto.")
    penalty = np.eye(z.shape[1]) * lam
    if intercept:
        penalty[0, 0] = 0
    try:
        beta = np.linalg.solve(z.T @ z + penalty, z.T @ y)
    except np.linalg.LinAlgError as error:
        raise ValueError("Matriz Ridge no resoluble.") from error
    return {"beta": beta.tolist(), "mean": mean.tolist(), "std": std.tolist(), "fit_intercept": intercept}


def _ridge_predict(model, x):
    import numpy as np
    z = (np.asarray(x, dtype=float) - np.asarray(model["mean"])) / np.asarray(model["std"])
    if model["fit_intercept"]:
        z = np.column_stack((np.ones(len(z)), z))
    return z @ np.asarray(model["beta"])


def _ridge_partition(rows, train_end, validation_end, next_openings):
    """La fecha entera se purga si alguna etiqueta alcanza el siguiente conjunto."""
    groups = [[r for r in rows if r[1] <= train_end],
              [r for r in rows if train_end < r[1] <= validation_end],
              [r for r in rows if r[1] > validation_end]]
    if any(not g for g in groups):
        raise ValueError("Se requieren tres conjuntos temporales no vacíos.")
    purged = []
    for i, boundary in enumerate(next_openings):
        bad = {r[1] for r in groups[i] if r[3] >= boundary}
        purged.append(sorted(str(d) for d in bad))
        groups[i] = [r for r in groups[i] if r[1] not in bad]
    if any(not g for g in groups) or len(groups[0]) < 2:
        raise ValueError("Purga temporal deja muestras insuficientes.")
    return groups, purged


def entrenar_ridge(db_path: Path, measurement_id: str, ctx: ExecutionContext, *, config=None) -> dict:
    import duckdb
    import math
    import numpy as np
    cfg = _config_cientifica(config, "D11", ("dictionary_measurement_id", "finbert_measurement_id",
        "baseline_features", "target", "lambda_grid", "train_end", "validation_end", "fit_intercept", "scale", "refit", "boundary_policy"))
    if cfg["target"] not in ("r_1", "r_20", "r_1_20") or cfg["boundary_policy"] != "purge_equal":
        raise ValueError("Objetivo o política temporal Ridge no soportado.")
    if cfg["baseline_features"] not in ([], ["news_count"]) or any(type(cfg[k]) is not bool for k in ("fit_intercept", "scale", "refit")):
        raise ValueError("Predictores o banderas Ridge inválidos.")
    grid = cfg["lambda_grid"]
    if not isinstance(grid, list) or not grid or any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or v <= 0 for v in grid):
        raise ValueError("lambda_grid requiere números positivos finitos.")
    grid = sorted(set(grid))
    if cfg["purpose"] == "study":
        if cfg["target"] != "r_1" or (cfg["train_end"], cfg["validation_end"]) != RIDGE_STUDY_CUTS:
            raise StageError("E_CONFIG_PENDING", "D11/T159 requiere r_1 y los cortes 2015-12-31 y 2017-12-31.", Status.BLOCKED)
        if cfg["baseline_features"] != ["news_count"] or not all(cfg[key] for key in ("fit_intercept", "scale", "refit")):
            raise StageError("E_CONFIG_PENDING", "D11/T159 requiere news_count, intercepto, escalado y reajuste.", Status.BLOCKED)
    train_end, val_end = date.fromisoformat(cfg["train_end"]), date.fromisoformat(cfg["validation_end"])
    if train_end >= val_end:
        raise ValueError("Cortes Ridge invertidos.")
    mids = [cfg["dictionary_measurement_id"], cfg["finbert_measurement_id"]]
    if mids[0] == mids[1] or measurement_id not in mids:
        raise ValueError("Ridge requiere dos mediciones diferentes y una medición seleccionada compatible.")
    db_path = Path(db_path).resolve(strict=True)
    stamp = fingerprint(db_path)
    with closing(duckdb.connect(str(db_path), read_only=True)) as con:
        states = [_estado_panel(con, mid) for mid in mids]
        if any(s["purpose"] != cfg["purpose"] for s in states):
            raise ValueError("Propósitos de panel y Ridge incompatibles.")
        if cfg["purpose"] == "study":
            for state, mid in zip(states, mids):
                if ((state.get("start"), state.get("end")) != STUDY_PERIOD or state.get("calendar_id") != "XNYS"):
                    raise StageError("E_CONFIG_PENDING", "D11/T159 requiere paneles XNYS del 2010-01-01 al 2019-12-31.", Status.BLOCKED)
                if (state.get("measurement_id") != mid or not state.get("decision_revision") or
                        state["decision_revision"] != cfg.get("panel_decision_revision", states[0].get("decision_revision"))):
                    raise StageError("E_CONFIG_PENDING", "D11 requiere las dos mediciones seleccionadas y la misma revisión de decisión del panel.", Status.BLOCKED)
            outside = con.execute("""SELECT 1 FROM panel WHERE measurement_id IN (?,?)
                AND entry_session NOT BETWEEN ? AND ? LIMIT 1""", [*mids, *STUDY_PERIOD]).fetchone()
            if outside:
                raise StageError("E_CONFIG_PENDING", "D11/T159 encontró fechas de entrada fuera de 2010–2019. Reconstruye los paneles.", Status.BLOCKED)
        comparable = ("mapping_revision", "price_revision", "coverage_revision", "coverage_policy", "calendar_id", "calendar_version", "adjustment_policy", "return_kind", "company_ids", "start", "end")
        if any(states[0].get(k) != states[1].get(k) for k in comparable):
            raise ValueError("Paneles Ridge proceden de insumos o poblaciones incompatibles.")
        systems = [con.execute("SELECT system FROM measurements WHERE measurement_id=?", [mid]).fetchone() for mid in mids]
        if systems != [("loughran_mcdonald",), ("finbert",)]:
            raise ValueError("Las variantes requieren LM y FinBERT identificados.")
        next_openings = []
        for cutoff in (train_end, val_end):
            session = con.execute("""SELECT open_at FROM sessions WHERE calendar_id='XNYS' AND session>?
                ORDER BY session LIMIT 1""", [cutoff]).fetchone()
            if session is None or session[0] is None:
                raise StageError("E_DATA_PENDING", f"D11 requiere la apertura de la primera sesión XNYS posterior a {cutoff}.", Status.BLOCKED)
            next_openings.append(session[0])
        data = []
        end = "end_1" if cfg["target"] == "r_1" else "end_20"
        for mid in mids:
            query = f"SELECT p.company_id,p.entry_session,s.open_at,e.close_at,p.{cfg['target']},a.news_count,a.positive_indicator,a.negative_indicator FROM panel p JOIN aggregates a USING(company_id,entry_session,measurement_id) JOIN sessions s ON s.calendar_id='XNYS' AND s.session=p.entry_session JOIN sessions e ON e.calendar_id='XNYS' AND e.session=p.{end} WHERE p.measurement_id=? AND a.eligibility_status IN ('eligible','eligible_observed') ORDER BY p.entry_session,p.company_id"
            found = con.execute(query, [mid]).fetchall()
            mapping = {}
            for row in found:
                key = (row[0], row[1])
                if key in mapping:
                    raise StageError("E_INVARIANT", "Claves Ridge duplicadas.", Status.BLOCKED)
                if any(v is None for v in row[2:]) or any(not math.isfinite(float(v)) for v in row[4:]):
                    continue
                if row[3] < row[2]:
                    raise ValueError("Etiqueta disponible antes de apertura.")
                mapping[key] = row
            data.append(mapping)
    common = sorted(data[0].keys() & data[1].keys(), key=lambda k: (k[1], k[0]))
    rows = []
    for key in common:
        a, b = data[0][key], data[1][key]
        if a[2:6] != b[2:6]:
            raise ValueError("Objetivos, tiempos o referencia distintos entre variantes.")
        rows.append((*a[:5], a[5], a[6], a[7], b[6], b[7]))
    groups, purged = _ridge_partition(rows, train_end, val_end, next_openings)
    variants = {}
    for name, indices in (("reference", []), ("reference_lm", [6, 7]), ("reference_finbert", [8, 9])):
        indices = ([5] if cfg["baseline_features"] else []) + indices
        def xy(group, feature_indices=tuple(indices)):
            return np.asarray([[r[i] for i in feature_indices] for r in group], dtype=float).reshape(len(group), len(feature_indices)), np.asarray([r[4] for r in group])
        xt, yt = xy(groups[0])
        xv, yv = xy(groups[1])
        losses = []
        for lam in grid:
            check_cancelled(ctx)
            model = _ridge_fit(xt, yt, lam, cfg["fit_intercept"], cfg["scale"])
            losses.append({"lambda": lam, "mae": float(np.mean(np.abs(_ridge_predict(model, xv) - yv)))})
        chosen = min(losses, key=lambda v: (v["mae"], v["lambda"]))["lambda"]
        selection_model = _ridge_fit(xt, yt, chosen, cfg["fit_intercept"], cfg["scale"])
        final_x, final_y = xy(groups[0] + groups[1] if cfg["refit"] else groups[0])
        model = _ridge_fit(final_x, final_y, chosen, cfg["fit_intercept"], cfg["scale"])
        xx, yy = xy(groups[2])
        predictions = _ridge_predict(model, xx)
        hits = int(np.count_nonzero(np.sign(predictions) == np.sign(yy)))
        variants[name] = {"lambda": chosen, "validation_losses": losses, "selection_model": selection_model,
            "model": model, "feature_indices": indices, "mae_test": float(np.mean(np.abs(predictions - yy))),
            "directional_accuracy_test": {"hits": hits, "n": len(yy),
                                          "accuracy": hits / len(yy) if len(yy) else None,
                                          "tie_policy": "signo exacto; cero cuenta como signo 0"},
            "predictions": [{"company_id": r[0], "session": str(r[1]), "actual": float(y), "prediction": float(p)} for r, y, p in zip(groups[2], yy, predictions)]}
    for name in ("reference_lm", "reference_finbert"):
        variants[name]["improvement"] = _ridge_improvement(variants["reference"]["mae_test"], variants[name]["mae_test"])
    result = {"status": "complete", "config": cfg, "panel_configs": states, "numpy_version": np.__version__,
        "target": cfg["target"], "lambda_tie_break": "smallest", "purged_dates": purged,
        "partition_openings": dict(zip(("validation", "test"), (t.isoformat() for t in next_openings))),
        "feature_available_at": "entry_open", "label_available_at": "target_end_close", "variants": variants,
        "directional_accuracy_definition": "Aciertos de signo(predicción)=signo(real) en prueba; métrica complementaria del MAE (T159).",
        "keys": {name: [{"company_id": r[0], "session": str(r[1]), "feature_available_at": r[2].isoformat(), "label_available_at": r[3].isoformat()} for r in group] for name, group in zip(("train", "validation", "test"), groups)}}
    return _guardar_evaluacion(db_path, "ridge.json", result, ctx, expected_stamp=stamp)


def _verificar_ridge():
    import numpy as np
    from datetime import datetime, timezone
    stamp = lambda day, hour: datetime(2020, 1, day, hour, tzinfo=timezone.utc)
    rows = [("a", date(2020, 1, d), stamp(d, 14), stamp(d, 21), .01) for d in range(1, 10)]
    # V21/V31: una empresa cruza la frontera; se purga su fecha completa.
    rows.append(("b", date(2020, 1, 3), stamp(3, 14), stamp(4, 14), .02))
    groups, purged = _ridge_partition(rows, date(2020, 1, 3), date(2020, 1, 6), (stamp(4, 14), stamp(7, 14)))
    assert purged[0] == ["2020-01-03"] and all(r[1].day != 3 for r in groups[0])
    # V22: perturbación de test no entra en selección ni escalado.
    x, y = [[0.], [1.], [2.]], [0., 1., 2.]
    models = [_ridge_fit(x, y, lam, True, True) for lam in (.1, 1.)]
    before = [dict(m) for m in models]
    for model in models:
        _ridge_predict(model, [[1000000.]])
    assert models == before and models[0]["mean"] == [1.]
    assert np.isfinite(_ridge_predict(_ridge_fit([[], []], [1., 3.], 1., True, True), [[]])).all()
    # V35: mejora absoluta/relativa y denominador cero explícito.
    assert _ridge_improvement(2., 1.5) == {"absolute": .5, "relative": .25}
    assert _ridge_improvement(0., 1.)["relative"] is None
    import duckdb
    with TemporaryDirectory(prefix="tfm-ridge-") as temporary:
        root = Path(temporary)
        db = root / "ridge.duckdb"
        days = [date.fromisoformat(d) for d in ("2015-12-29", "2015-12-30", "2015-12-31",
                "2016-01-04", "2016-01-05", "2017-12-29", "2018-01-02", "2018-01-03", "2018-01-04")]
        def save_state(con, mid, **overrides):
            state = {"purpose": "synthetic", "decision_revision": "fixture-panel", "measurement_id": mid,
                     "calendar_id": "XNYS", "start": "2010-01-01", "end": "2019-12-31", **overrides}
            state["input_sha256"] = _huella_insumos_panel(con, mid, state)
            con.execute("DELETE FROM scientific_panels WHERE measurement_id=?", [mid])
            con.execute("INSERT INTO scientific_panels VALUES (?,?,?)", [mid, json.dumps(state), _huella_panel(con, mid)])
        with closing(duckdb.connect(str(db))) as con:
            con.execute(BASE_DDL)
            con.execute("CREATE TABLE scientific_panels (measurement_id VARCHAR,config_json JSON,data_sha256 VARCHAR)")
            for day in days:
                opening = datetime(day.year, day.month, day.day, 14, 30, tzinfo=timezone.utc)
                con.execute("INSERT INTO sessions VALUES ('XNYS',?,?,?,'synthetic')", [day, opening, opening.replace(hour=21, minute=0)])
            for mid, system in (("lm", "loughran_mcdonald"), ("fb", "finbert")):
                con.execute("INSERT INTO measurements VALUES (?,?,'fixture','fixture','{}','fixture')", [mid, system])
                for d, day in enumerate(days, 1):
                    label_day = days[6] if day == days[5] else day
                    con.execute("INSERT INTO panel VALUES ('p','a',?,?,?,?,?,?,NULL)", [day, mid, day, label_day, d / 100, d / 100])
                    con.execute("INSERT INTO aggregates VALUES ('a','a',?,?,?,?,?,1,'complete','eligible')", [day, mid, d / 10, (10 - d) / 10, 0.])
                save_state(con, mid)
        cfg = {"confirmed": True, "decision_revision": "fixture-v1", "purpose": "synthetic",
            "dictionary_measurement_id": "lm", "finbert_measurement_id": "fb", "baseline_features": [],
            "target": "r_1", "lambda_grid": [.1, 1.], "train_end": "2015-12-31", "validation_end": "2017-12-31",
            "fit_intercept": True, "scale": True, "refit": True, "boundary_policy": "purge_equal"}
        context = lambda name: ExecutionContext(name, root / name, Event(), lambda _: None)
        first = entrenar_ridge(db, "lm", context("first"), config=cfg)
        assert set(first["variants"]) == {"reference", "reference_lm", "reference_finbert"}
        assert len(first["keys"]["test"]) == 3
        assert first["variants"]["reference"]["lambda"] == .1
        sign = lambda value: (value > 0) - (value < 0)
        reference_predictions = first["variants"]["reference"]["predictions"]
        expected_hits = sum(sign(p["prediction"]) == sign(p["actual"]) for p in reference_predictions)
        direction = first["variants"]["reference"]["directional_accuracy_test"]
        assert direction["n"] == len(first["keys"]["test"]) and direction["hits"] == expected_hits
        assert 0. <= direction["accuracy"] <= 1.
        long_cfg = {**cfg, "target": "r_20"}
        long_full = entrenar_ridge(db, "lm", context("long-full"), config=long_cfg)
        with closing(duckdb.connect(str(db))) as con:
            # V22: solo cambia test, tanto objetivos como texto; se actualiza el snapshot.
            con.execute("UPDATE panel SET r_1=1000 WHERE entry_session>?", [days[5]])
            con.execute("UPDATE aggregates SET positive_indicator=1000 WHERE entry_session>?", [days[5]])
            con.execute("UPDATE panel SET r_20=NULL WHERE entry_session=?", [days[6]])
            for mid in ("lm", "fb"):
                con.execute("UPDATE scientific_panels SET data_sha256=? WHERE measurement_id=?", [_huella_panel(con, mid), mid])
        second = entrenar_ridge(db, "lm", context("second"), config=cfg)
        for name in first["variants"]:
            for field in ("lambda", "selection_model", "model", "validation_losses"):
                assert first["variants"][name][field] == second["variants"][name][field]
        long_missing = entrenar_ridge(db, "lm", context("long-missing"), config=long_cfg)
        assert long_full["purged_dates"] == long_missing["purged_dates"] == [[], ["2017-12-29"]]
        assert len(long_missing["keys"]["test"]) == len(long_full["keys"]["test"]) - 1
        for name in long_full["variants"]:
            for field in ("lambda", "selection_model", "model", "validation_losses"):
                assert long_missing["variants"][name][field] == long_full["variants"][name][field]
        with closing(duckdb.connect(str(db))) as con:
            for mid in ("lm", "fb"):
                save_state(con, mid, purpose="study")
        study = {**cfg, "purpose": "study", "baseline_features": ["news_count"],
                 "lambda_grid": [.01, .1, 1., 10., 100.], "panel_decision_revision": "fixture-panel"}
        assert entrenar_ridge(db, "lm", context("study"), config=study)["status"] == "complete"
        def blocked(label, **changes):
            try:
                entrenar_ridge(db, "lm", context(label), config={**study, **changes})
            except StageError as error:
                assert error.code == "E_CONFIG_PENDING" and "D11" in str(error), str(error)
            else:
                raise AssertionError(f"D11 aceptó {label}")
        blocked("objetivo largo", target="r_20")
        blocked("corte entrenamiento", train_end="2015-12-30")
        blocked("corte validación", validation_end="2017-12-28")
        blocked("referencia sin news_count", baseline_features=[])
        blocked("referencia sin intercepto", fit_intercept=False)
        blocked("escalado desactivado", scale=False)
        blocked("reajuste desactivado", refit=False)
        blocked("revisión de panel ajena", panel_decision_revision="otro-panel")
        for field, value in (("start", "2009-12-31"), ("end", "2020-01-02")):
            with closing(duckdb.connect(str(db))) as con:
                for mid in ("lm", "fb"):
                    save_state(con, mid, purpose="study", **{field: value})
            blocked(f"periodo {field}")
        with closing(duckdb.connect(str(db))) as con:
            save_state(con, "lm", purpose="study")
            save_state(con, "fb", purpose="study", measurement_id="lm")
        blocked("medición ajena")
        with closing(duckdb.connect(str(db))) as con:
            con.execute("INSERT INTO panel VALUES ('p','a','2020-01-02','fb','2020-01-02',NULL,0.1,NULL,NULL)")
            save_state(con, "fb", purpose="study")
        blocked("fila fuera de periodo")
        with closing(duckdb.connect(str(db))) as con:
            con.execute("UPDATE sessions SET close_at=open_at")
            try:
                _estado_panel(con, "lm")
            except StageError as error:
                assert error.code == "E_REVISION_STALE"
            else:
                raise AssertionError("Modificar el calendario no invalidó el panel")
    return 0




SENTIMENT_LABELS = ("positive", "negative", "neutral")


def metricas_sentimiento(reference, predicted) -> dict:
    """Tres clases fijas; sin observaciones no hay estimación de desempeño."""
    reference, predicted = list(reference), list(predicted)
    if len(reference) != len(predicted):
        raise ValueError("Referencia y predicción deben tener la misma longitud.")
    matrix = [[0] * 3 for _ in SENTIMENT_LABELS]
    for actual, prediction in zip(reference, predicted):
        if actual not in SENTIMENT_LABELS or prediction not in SENTIMENT_LABELS:
            raise ValueError("Etiqueta de sentimiento inválida.")
        matrix[SENTIMENT_LABELS.index(actual)][SENTIMENT_LABELS.index(prediction)] += 1
    support = [sum(row) for row in matrix]
    f1 = []
    for i in range(3):
        denominator = support[i] + sum(row[i] for row in matrix)
        f1.append(2 * matrix[i][i] / denominator if denominator else 0.0)
    n = len(reference)
    return {"labels": list(SENTIMENT_LABELS), "confusion_matrix": matrix,
            "matrix_axes": "rows_reference_columns_prediction", "n": n,
            "support": dict(zip(SENTIMENT_LABELS, support)),
            "f1_by_class": dict(zip(SENTIMENT_LABELS, f1)) if n else None,
            "macro_f1": sum(f1) / 3 if n else None,
            "accuracy": sum(matrix[i][i] for i in range(3)) / n if n else None,
            "zero_division": 0,
            "absent_reference_classes": [label for label, count in zip(SENTIMENT_LABELS, support) if not count]}


def _probabilidades_finbert(values, id2label) -> dict:
    import math
    labels = {int(k): str(v).lower() for k, v in id2label.items()}
    if set(labels) != set(range(3)) or set(labels.values()) != set(SENTIMENT_LABELS) or len(values) != 3:
        raise ValueError("FinBERT requiere exactamente positive, negative y neutral en id2label.")
    scores = {labels[i]: float(value) for i, value in enumerate(values)}
    if any(not math.isfinite(value) or not 0 <= value <= 1 for value in scores.values()) or abs(sum(scores.values()) - 1) > .00001:
        raise ValueError("Probabilidades FinBERT inválidas.")
    return scores


def _identidad_poblacion(connection) -> str:
    """Huella de datos/identidad, estable al añadir mediciones o anotaciones."""
    digest = hashlib.sha256()
    for query in ("SELECT * FROM dataset_revision ORDER BY revision_id",
                  "SELECT * FROM news ORDER BY news_id",
                  "SELECT * FROM assignments ORDER BY news_id, company_id",
                  "SELECT * FROM companies ORDER BY company_id"):
        cursor = connection.execute(query)
        while rows := cursor.fetchmany(2000):
            for row in rows:
                digest.update(json_bytes([str(value) if value is not None else None for value in row]))
                digest.update(b"\n")
    return digest.hexdigest()


@contextmanager
def _informe_cambio_cientifico(name: str, result: dict, ctx: ExecutionContext):
    """Prepara el informe y solo lo publica después del commit del llamador."""
    ctx.output_dir.mkdir(parents=True, exist_ok=True)
    output = ctx.output_dir / name
    pending = output.with_name(f".{output.name}.pending")
    check_cancelled(ctx)
    report = {**result, "run_id": ctx.run_id, "code_sha256": _hash_archivo(Path(__file__))}
    with pending.open("xb"):
        pass
    try:
        if output.exists():
            raise FileExistsError(output)
        digest = write_json(pending, report)
        saved = {**report, "report_path": str(output), "report_sha256": digest}
        yield saved
    except BaseException:
        pending.unlink(missing_ok=True)
        raise
    try:
        if output.exists():
            raise FileExistsError(output)
        pending.replace(output)
    except OSError as error:
        saved["report_path"] = str(pending)
        saved["report_warning"] = f"El cambio se confirmó en DuckDB. El informe quedó en la ruta provisional: {error}"


def _guardar_evaluacion(db_path: Path, name: str, result: dict, ctx: ExecutionContext, *, expected_stamp=None) -> dict:
    ctx.output_dir.mkdir(parents=True, exist_ok=True)
    output = ctx.output_dir / name
    if output.exists():
        raise FileExistsError(output)
    check_cancelled(ctx)
    stamp = expected_stamp or fingerprint(db_path)
    check_unchanged(db_path, stamp)
    result = {**result, "run_id": ctx.run_id, "source": {"path": str(db_path), "sha256": hash_file(db_path, ctx)},
              "code_sha256": _hash_archivo(Path(__file__))}
    check_unchanged(db_path, stamp)
    digest = write_json(output, result)
    return {**result, "report_path": str(output), "report_sha256": digest}


def evaluar_mediciones(db_path: Path, measurement_ids, ctx: ExecutionContext) -> dict:
    """Diagnóstico sin etiquetas de verdad; el desacuerdo no mide precisión."""
    import duckdb
    db_path = Path(db_path).resolve(strict=True)
    stamp = fingerprint(db_path)
    results, comparisons = [], []
    with closing(duckdb.connect(str(db_path), read_only=True)) as con:
        ids = list(measurement_ids) if measurement_ids is not None else [r[0] for r in con.execute("SELECT measurement_id FROM measurements ORDER BY measurement_id").fetchall()]
        if not ids or len(set(ids)) != len(ids):
            raise ValueError("Indica mediciones distintas y existentes.")
        population = _identidad_poblacion(con)
        coverage = cobertura_finbert(con)
        for mid in ids:
            check_cancelled(ctx)
            measurement = con.execute("SELECT system,model_revision,tokenizer_revision,rules_json,code_sha256 FROM measurements WHERE measurement_id=?", [mid]).fetchone()
            if not measurement:
                raise ValueError("Medición inexistente: " + mid)
            rules = json.loads(measurement[3] or "{}")
            total, invalid, orphan, truncated = con.execute(f"""
                SELECT count(*), count(*) FILTER (WHERE ({_SQL_PUNTUACION_INVALIDA}) OR (token_count > 0) IS NOT TRUE),
                    count(*) FILTER (WHERE news_id NOT IN (SELECT news_id FROM news)),
                    count(*) FILTER (WHERE truncated)
                FROM sentiment_titles WHERE measurement_id=?""", [mid]).fetchone()
            eligible_scored = con.execute("""SELECT count(*) FROM sentiment_titles t JOIN news n USING(news_id)
                WHERE t.measurement_id=? AND trim(coalesce(n.title_clean,n.title_original,''))<>''""", [mid]).fetchone()[0]
            labels = dict(con.execute("SELECT label,count(*) FROM sentiment_titles WHERE measurement_id=? GROUP BY label", [mid]).fetchall())
            language = dict(con.execute("SELECT language_signal,count(*) FROM sentiment_titles WHERE measurement_id=? GROUP BY 1", [mid]).fetchall())
            unscored_titles = _no_puntuables(con, mid)
            projection_errors = _errores_proyeccion(con, mid, measurement[0]) + _errores_no_puntuables(con, mid)
            unexplained = max(0, coverage["news_eligible"] - eligible_scored - unscored_titles)
            if measurement[0] == "finbert" and rules.get("unscored_title_policy") == "zero_content_tokens_v1":
                projection_errors += unexplained
            results.append({"measurement_id": mid, "system": measurement[0], "model_revision": measurement[1],
                            "tokenizer_revision": measurement[2], "rules": rules, "code_sha256": measurement[4],
                            "scale": "lexical_frequency" if measurement[0] == "loughran_mcdonald" else "class_probability",
                            "scored_titles": total, "unscored_eligible_titles": coverage["news_eligible"] - eligible_scored,
                            "unscored_titles": unscored_titles,
                            "unexplained_eligible_titles": unexplained,
                            "invalid_rows": invalid + orphan, "projection_errors": projection_errors,
                            "labels": labels, "language_signals": language, "truncated_titles": truncated})
        for i, left in enumerate(ids):
            for right in ids[i + 1:]:
                cells = con.execute("""SELECT l.label,r.label,count(*) FROM sentiment_titles l
                    JOIN sentiment_titles r ON l.news_id=r.news_id WHERE l.measurement_id=? AND r.measurement_id=?
                    GROUP BY 1,2 ORDER BY 1,2""", [left, right]).fetchall()
                common = sum(count for _, _, count in cells)
                disagreements = sum(count for a, b, count in cells if a != b)
                comparisons.append({"left": left, "right": right, "common_titles": common,
                                    "disagreements": disagreements, "disagreement_rate": disagreements / common if common else None,
                                    "label_cross_counts": [{"left": a, "right": b, "n": n} for a, b, n in cells],
                                    "interpretation": "agreement_not_accuracy"})
    check_unchanged(db_path, stamp)
    return _guardar_evaluacion(db_path, "evaluacion_mediciones.json", {
        "status": "blocked" if any(r["invalid_rows"] or r["projection_errors"] for r in results) else "complete",
        "population_sha256": population, "coverage": coverage, "measurements": results, "comparisons": comparisons,
        "reference_evaluation": "not_measured", "predictive_performance": None,
        "limitations": ["Sin referencias no se estima macro F1 ni precisión.",
                        "Los indicios de idioma no son un detector validado.",
                        "El sentimiento del titular se proyecta a empresas; no es específico de cada empresa."]}, ctx, expected_stamp=stamp)


def preparar_anotacion(db_path: Path, protocol_revision: str, phase: str, limit: int,
                      seed: int, ctx: ExecutionContext) -> ArtifactRef:
    """Tanda opcional ciega con muestreo hash, sin precios ni predicciones."""
    import duckdb
    if not protocol_revision.strip() or phase not in ("pilot", "evaluation") or limit < 1:
        raise ValueError("Protocolo, fase y tamaño de tanda inválidos.")
    db_path = _exigir_copia_trabajo(db_path)
    source_hash = hash_file(db_path, ctx)
    ctx.output_dir.mkdir(parents=True, exist_ok=True)
    target = ctx.output_dir / "tanda_anotacion"
    if target.exists():
        raise FileExistsError(target)
    with closing(duckdb.connect(str(db_path))) as con:
        population = _identidad_poblacion(con)
        con.execute("""CREATE TABLE IF NOT EXISTS annotation_batch_items (
            batch_id VARCHAR NOT NULL, item_id VARCHAR NOT NULL, news_id VARCHAR NOT NULL,
            company_id VARCHAR NOT NULL, phase VARCHAR NOT NULL, protocol_revision VARCHAR NOT NULL,
            PRIMARY KEY(batch_id,item_id))""")
        # Orden reproducible en disco; no descargar todos los titulares a RAM.
        rows = con.execute("""SELECT n.news_id,a.company_id,c.name,coalesce(n.title_clean,n.title_original)
            FROM news n JOIN assignments a USING(news_id) JOIN companies c USING(company_id)
            WHERE a.validity_status='accepted' AND trim(coalesce(n.title_clean,n.title_original,''))<>''
            AND regexp_matches(coalesce(n.title_clean,n.title_original), '[A-Za-z]')
            AND NOT EXISTS (SELECT 1 FROM annotation_batch_items bi WHERE bi.news_id=n.news_id AND bi.phase<>?)
            AND NOT EXISTS (SELECT 1 FROM annotations an WHERE an.news_id=n.news_id AND an.is_pilot IS DISTINCT FROM ?)
            ORDER BY sha256(? || n.news_id || ':' || a.company_id),n.news_id,a.company_id LIMIT ?""", [phase, phase == "pilot", str(seed), limit]).fetchall()
    if not rows:
        raise ValueError("No hay ítems elegibles para la tanda.")
    batch_id = uuid4().hex
    fields = ["batch_id", "item_id", "news_id", "company_id", "company", "title", "protocol_revision", "label", "comment"]
    items = [{"item_id": sha256(json_bytes([batch_id, nid, cid])), "news_id": nid, "company_id": cid}
             for nid, cid, _, _ in rows]
    with TemporaryDirectory(dir=ctx.output_dir) as temporary:
        stage = Path(temporary) / "batch"
        stage.mkdir()
        template = stage / "plantilla.csv"
        with template.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            for item, (_, _, company, title) in zip(items, rows):
                writer.writerow({**item, "batch_id": batch_id, "company": company, "title": title,
                                 "protocol_revision": protocol_revision, "label": "", "comment": ""})
        report = {"schema_version": 1, "batch_id": batch_id, "protocol_revision": protocol_revision,
                  "phase": phase, "population_sha256": population, "items": items,
                  "sampling": {"method": "hash_bottom_k_assignment_v1", "seed": seed, "requested": limit, "n": len(items)},
                  "source": {"path": str(db_path), "sha256": source_hash},
                  "template": {"path": str((target / template.name).resolve()), "sha256": _hash_archivo(template)},
                  "labels": list(SENTIMENT_LABELS), "producer_run_id": ctx.run_id}
        digest = write_json(stage / "manifest.json", report)
        check_cancelled(ctx)
        # Reserva persistente incluso sin importar etiquetas: un piloto visto
        # nunca vuelve a la evaluación de esta copia de trabajo.
        with closing(duckdb.connect(str(db_path))) as con:
            con.execute("BEGIN TRANSACTION")
            try:
                if _identidad_poblacion(con) != population:
                    raise ValueError("La población cambió al preparar la tanda.")
                for item in items:
                    if con.execute("SELECT 1 FROM annotation_batch_items WHERE news_id=? AND phase<>?", [item["news_id"], phase]).fetchone():
                        raise ValueError("Otro proceso reservó el ítem para una fase distinta.")
                con.executemany("INSERT INTO annotation_batch_items VALUES (?,?,?,?,?,?)",
                                [[batch_id, item["item_id"], item["news_id"], item["company_id"], phase, protocol_revision] for item in items])
                check_cancelled(ctx)
                stage.rename(target)
                con.execute("COMMIT")
            except BaseException:
                con.execute("ROLLBACK")
                # Si se interrumpe entre publicación y commit, la tanda no es
                # importable: _verificar_tanda exige la reserva confirmada.
                raise
    return ArtifactRef(target / "manifest.json", digest, 1, ctx.run_id, "complete")


def _verificar_tanda(connection, batch_ref: ArtifactRef) -> dict:
    if batch_ref.status != "complete" or batch_ref.schema_version != 1 or _hash_archivo(batch_ref.path) != batch_ref.sha256:
        raise ValueError("Tanda incompleta o huella alterada.")
    batch = json.loads(batch_ref.path.read_bytes())
    if batch.get("schema_version") != 1 or batch.get("producer_run_id") != batch_ref.producer_run_id:
        raise ValueError("Procedencia de tanda incompatible.")
    if batch.get("phase") not in ("pilot", "evaluation") or batch.get("labels") != list(SENTIMENT_LABELS):
        raise ValueError("Fase o clases de tanda inválidas.")
    if _identidad_poblacion(connection) != batch["population_sha256"]:
        raise ValueError("La tanda pertenece a otra revisión o población.")
    reserved = connection.execute("SELECT item_id,news_id,company_id,phase,protocol_revision FROM annotation_batch_items WHERE batch_id=? ORDER BY item_id", [batch["batch_id"]]).fetchall()
    expected = sorted((i["item_id"], i["news_id"], i["company_id"], batch["phase"], batch["protocol_revision"]) for i in batch["items"])
    if reserved != expected or not expected:
        raise ValueError("La reserva de la tanda es inexistente o incompatible.")
    template = batch["template"]
    if _hash_archivo(Path(template["path"])) != template["sha256"]:
        raise ValueError("La plantilla de la tanda fue alterada.")
    return batch


def abrir_tanda(path: Path) -> ArtifactRef:
    """Referencia al manifiesto seleccionado; la importación verifica su contenido."""
    path = Path(path).resolve(strict=True)
    batch = json.loads(path.read_bytes())
    return ArtifactRef(path, _hash_archivo(path), batch["schema_version"], batch["producer_run_id"], "complete")


def importar_anotaciones(db_path: Path, batch_ref: ArtifactRef, csv_path: Path,
                        evaluator_id: str, ctx: ExecutionContext) -> dict:
    """Valida toda la tanda antes de insertar; nunca sobrescribe etiquetas."""
    import duckdb
    if not evaluator_id.strip():
        raise ValueError("Identificador de evaluador vacío.")
    db_path = _exigir_copia_trabajo(db_path)
    csv_path = Path(csv_path).resolve(strict=True)
    stamp = fingerprint(csv_path)
    digest = hash_file(csv_path, ctx)
    if (ctx.output_dir / "importacion_referencias.json").exists():
        raise FileExistsError(ctx.output_dir / "importacion_referencias.json")
    with closing(duckdb.connect(str(db_path))) as con:
        batch = _verificar_tanda(con, batch_ref)
        index = {item["item_id"]: item for item in batch["items"]}
        seen, values = set(), []
        with csv_path.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream, strict=True)
            required = {"batch_id", "item_id", "news_id", "company_id", "protocol_revision", "label"}
            if not required.issubset(reader.fieldnames or ()) or len(set(reader.fieldnames)) != len(reader.fieldnames):
                raise ValueError("Cabeceras de anotación inválidas.")
            for row in reader:
                check_cancelled(ctx)
                item = index.get(row["item_id"])
                if (not item or row["item_id"] in seen or row["batch_id"] != batch["batch_id"] or
                        row["protocol_revision"] != batch["protocol_revision"] or
                        any(row[k] != item[k] for k in ("news_id", "company_id")) or None in row):
                    raise ValueError("Ítem ajeno, repetido o incompatible con la tanda.")
                seen.add(row["item_id"])
                label = row["label"].strip()
                if not label:
                    continue
                if label not in SENTIMENT_LABELS:
                    raise ValueError("Etiqueta de referencia inválida.")
                values.append([batch["protocol_revision"], batch["batch_id"], item["news_id"], item["company_id"],
                               evaluator_id, label, batch["phase"] == "pilot", row.get("comment", "")])
        check_unchanged(csv_path, stamp)
        con.execute("BEGIN TRANSACTION")
        try:
            for value in values:
                existing = con.execute("SELECT 1 FROM annotations WHERE protocol_revision=? AND round_id=? AND news_id=? AND company_id=? AND evaluator_id=?", value[:5]).fetchone()
                if existing:
                    raise ValueError("Ya existe una anotación de ese evaluador para el ítem.")
            check_cancelled(ctx)
            if values:
                con.executemany("INSERT INTO annotations VALUES (?,?,?,?,?,?,?,?)", values)
            con.execute("COMMIT")
        except BaseException:
            con.execute("ROLLBACK")
            raise
    return _guardar_evaluacion(db_path, "importacion_referencias.json", {
        "status": "complete", "batch_id": batch["batch_id"], "imported": len(values),
        "omitted": len(index) - len(values), "evaluator_id": evaluator_id, "input_sha256": digest,
        "input_path": str(csv_path), "batch_ref": {**asdict(batch_ref), "path": str(batch_ref.path)},
        "population_sha256": batch["population_sha256"], "phase": batch["phase"]}, ctx)


def evaluar_anotaciones(db_path: Path, batch_ref: ArtifactRef, evaluators,
                       measurement_ids, ctx: ExecutionContext) -> dict:
    """Evaluación opcional contra referencias; nunca sustituye por predicciones."""
    import duckdb
    if len(evaluators) != 2 or len(set(evaluators)) != 2 or any(not e.strip() for e in evaluators):
        raise ValueError("Se requieren dos evaluadores distintos explícitos.")
    ids = list(measurement_ids)
    if not ids or len(set(ids)) != len(ids):
        raise ValueError("Indica mediciones distintas.")
    db_path = Path(db_path).resolve(strict=True)
    stamp = fingerprint(db_path)
    blockers, original_a, original_b, truth = [], [], [], {}
    integrity = evaluar_mediciones(db_path, ids, replace(ctx, output_dir=ctx.output_dir / "integridad"))
    if integrity["status"] != "complete":
        blockers.append("La integridad de las mediciones o sus proyecciones es inválida.")
    measurements, annotation_rows, adjudication_rows = {}, [], []
    with closing(duckdb.connect(str(db_path), read_only=True)) as con:
        batch = _verificar_tanda(con, batch_ref)
        if batch["phase"] != "evaluation":
            blockers.append("La tanda es piloto.")
        for item in batch["items"]:
            check_cancelled(ctx)
            key = (item["news_id"], item["company_id"])
            rows = con.execute("SELECT evaluator_id,label,is_pilot,comment FROM annotations WHERE protocol_revision=? AND round_id=? AND news_id=? AND company_id=? ORDER BY evaluator_id",
                               [batch["protocol_revision"], batch["batch_id"], *key]).fetchall()
            annotations = {r[0]: r[1] for r in rows if r[0] in evaluators and not r[2] and r[1] in SENTIMENT_LABELS}
            annotation_rows.append([*key, rows])
            if any(e not in annotations for e in evaluators):
                blockers.append("Faltan dos etiquetas válidas en " + item["item_id"])
                continue
            a, b = (annotations[e] for e in evaluators)
            original_a.append(a)
            original_b.append(b)
            adjudication = con.execute("SELECT final_label,reason FROM adjudications WHERE protocol_revision=? AND round_id=? AND news_id=? AND company_id=?",
                                       [batch["protocol_revision"], batch["batch_id"], *key]).fetchone()
            adjudication_rows.append([*key, adjudication])
            if adjudication:
                if adjudication[0] not in SENTIMENT_LABELS or not (adjudication[1] or "").strip():
                    blockers.append("Adjudicación inválida en " + item["item_id"])
                    continue
                truth[key] = adjudication[0]
            elif a == b:
                truth[key] = a
            else:
                blockers.append("Desacuerdo sin adjudicar en " + item["item_id"])
        for mid in ids:
            meta = con.execute("SELECT * FROM measurements WHERE measurement_id=?", [mid]).fetchone()
            if meta is None:
                raise ValueError("Medición inexistente: " + mid)
            predictions = {}
            for item in batch["items"]:
                key = (item["news_id"], item["company_id"])
                row = con.execute("SELECT label,status FROM sentiment WHERE measurement_id=? AND news_id=? AND company_id=?", [mid, *key]).fetchone()
                if not row or row[0] not in SENTIMENT_LABELS or row[1] not in ("ok", "scored"):
                    blockers.append("Predicción ausente o inválida para " + mid + ":" + item["item_id"])
                else:
                    predictions[key] = row[0]
            measurements[mid] = {"metadata": meta, "predictions": predictions}
    metrics = None
    if not blockers:
        keys = [(item["news_id"], item["company_id"]) for item in batch["items"]]
        metrics = {mid: metricas_sentimiento([truth[k] for k in keys], [data["predictions"][k] for k in keys])
                   for mid, data in measurements.items()}
    agreement = metricas_sentimiento(original_a, original_b)
    check_unchanged(db_path, stamp)
    return _guardar_evaluacion(db_path, "evaluacion_referencia.json", {
        "status": "blocked" if blockers else "complete", "blockers": blockers, "metrics": metrics,
        "integrity_report": {"path": integrity["report_path"], "sha256": integrity["report_sha256"]},
        "batch_ref": {**asdict(batch_ref), "path": str(batch_ref.path)}, "phase": batch["phase"],
        "population_sha256": batch["population_sha256"], "protocol_revision": batch["protocol_revision"],
        "evaluators": list(evaluators), "items": batch["items"],
        "agreement": {"measure": "observed_agreement", "observed": agreement["accuracy"],
                      "n": len(original_a), "matrix": agreement["confusion_matrix"]},
        "annotation_sha256": sha256(json_bytes(annotation_rows)), "adjudication_sha256": sha256(json_bytes(adjudication_rows)),
        "measurements": {mid: {"metadata": data["metadata"], "prediction_sha256": sha256(json_bytes(sorted(data["predictions"].items())))}
                         for mid, data in measurements.items()},
        "missing_policy": "block_all_final_metrics", "unit": "news_company_assignment",
        "limitations": ["Muestreo por asignación: no acredita representatividad por clase/fuente/periodo.",
                        "Pocos ítems o clases sin soporte limitan precisión."]}, ctx)


def registrar_anotacion(db_path: Path, protocol_revision: str, round_id: str,
                        news_id: str, company_id: str, evaluator_id: str,
                        label: str, ctx: ExecutionContext) -> dict:
    import duckdb
    db_path = _exigir_copia_trabajo(db_path)
    with closing(duckdb.connect(str(db_path))) as connection:
        _validar_referencia_manual(connection, protocol_revision, round_id, news_id, company_id, label)
        if not evaluator_id.strip():
            raise ValueError("Evaluador vacío.")
        check_cancelled(ctx)
        connection.execute(
            "INSERT INTO annotations VALUES (?,?,?,?,?,?,?,?)",
            [protocol_revision, round_id, news_id, company_id, evaluator_id, label,
             False, None])
        connection.execute("CHECKPOINT")
    return {"status": "registered"}


def _validar_referencia_manual(connection, protocol_revision, round_id, news_id, company_id, label):
    if not protocol_revision.strip() or not round_id.strip() or label not in SENTIMENT_LABELS:
        raise ValueError("Protocolo, ronda o etiqueta de referencia inválidos.")
    if not connection.execute("SELECT 1 FROM assignments a JOIN news n USING(news_id) WHERE a.news_id=? AND a.company_id=? AND a.validity_status='accepted' AND trim(coalesce(n.title_clean,n.title_original,''))<>''", [news_id, company_id]).fetchone():
        raise ValueError("La referencia no corresponde a una asignación aceptada con titular.")


def _exigir_copia_trabajo(db_path: Path) -> Path:
    """Rechaza escribir directamente sobre la revisión DuckDB publicada.

    Las etapas científicas trabajan siempre sobre una copia (T122). El registro
    SQLite se consulta sin verificar la huella para que una base ya corrupta no
    pueda eludir la protección.
    """
    db_path = Path(db_path).resolve(strict=True)
    registries = {DEFAULT_WORK_ROOT.resolve() / "publicacion.sqlite",
                  db_path.parent.parent.parent / "publicacion.sqlite"}
    for registry in registries:
        if not registry.is_file():
            continue
        try:
            with closing(sqlite3.connect(registry.as_uri() + "?mode=ro", uri=True)) as connection:
                paths = connection.execute("SELECT revision_id,path FROM revisions").fetchall()
        except sqlite3.Error as error:
            raise ValueError("No se pudo comprobar la inmutabilidad de la base publicada.") from error
        if any(db_path in ((Path(stored) / "datos.duckdb").resolve(),
                           (registry.parent / "bases" / revision / "datos.duckdb").resolve())
               for revision, stored in paths):
            raise ValueError("La revisión publicada es inmutable: ejecuta la etapa sobre una copia de trabajo.")
    return db_path


def adjudicar(db_path: Path, protocol_revision: str, round_id: str,
              news_id: str, company_id: str, final_label: str, reason: str,
              ctx: ExecutionContext) -> dict:
    import duckdb
    db_path = _exigir_copia_trabajo(db_path)
    with closing(duckdb.connect(str(db_path))) as connection:
        _validar_referencia_manual(connection, protocol_revision, round_id, news_id, company_id, final_label)
        if not reason.strip():
            raise ValueError("La adjudicación requiere un motivo.")
        check_cancelled(ctx)
        connection.execute(
            "INSERT INTO adjudications VALUES (?,?,?,?,?,?)",
            [protocol_revision, round_id, news_id, company_id, final_label, reason])
        connection.execute("CHECKPOINT")
    return {"status": "adjudicated"}


def _verificar_aceptacion_datos() -> dict:
    """Evidencia P12 con CSV sintéticos; las coberturas incompletas son explícitas."""
    from dataclasses import replace
    from unittest.mock import patch

    evidence = {}
    def record(case, detail, complete=True):
        evidence[case] = {"status": "passed" if complete else "partial", "detail": detail}

    with TemporaryDirectory(prefix="tfm-p12-datos-") as temporary:
        root = Path(temporary)
        spec = CsvSpec("utf-8-sig", ";", '"', None, True, True, {})
        config = AuditConfig(spec, csv_confirmed=True, date_formats=("%Y-%m-%d %H:%M:%S",))
        def audit(name, payload, settings=config):
            source = root / (name + ".csv")
            source.write_bytes(payload)
            ctx = ExecutionContext(name, root / name, Event(), lambda _: None)
            result = auditar_noticias(source, ctx.output_dir, 42, config=settings, ctx=ctx)
            files = {ref.path.name: ref for ref in result.artifacts}
            report = json.loads(files["informe_auditoria.json"].path.read_bytes()) if files else None
            return result, report, files

        payload = (b"title;ticker;date\n;NA;not-a-date\n ;0007;2020-01-02 12:00:00\n"
                   b"third;A;2020-01-02 12:00:00\nfourth;A;2020-01-03 12:00:00\nfifth;A;2020-01-04 12:00:00\n"
                   b"sixth;A;2020-01-05 12:00:00\nseventh;A;2020-01-06 12:00:00")
        result, report, files = audit("seven", payload)
        assert result.status == Status.SUCCEEDED
        assert report["counts"]["records_parsed"] == 7
        assert report["issues"]["TITLE_MISSING"]["numerator"] == 2
        assert report["issues"]["DATE_INVALID"]["numerator"] == 1
        assert report["counts"]["records_rejected"] == 0
        with closing(sqlite3.connect(files["audit.sqlite"].path)) as db:
            assert db.execute("SELECT count(DISTINCT source_row_id),count(*) FROM issues WHERE code IN ('TITLE_MISSING','DATE_INVALID')").fetchone() == (2, 3)
        record("V01", "Siete parsed/cero rechazadas; dos TITLE_MISSING y una DATE_INVALID en dos filas: tres incidencias de esos códigos.")

        duplicate = ("title;ticker;source\n" + "".join(f"headline{i};A;wire\n" for i in range(1, 7))
                     + "headline1;A;wire").encode()
        snapshots = []
        for size in (2, 3, 10):
            result, report, products = audit(f"duplicate-{size}", duplicate, replace(config, batch_size=size))
            assert result.status == Status.SUCCEEDED and report["counts"]["records_parsed"] == 7
            assert report["issues"]["ROW_EXACT_DUPLICATE"]["numerator"] == 1
            with closing(sqlite3.connect(products["audit.sqlite"].path)) as db:
                rows = db.execute("SELECT ordinal,representative,fields FROM audit_rows ORDER BY ordinal").fetchall()
            assert rows[-1][1] == 1 and all(row[1] is None for row in rows[:-1])
            snapshots.append((rows, report["breakdowns"], products["muestra_aleatoria.csv"].path.read_bytes(),
                              products["muestra_incidencias.csv"].path.read_bytes()))
        assert snapshots[0] == snapshots[1] == snapshots[2]
        record("V02", "Siete filas/una duplicada; representante 1, grupos y ambas muestras idénticos con lotes 2,3,10.")

        source = root / "quoted.csv"
        source.write_bytes(b'title;ticker\n"Comma, and ""quote""\nsecond line";0007\nlast;NA')
        ctx = ExecutionContext("reader", root / "reader", Event(), lambda _: None)
        rows = list(iter_csv_records(source, spec, ctx))
        assert rows == [CsvRecord(1, 2, 3, ('Comma, and "quote"\nsecond line', "0007"), 2),
                        CsvRecord(2, 4, 4, ("last", "NA"), 2)]
        record("V03", "Coma, comillas escapadas y salto incrustado conservados en un registro; líneas físicas exactas.")
        _, report, _ = audit("extra", b"title;ticker\na;A\nb;B;extra\nc;C")
        assert {key: report["counts"][key] for key in ("records_delimited", "records_parsed", "records_rejected")} == {
            "records_delimited": 3, "records_parsed": 2, "records_rejected": 1}
        assert report["issues"]["COLUMN_COUNT_INVALID"]["numerator"] == 1
        record("V04", "Campo extra: tres delimitadas, dos interpretadas, un rechazo COLUMN_COUNT_INVALID.")
        result, report, _ = audit("unclosed", b'title;ticker\na;A\n"open;B')
        assert result.status == Status.FAILED and not report["audit_complete"] and report["input_state"] == "incomplete"
        assert report["counts"]["records_parsed"] == 1
        blocked = cargar_datos_validados(root / "unclosed" / "manifest.json", root / "no-normalization",
                                        ExecutionContext("unclosed-load", root / "unclosed-load", Event(), lambda _: None), work_root=root / "publication")
        assert blocked.status == Status.FAILED and "auditoría completa" in blocked.blockers[0]
        assert not (root / "publication" / "publicacion.sqlite").exists()
        record("V05", "Comillas abiertas: informe incomplete, tramo desconocido y carga rechazada por auditoría no completa, sin publicación.")

        _, report, _ = audit("missing", b"title;ticker;date\n;NA;2020-01-01 00:00:00\nvalid;0007;2020-01-02 12:00:00")
        assert report["missingness"]["ticker"]["numerator"] == 0
        assert report["issues"]["TITLE_MISSING"]["numerator"] == 1
        assert report["issues"]["TIME_MIDNIGHT_ZONE_UNKNOWN"]["numerator"] == 1
        record("V06", "NA literal no ausente; titular vacío y medianoche sin zona producen incidencias separadas.")

        original_sha = sha256
        def collide(data):
            return "c" * 64 if data.startswith(b"[") else original_sha(data)
        with patch(f"{__name__}.sha256", side_effect=collide):
            _, report, products = audit("collision", b"title;ticker\nfirst;A\nsecond;B\nfirst;A")
        with closing(sqlite3.connect(products["audit.sqlite"].path)) as db:
            rows = db.execute("SELECT content_hash,representative FROM audit_rows ORDER BY ordinal").fetchall()
        assert len({row[0] for row in rows}) == 1 and [row[1] for row in rows] == [None, None, 1]
        assert report["issues"]["ROW_EXACT_DUPLICATE"]["numerator"] == 1
        record("V26", "Colisión de hash forzada: campos distintos no se consolidan; repetición exacta apunta a ordinal 1.")

        _, report, products = audit("plan", b"title;ticker\nfirst;A")
        reference = products["informe_auditoria.json"]
        borrador_auditoria(reference, report, {})
        plan_path = reference.path.parent.parent / "borrador_tratamientos.json"
        plan = json.loads(plan_path.read_bytes())
        assert plan["plan_sha256"] == sha256(json_bytes({k: v for k, v in plan.items() if k != "plan_sha256"}))
        assert sha256(plan_path.read_bytes()) != plan["plan_sha256"]
        assert borrador_auditoria(reference, report) == {}
        plan["plan_id"] = "tampered"
        write_json(plan_path, plan)
        try:
            borrador_auditoria(reference, report)
        except ValueError:
            pass
        else:
            raise AssertionError("Un plan manipulado conservó validez")
        record("V32", "Huella del payload sin plan_sha256 verificada; distinta de huella del fichero; manipulación rechazada.")

        for name, data, state in (("empty", b"", "empty_file"), ("header", b"title;ticker\n", "header_only"),
                                  ("rejected", b"title;ticker\nshort", "no_parsed_rows")):
            _, report, _ = audit(name, data)
            assert report["input_state"] == state and report["counts"]["records_parsed"] == 0
            assert all(item["ratio"] is None for item in report["missingness"].values())
            assert all(item["ratio"] is None for item in report["issues"].values() if item["denominator"] == 0)
        record("V45", "Vacío/cabecera/ninguna interpretada: denominadores cero dan null; no se ejercita exclusión analítica total.", False)

        source.write_bytes(b'\xef\xbb\xbftitle;ticker\nnews;NA')
        assert list(iter_csv_records(source, spec, ctx))[0].fields == ("news", "NA")
        for data, mapping in ((b"title;title\na;b", {}), (b"title;\na;b", {}),
                              (b"a;b\nx;y", {"a": "title", "b": "title"})):
            source.write_bytes(data)
            try:
                list(iter_csv_records(source, replace(spec, column_map=mapping), ctx))
            except (StageError, ValueError):
                pass
            else:
                raise AssertionError("Se aceptó cabecera vacía/duplicada o colisión de mapeo")
        record("V46", "BOM UTF-8 aceptado; cabeceras duplicadas/vacías y colisión canónica de mapeo rechazadas.")
        _, report, products = audit("widths", b'title;ticker\n"first\nline";A\nshort\nlong;B;extra\nlast;C')
        assert report["counts"]["records_delimited"] == 4 and report["counts"]["records_parsed"] == 2
        assert report["counts"]["records_rejected"] == 2
        with closing(sqlite3.connect(products["audit.sqlite"].path)) as db:
            assert db.execute("SELECT ordinal,line_start,line_end,parsed FROM audit_rows ORDER BY ordinal").fetchall() == [
                (1, 2, 3, 1), (2, 4, 4, 0), (3, 5, 5, 0), (4, 6, 6, 1)]
        record("V47", "Multilínea, anchos corto/largo y último registro sin LF: 4=2+2 y rangos físicos verificados.")
        for name, data, settings in (("illegal", b"title;ticker\n\xff;A", config),
                                     ("oversized", b"title;ticker\n123456789;A", replace(config, csv=replace(spec, max_field_chars=8)))):
            result, report, _ = audit(name, data, settings)
            assert result.status == Status.FAILED and not report["audit_complete"] and report["parser_error"]
            blocked = cargar_datos_validados(root / name / "manifest.json", root / "no-normalization",
                                            ExecutionContext(name + "-load", root / (name + "-load"), Event(), lambda _: None), work_root=root / "publication")
            assert blocked.status == Status.FAILED and "auditoría completa" in blocked.blockers[0]
            assert not (root / "publication" / "publicacion.sqlite").exists()
        record("V48", "Bytes ilegales y campo excesivo: tramo desconocido, auditoría incompleta y carga bloqueada antes de publicación.")
        data = b"title;ticker;body\none;NA;NA\ntwo;0007;ok\nthree;;ok\nfour;   ;ok"
        _, report, products = audit("literal", data)
        assert report["missingness"]["ticker"]["numerator"] == 2 and report["missingness"]["body"]["numerator"] == 0
        with closing(sqlite3.connect(products["audit.sqlite"].path)) as db:
            assert db.execute("SELECT ticker FROM audit_rows ORDER BY ordinal").fetchall() == [("NA",), ("0007",), (None,), (None,)]
            originals = [json.loads(row[0])[1] for row in db.execute("SELECT fields FROM audit_rows ORDER BY ordinal")]
            assert originals == ["NA", "0007", "", "   "]
        _, report, _ = audit("column-policy", data, replace(config, missing_markers={"body": ("NA",)}))
        assert report["missingness"]["body"]["numerator"] == 1 and report["missingness"]["ticker"]["numerator"] == 2
        record("V49", "NA/0007 literales y vacío/espacios clasificados por columna; originales íntegros; NA ausente solo en body con política explícita.")
        assert parse_audit_date("2020-02-30", ("%Y-%m-%d",)) is None
        assert parse_audit_date("03/04/2020", ("%d/%m/%Y", "%m/%d/%Y")) is None
        assert parse_audit_date("2020-02-29", ("%Y-%m-%d",)) == (2020, "TIME_CLOCK_MISSING")
        # DST: offsets explícitos se conservan; horas locales sin zona en transición no infieren sesión.
        assert parse_audit_date("2020-03-08 02:30:00 -0500", ("%Y-%m-%d %H:%M:%S %z",)) == (2020, None)
        assert parse_audit_date("2020-11-01 01:30:00 -0400", ("%Y-%m-%d %H:%M:%S %z",)) == (2020, None)
        assert parse_audit_date("2020-11-01 01:30:00 -0500", ("%Y-%m-%d %H:%M:%S %z",)) == (2020, None)
        assert parse_audit_date("2020-03-08 02:30:00", ("%Y-%m-%d %H:%M:%S",)) == (2020, "TIME_ZONE_UNKNOWN")
        assert parse_audit_date("2020-11-01 01:30:00", ("%Y-%m-%d %H:%M:%S",)) == (2020, "TIME_ZONE_UNKNOWN")
        offset_format = ("%Y-%m-%d %H:%M:%S %z",)
        local_format = ("%Y-%m-%d %H:%M:%S",)
        assert resolved_timestamp("2020-03-08 02:30:00 -0500", offset_format) == "2020-03-08T07:30:00+00:00"
        assert resolved_timestamp("2020-11-01 01:30:00 -0400", offset_format) == "2020-11-01T05:30:00+00:00"
        assert resolved_timestamp("2020-11-01 01:30:00 -0500", offset_format) == "2020-11-01T06:30:00+00:00"
        assert resolved_timestamp("2020-03-08 02:30:00", local_format) is None
        assert resolved_timestamp("2020-11-01 01:30:00", local_format) is None
        record("V50", "Fecha imposible y día/mes ambiguo rechazados; bisiesto aceptado; offsets DST explícitos conservados y horas locales sin zona en transición marcadas sin inferir sesión.")
    return evidence


def _verificar_aceptacion_tratamientos() -> dict:
    """Pruebas P12 de tratamientos y publicación inicial, siempre en raíz aislada."""
    import duckdb
    from unittest.mock import patch

    evidence = {}
    def record(case, detail, complete=True):
        evidence[case] = {"status": "passed" if complete else "partial", "detail": detail}

    with TemporaryDirectory(prefix="tfm-p12-tratamientos-") as temporary:
        root = Path(temporary)
        context = lambda name: ExecutionContext(name, root / name, Event(), lambda _: None)
        flow = _flujo_tratamientos_sintetico(root)
        first = cargar_datos_validados(flow["manifest"], flow["normalizacion"], context("first"), work_root=root)
        assert first.status == Status.SUCCEEDED, first.blockers
        active = first.artifacts[0].path
        digest = _hash_archivo(active)
        def state():
            with closing(sqlite3.connect(root / "publicacion.sqlite")) as registry:
                return (registry.execute("SELECT * FROM pointer").fetchall(),
                        registry.execute("SELECT * FROM revisions ORDER BY revision_id").fetchall(),
                        sorted(p.name for p in (root / "bases").iterdir()))
        initial = state()
        def intact(expected=initial):
            assert state() == expected and base_duckdb_activa(root) == active and _hash_archivo(active) == digest

        with closing(duckdb.connect(str(active), read_only=True)) as db:
            counts = db.execute("SELECT (SELECT count(*) FROM source_rows),(SELECT count(*) FROM news),"
                                "(SELECT count(*) FROM news_provenance),(SELECT count(*) FROM assignments)").fetchone()
            assert counts[1] == 20 and counts[3] == 18
            assert db.execute("SELECT count(*) FROM news_provenance p LEFT JOIN news n USING(news_id) WHERE n.news_id IS NULL").fetchone()[0] == 0
        exclusions = [json.loads(line) for line in (flow["normalizacion"] / "exclusiones_analiticas.jsonl").read_bytes().splitlines()]
        assert len(exclusions) == 1 and exclusions[0]["disposition"] == "duplicate" and exclusions[0]["representative"] == 1
        record("V33", f"21 filas auditadas/20 noticias canónicas; source_rows={counts[0]}, procedencias SQL={counts[2]}; copia exacta trazada externamente con representante1, no ambas procedencias SQL.", False)
        record("V10", "Copia exacta trazada externamente y vínculos aceptados sin huérfanos; no se ejercita noticia con dos empresas.", False)

        original_flush = _vaciar
        observed = []
        def fail_flush(con, sql, buffer, ctx):
            original_flush(con, sql, buffer, ctx)
            observed.append("disk")
            raise OSError("Fallo de disco sintético después de escribir un lote en staging")
        with patch(f"{__name__}._vaciar", side_effect=fail_flush):
            failed = cargar_datos_validados(flow["manifest"], flow["normalizacion"], context("disk-failure"), work_root=root)
        assert observed and failed.status == Status.FAILED and not failed.artifacts
        intact()
        def cancel_flush(con, sql, buffer, ctx):
            original_flush(con, sql, buffer, ctx)
            observed.append("cancel")
            ctx.cancel_event.set()
            check_cancelled(ctx)
        with patch(f"{__name__}._vaciar", side_effect=cancel_flush):
            cancelled = cargar_datos_validados(flow["manifest"], flow["normalizacion"], context("cancel-writing"), work_root=root)
        assert observed[-1] == "cancel" and cancelled.status == Status.CANCELLED and not cancelled.artifacts
        intact()
        record("V11", "Fallo de disco y cancelación después de escribir lote real en staging: sin artefactos/éxito, puntero/registro/directorios/huella de base previa intactos.")

        tampered = root / "tampered-normalization"
        shutil.copytree(flow["normalizacion"], tampered)
        data = tampered / "datos_normalizados.jsonl"
        data.write_bytes(data.read_bytes() + b"\n")
        rejected = cargar_datos_validados(flow["manifest"], tampered, context("tampered-load"), work_root=root)
        assert rejected.status == Status.FAILED and not rejected.artifacts
        intact()
        record("V43", "Datos normalizados alterados tras confirmación: carga rechazada sin cambiar revisión, registro ni huella previos.")

        with closing(sqlite3.connect(root / "publicacion.sqlite", timeout=0, isolation_level=None)) as blocker:
            blocker.execute("BEGIN IMMEDIATE")
            locked = cargar_datos_validados(flow["manifest"], flow["normalizacion"], context("competing-writer"), work_root=root)
            assert locked.status == Status.FAILED and locked.blockers[0].startswith("E_DATABASE_LOCKED")
            blocker.execute("ROLLBACK")
        intact()
        record("V54", "Escritor competidor bajo BEGIN IMMEDIATE rechazado; fallo/cancelación precommit preservan revisión; no se simulan dos procesos ni recuperación tras commit.", False)

        # Reintento de la misma ejecución: no crea una segunda publicación.
        repeated = cargar_datos_validados(flow["manifest"], flow["normalizacion"], context("first"), work_root=root)
        assert repeated.status != Status.SUCCEEDED and not repeated.artifacts
        intact()
        record("V52", "Misma ejecución repetida rechazada sin duplicar registro; cancelación durante escritura conserva revisión; no se garantiza idempotencia entre identificadores de ejecución distintos.", False)

        report_ref = flow["files"]["informe_auditoria.json"]
        previous = borrador_auditoria(report_ref, flow["report"])
        revised = {code: {"action": rule["action"], "reason": rule["reason"]} for code, rule in previous.items()}
        revised["ROW_EXACT_DUPLICATE"]["reason"] += "; selección editada"
        borrador_auditoria(report_ref, flow["report"], revised, expected_rules=previous)
        error_code = None
        try:
            confirmar_plan(flow["manifest"], flow["impact"], context("stale-confirm"))
        except (ValueError, StageError) as error:
            error_code = getattr(error, "code", type(error).__name__)
        else:
            raise AssertionError("Una regla editada permitió confirmar impacto antiguo")
        stale = cargar_datos_validados(flow["manifest"], flow["normalizacion"], context("stale-load"), work_root=root)
        assert stale.status == Status.FAILED and not stale.artifacts
        intact()
        exact_code = error_code == "E_PLAN_STALE" and any(x.startswith("E_PLAN_STALE") for x in stale.blockers)
        record("V09", f"Regla editada invalida confirmación/carga; código observado confirmación={error_code}, carga={stale.blockers[0].split(':')[0]}; revisión previa intacta.", exact_code)
        record("V38", "Regla modificada tras simular/confirmar: nueva confirmación y carga antiguas rechazadas, huella activa intacta; " + f"confirmación={error_code}.", exact_code)
        record("V23", "Misma ejecución no republica; regla editada invalida descendiente; no se acredita reuso íntegro automático de todos los artefactos.", False)
        original_path = Path(json.loads(flow["manifest"].read_bytes())["effective_config"]["source_path"])
        original_bytes = original_path.read_bytes()
        try:
            original_path.write_bytes(original_bytes + b"changed")
            changed_source = cargar_datos_validados(flow["manifest"], flow["normalizacion"], context("changed-source"), work_root=root)
            assert changed_source.status == Status.FAILED and changed_source.blockers[0].startswith("E_SOURCE_CHANGED")
            intact()
        finally:
            original_path.write_bytes(original_bytes)
        record("V07", "Original cambiado detectado por SHA256 y sin publicación; helper de datos verifica decode inválido y carga bloqueada.")

        # Un segundo fixture aporta huecos, extremos y exclusiones superpuestas.
        quality = root / "quality"
        quality.mkdir()
        source = quality / "news.csv"
        source.write_bytes(b"title;ticker;date;source\n;NA;invalid;lost\nplausibly very long headline;NA;2020-01-01T12:00:00+0000;wire\n"
                           b"last;NA;2020-01-04T12:00:00+0000;wire\nlast;NA;2020-01-04T12:00:00+0000;wire")
        spec = CsvSpec("utf-8", ";", '"', None, True, True, {})
        audit_ctx = ExecutionContext("quality-audit", quality / "audit", Event(), lambda _: None)
        result = auditar_noticias(source, audit_ctx.output_dir, 42, config=AuditConfig(
            spec, csv_confirmed=True, title_max_chars=8, date_formats=("%Y-%m-%dT%H:%M:%S%z",),
            coverage_windows=(CoverageWindow("NA", "wire", "2020-01-01", "2020-01-05"),)), ctx=audit_ctx)
        assert result.status == Status.SUCCEEDED, result.blockers
        products = {ref.path.name: ref for ref in result.artifacts}
        report = json.loads(products["informe_auditoria.json"].path.read_bytes())
        assert report["issues"]["TITLE_MISSING"]["numerator"] == 1 and report["issues"]["ROW_EXACT_DUPLICATE"]["numerator"] == 1
        assert report["issues"]["TEXT_LENGTH_EXTREME"]["numerator"] == 1
        assert borrador_auditoria(products["informe_auditoria.json"], report) == {}
        for code in ("TITLE_MISSING", "ROW_EXACT_DUPLICATE", "TEXT_LENGTH_EXTREME", "COVERAGE_UNKNOWN"):
            recommendation, choices = estrategias_incidencia(code)
            assert recommendation in choices and all(scope and description for scope, description in choices.values())
        gaps = consultar_incidencias(products["audit.sqlite"], Filters(granularity="coverage", ticker="NA"), 0, 30)
        assert any(row["status"] == "unknown" and row["observed_records"] == 0 and row["interval_start"] == "2020-01-02" for row in gaps.items)
        record("V41", "Duplicado/título vacío/extremo/huecos con estrategias y alcance; borrador vacío antes de decisión; priorización visual no ejercitada.", False)
        rules = {"TITLE_MISSING": {"action": "exclude_scope", "reason": "Sin titular"},
                 "DATE_INVALID": {"action": "exclude_scope", "reason": "Fecha imposible"},
                 "ROW_EXACT_DUPLICATE": {"action": "deduplicate_exact", "reason": "Copia"},
                 "TEXT_LENGTH_EXTREME": {"action": "keep_and_flag", "reason": "Extremo plausible"},
                 "COVERAGE_UNKNOWN": {"action": "keep_and_flag", "reason": "No imputar ausencia"}}
        validated = borrador_auditoria(products["informe_auditoria.json"], report, rules)
        simulation = simular_impacto(products["audit.sqlite"], products["informe_auditoria.json"], report,
                                    context("quality-sim"), expected_rules=validated)
        assert simulation["baseline_count"] == 4 and simulation["excluded_unique_count"] == 1
        assert simulation["kept_count"] == 2 and simulation["consolidated_count"] == 1
        evaluation = [json.loads(line) for line in Path(simulation["evaluation_ref"]["path"]).read_bytes().splitlines()]
        rejected_rows = [row for row in evaluation if row["disposition"] == "excluded"]
        assert len(rejected_rows) == 1 and "decision:TITLE_MISSING" in rejected_rows[0]["exclusion_reasons"]
        assert "decision:DATE_INVALID" in rejected_rows[0]["exclusion_reasons"]
        record("V08", "Dos reglas TITLE_MISSING/DATE_INVALID excluyen la misma fila: una excluida única, dos razones conservadas.")
        lost = [group for group in simulation["by_company_source_period"] if group["source"] == "lost"]
        assert len(lost) == 1 and lost[0]["unique_count"] == lost[0]["excluded_count"] == 1 and lost[0]["exclusion_rate"] == 1
        record("V51", "Antes de confirmar: estrato fuente lost visible con denominador1, exclusión1/tasa1; periodo desconocido explícito, no pérdida en intervalo conocido.", False)
        assert any(row["disposition"] == "accepted" and "TEXT_LENGTH_EXTREME" in row["flags"] for row in evaluation)
        assert len(evaluation) == 4
        record("V44", "Hueco unknown sin filas visible; extremo plausible marcado y aceptado; cuatro filas auditadas/evaluadas, sin imputar ni eliminar automáticamente.")
        effects = simulation.get("coverage_effects_ref")
        if effects:
            with Path(effects["path"]).open(encoding="utf-8", newline="") as stream:
                interval_effects = list(csv.DictReader(stream))
            assert interval_effects and all(row["status_before"] == row["status_after"] == "unknown" for row in interval_effects)
            assert any(row["observed_before"] == "0" and row["accepted_after"] == "0" for row in interval_effects)
        record("V56", "Intervalo vacío unknown y efecto por intervalo con denominadores/cero filas; cuatro evaluadas sin imputación.", bool(effects))
        normalized = normalizar_auditoria(audit_ctx.output_dir / "manifest.json", root / "quality-sim" / "impacto_tratamientos.json", context("quality-norm"))
        rejected = cargar_datos_validados(audit_ctx.output_dir / "manifest.json", normalized.parent, context("quality-load"), work_root=root)
        assert rejected.status == Status.BLOCKED and rejected.blockers[0].startswith("E_QUALITY_LOSS")
        intact()
        record("V42", "Duplicado y titular vacío reconciliados: 4=2 aceptadas+1 copia+1 excluida; política limpia convierte exclusión en fila analítica, no elegibilidad diferenciada SQL; gate rechaza carga.", False)
        gate = clean_quality_gate(0, 0)
        assert gate["blocked"]
        # Población conocida totalmente excluida; no basta probar solo la fórmula del gate.
        source.write_bytes(b"title;ticker;date;source\n;NA;2020-01-02T12:00:00+0000;lost")
        excluded_ctx = context("all-excluded-audit")
        all_result = auditar_noticias(source, excluded_ctx.output_dir, 42, config=AuditConfig(
            spec, csv_confirmed=True, date_formats=("%Y-%m-%dT%H:%M:%S%z",)), ctx=excluded_ctx)
        assert all_result.status == Status.SUCCEEDED
        all_files = {ref.path.name: ref for ref in all_result.artifacts}
        all_report = json.loads(all_files["informe_auditoria.json"].path.read_bytes())
        all_rules = borrador_auditoria(all_files["informe_auditoria.json"], all_report, {
            "TITLE_MISSING": {"action": "exclude_scope", "reason": "Titular ausente"}})
        all_sim = simular_impacto(all_files["audit.sqlite"], all_files["informe_auditoria.json"], all_report,
                                  context("all-excluded-sim"), expected_rules=all_rules)
        assert all_sim["baseline_count"] == all_sim["excluded_unique_count"] == 1 and all_sim["kept_count"] == 0
        assert all_sim["by_company_source_period"] == [{"ticker": "NA", "source": "lost", "year": 2020,
            "unique_count": 1, "excluded_count": 1, "basis": "observed_ticker_unverified", "exclusion_rate": 1.0}]
        record("V51", "Estrato lost/2020 visible antes de confirmar: denominador1/exclusión1/tasa1, sin filas supervivientes.")
        all_norm = normalizar_auditoria(excluded_ctx.output_dir / "manifest.json",
            root / "all-excluded-sim" / "impacto_tratamientos.json", context("all-excluded-norm"))
        summary = json.loads(all_norm.read_bytes())
        assert summary["counts"]["written"] == 0 and summary["counts"]["excluded"] == 1
        all_load = cargar_datos_validados(excluded_ctx.output_dir / "manifest.json", all_norm.parent,
            context("all-excluded-load"), work_root=root)
        assert all_load.status == Status.BLOCKED and all_load.blockers[0].startswith("E_QUALITY_LOSS")
        intact()
        for name, payload, expected_state in (("zero", b"", "empty_file"),
                                               ("only-header", b"title;ticker\n", "header_only")):
            source.write_bytes(payload)
            empty_ctx = context("publication-" + name)
            empty_result = auditar_noticias(source, empty_ctx.output_dir, 42,
                config=AuditConfig(spec, csv_confirmed=True), ctx=empty_ctx)
            empty_report = json.loads(next(ref.path for ref in empty_result.artifacts
                if ref.path.name == "informe_auditoria.json").read_bytes())
            assert empty_report["input_state"] == expected_state
            assert empty_report["counts"]["records_parsed"] == 0
            assert all(item["ratio"] is None for item in empty_report["missingness"].values())
            assert all(item["ratio"] is None for item in empty_report["issues"].values())
            intact()
        record("V45", "Cero bytes/cabecera sola/todas excluidas diferenciados; ratios con denominador0=null; población excluida materializada y carga bloqueada; revisión activa/huella/registro preservados.")
    return evidence


def _verificar_calendario_aceptacion():
    import duckdb
    import sys
    evidence = {}
    with TemporaryDirectory(prefix="tfm-calendar-acceptance-") as temporary:
        root = Path(temporary)
        db = root / "work.duckdb"
        with closing(duckdb.connect(str(db))) as con:
            con.execute(BASE_DDL)
            con.execute("INSERT INTO companies VALUES ('c','Fixture','fixture','fixture')")
            for nid, instant in (("before", "2020-07-02T13:29:00+00:00"), ("cut", "2020-07-02T13:30:00+00:00"),
                                 ("late", "2020-07-02T17:01:00+00:00"), ("holiday", "2020-07-04T03:59:59+00:00")):
                con.execute("INSERT INTO news VALUES (?,'Fixture',NULL,'fixture',NULL,NULL,?,'fixture',1)", [nid, instant])
                con.execute("INSERT INTO assignments VALUES (?,'c',NULL,NULL,'fixture','accepted')", [nid])
        context = lambda name: ExecutionContext(name, root / name, Event(), lambda _: None)
        mapped = asignar_sesiones(db, context("mapped"))
        with Path(mapped["output"]["path"]).open(encoding="utf-8", newline="") as stream:
            values = {r["news_id"]: r["entry_session"] for r in csv.DictReader(stream)}
        assert values == {"before": "2020-07-02", "cut": "2020-07-06", "late": "2020-07-06", "holiday": "2020-07-06"}
        invalid = root / "invalid.csv"
        for entry in ("2020-07-02", "2020-07-03", "2020-07-07"):
            invalid.write_text(f"news_id,entry_session\ncut,{entry}\n", encoding="utf-8")
            try:
                poblar_news_sessions(db, invalid, context("invalid"))
            except ValueError:
                pass
            else:
                raise AssertionError("Se aceptó una sesión incompatible con la primera apertura estrictamente posterior")
        poblar_news_sessions(db, Path(mapped["output"]["path"]), context("persist"))
        with closing(duckdb.connect(str(db))) as con:
            counts = con.execute("SELECT entry_session,count(*) FROM news_sessions GROUP BY 1 ORDER BY 1").fetchall()
            assert counts == [(date(2020, 7, 2), 1), (date(2020, 7, 6), 3)]
            con.execute("UPDATE news SET published_at=NULL WHERE news_id='holiday'")
        incomplete = asignar_sesiones(db, context("unknown-availability"))
        assert incomplete["rows"] == 3 and incomplete["without_availability"] == 1
        with Path(incomplete["output"]["path"]).open(encoding="utf-8", newline="") as stream:
            assert {row["news_id"] for row in csv.DictReader(stream)} == {"before", "cut", "late"}
        poblar_news_sessions(db, Path(incomplete["output"]["path"]), context("persist-incomplete"))
        with closing(duckdb.connect(str(db))) as con:
            assert con.execute("SELECT count(*) FROM news_sessions WHERE news_id='holiday'").fetchone() == (0,)
            con.execute("UPDATE news SET published_at=NULL")
        try:
            asignar_sesiones(db, context("all-unknown"))
        except ValueError as error:
            assert "disponibilidad" in str(error)
        else:
            raise AssertionError("Se exportó un calendario sin fechas disponibles")
        assert not (root / "all-unknown" / "sesiones_noticias.csv").exists()
        evidence["V36"] = {"status": "passed", "detail": "Tras cierre temprano se aplaza; se conserva la noticia sin hora y no se le asigna una sesión."}
        evidence["V57"] = {"status": "passed", "detail": "XNYS real: antes de apertura, igualdad y tras cierre temprano; igualdad aplaza a primera apertura tras festivo."}
        evidence["V58"] = {"status": "partial", "detail": "Disponibilidad sintética explícita al fin del festivo y tres noticias misma apertura verificadas; falta validar la normalización de fecha sin hora desde origen."}
        other_cwd = subprocess.run([sys.executable, str(Path(__file__).resolve()), "verificar", "--suite", "contratos"],
                                   cwd=root, capture_output=True, text=True, timeout=30)
        assert other_cwd.returncode == 0, other_cwd.stderr
        lock_root = root / "lock"
        lock_root.mkdir()
        code = """import sys
from pathlib import Path
sys.path.insert(0,sys.argv[1])
import backend as b
ctx=b.ExecutionContext('other',Path(sys.argv[4]),b.Event(),lambda _:None)
try:
 b.publicar_revision_cientifica(Path(sys.argv[2]),'parent','calendar',ctx,work_root=Path(sys.argv[3]))
except b.StageError as e:
 print(e.code)
 sys.exit(0 if e.code=='E_DATABASE_LOCKED' else 1)
sys.exit(1)
"""
        with closing(sqlite3.connect(lock_root / "publicacion.sqlite", timeout=0, isolation_level=None)) as con:
            con.execute("CREATE TABLE revisions(path TEXT)")
            con.execute("BEGIN IMMEDIATE")
            second = subprocess.run([sys.executable, "-c", code, str(PROJECT_ROOT / "software"), str(db), str(lock_root), str(root / "other")],
                                    cwd=root, capture_output=True, text=True, timeout=30)
            assert second.returncode == 0 and "E_DATABASE_LOCKED" in second.stdout, second.stderr
            con.execute("ROLLBACK")
        evidence["V25"] = {"status": "passed", "detail": "Subproceso desde otro cwd y segundo proceso real rechazado por escritor SQLite."}
    return evidence


def ejecutar_aceptacion(ctx: ExecutionContext) -> dict:
    """Matriz de aceptación con evidencia fresca; nunca cuenta parciales como aprobados."""
    cases = {f"V{i:02}": {"status": "not_verified", "detail": "No hay prueba completa acreditada en esta ejecución."} for i in range(1, 59)}
    suites = {}
    for number, suite in enumerate(("contratos", "fuente", "auditoria", "tratamientos", "duckdb", "limpieza", "medicion", "ciencia", "ridge", "publicacion", "e2e", "integracion"), 1):
        check_cancelled(ctx)
        try:
            suites[suite] = {"status": "passed" if verificar_sistema(suite) == 0 else "failed"}
        except Exception as error:
            suites[suite] = {"status": "failed", "error": f"{type(error).__name__}: {error}"}
        _informar(ctx, number, 15, "Aceptación · " + suite)
    for number, verifier in enumerate((_verificar_aceptacion_datos, _verificar_aceptacion_tratamientos, _verificar_calendario_aceptacion), 1):
        try:
            cases.update(verifier())
            suites[verifier.__name__] = {"status": "passed"}
        except Exception as error:
            suites[verifier.__name__] = {"status": "failed", "error": f"{type(error).__name__}: {error}"}
        _informar(ctx, 12 + number, 15, "Aceptación · " + verifier.__name__)
    verified = {"ciencia": ["V12", "V14", "V18", "V19", "V20", "V27", "V28", "V29", "V30", "V39"],
                "ridge": ["V21", "V22", "V31", "V35"], "integracion": ["V13"],
                "medicion": ["V15", "V16", "V17", "V34", "V40", "V55"], "publicacion": ["V53"]}
    v39_detail = ("D05 vigente permite asignación temporal sin precios ni D04/D06; la suite ciencia comprueba que "
                  "objetivos, panel y Ridge bloquean sin configuración confirmada.")
    for suite, ids in verified.items():
        if suites[suite]["status"] == "passed":
            for case in ids:
                detail = v39_detail if case == "V39" else (
                    "Aserciones específicas superadas en suite " + suite + "; fixtures sintéticos, sin acreditación empírica.")
                cases[case] = {"status": "passed", "detail": detail}
    if suites["publicacion"]["status"] == "passed" and cases["V25"]["status"] == "passed":
        cases["V54"] = {"status": "passed", "detail": "Publicación: fallo/cancel antes y después del movimiento, recuperación tras commit y segundo proceso real bloqueado."}
    for case, detail in {"V24": "Callbacks, paginación y cancelación interna probados; falta revisión visual/manual actual.",
                         "V37": "D02 pendiente bloqueado e inspección probada; falta recorrido de propuestas visibles completo."}.items():
        cases[case] = {"status": "partial", "detail": detail}
    counts = {state: sum(r["status"] == state for r in cases.values()) for state in ("passed", "partial", "not_verified")}
    status = "complete" if counts["passed"] == 58 and all(s["status"] == "passed" for s in suites.values()) else "incomplete"
    result = {"status": status, "run_id": ctx.run_id, "counts": counts, "cases": cases, "suites": suites,
              "code_sha256": _hash_archivo(Path(__file__)), "real_end_to_end": {"status": "not_verified",
              "reasons": ["Esta matriz ejecuta pruebas con fixtures; el recorrido con datos del estudio requiere evidencia separada."]}}
    ctx.output_dir.mkdir(parents=True, exist_ok=True)
    path = ctx.output_dir / "aceptacion_V01_V58.json"
    if path.exists():
        raise FileExistsError(path)
    write_json(path, result)
    text = "# Aceptación V01–V58 · " + ctx.run_id + "\n\n"
    text += f"Estado: **{status}**. Aprobados {counts['passed']}/58; parciales {counts['partial']}; no acreditados {counts['not_verified']}.\n\n"
    text += "Las pruebas sintéticas no acreditan el recorrido real ni resultados científicos.\n\n| Caso | Estado | Evidencia o pendiente |\n|---|---|---|\n"
    text += "\n".join(f"| {case} | {row['status']} | {row['detail']} |" for case, row in sorted(cases.items())) + "\n"
    (ctx.output_dir / "aceptacion_V01_V58.md").write_text(text, encoding="utf-8")
    return {**result, "report_path": str(path)}


def _verificar_respaldo_y_cancelacion_qwen():
    """La abstención conserva el ticker fuente y la cola respeta cancelación."""
    from unittest.mock import patch

    with TemporaryDirectory() as temporary:
        root = Path(temporary)
        source = root / "noticias.csv"
        source.write_text("title,ticker,date\n" + "".join(
            f"Acme Incorporated beats Beta Corporation {i},ACME,2020-05-01T14:00:00+0000\n"
            for i in range(24)), encoding="utf-8")
        write_json(root / "catalogo_empresas.json", {"version": "fixture", "entries": [
            {"company_id": company, "aliases": [alias], "ticker": symbol,
             "valid_from": "2020-01-01", "valid_to": "2020-12-31"}
            for company, alias, symbol in (("c1", "Acme Incorporated", "ACME"),
                                           ("c2", "Beta Corporation", "BETA"))]})
        context = ExecutionContext("audit-qwen", root / "audit", Event(), lambda _: None)
        spec = CsvSpec("utf-8", ",", '"', None, True, True, {})
        audited = auditar_noticias(source, context.output_dir, 42, ctx=context,
            config=AuditConfig(spec, csv_confirmed=True, date_formats=("%Y-%m-%dT%H:%M:%S%z",)))
        assert audited.status == Status.SUCCEEDED
        index, reference, report = abrir_auditoria(context.output_dir / "manifest.json")
        borrador_auditoria(reference, report, {"COMPANY_ROLE_UNVERIFIED": {
            "action": "disambiguate_company_llama", "reason": "Fixture de anotación original"}})
        class Runtime:
            def start(self, ctx):
                pass
            def close(self):
                pass
        with patch(f"{__name__}.DATA_DIR", root):
            for name, failure in (("abstention", None), ("transport", ValueError("Fixture de transporte"))):
                context = ExecutionContext(name, root / name, Event(), lambda _: None)
                with patch(f"{__name__}.infer_company_llama", return_value=(None, None), side_effect=failure):
                    preview = simular_impacto(index, reference, report, context, company_runtime=Runtime())
                assert preview["company_assigned_count"] == 24, "La abstención/error anuló el ticker de origen"
                assert preview["company_disambiguation"]["proposed_by_model"] == 0
                for line in (context.output_dir / "evaluacion_filas.jsonl").read_text(encoding="utf-8").splitlines():
                    item = json.loads(line)
                    assert item["company_id"] == "c1" and item["ticker_inferred"] == "ACME"
                    assert item["company_proposal"]["method"] == "source_ticker"
            intentos = {"n": 0}
            def fallo_primero_despues_exito(*args):
                intentos["n"] += 1
                if intentos["n"] <= 24:
                    raise ValueError("Fixture de transporte en la primera tanda")
                return "c1", "evidencia de reintento"
            context = ExecutionContext("retry-qwen", root / "retry", Event(), lambda _: None)
            with patch(f"{__name__}.infer_company_llama", side_effect=fallo_primero_despues_exito), \
                    patch(f"{__name__}.QWEN_PARALLEL", 1):
                preview = simular_impacto(index, reference, report, context, company_runtime=Runtime())
            counts = preview["company_disambiguation"]
            assert counts["queried"] == 24 and counts["examined"] == 24
            assert counts["pending"] == 0 and counts["proposed"] == 24
            assert counts["proposed_by_model"] == 24, "El reintento con éxito doble contó o perdió propuestas"
            context = ExecutionContext("cancel-qwen", root / "cancel", Event(), lambda _: None)
            calls = 0
            def cancel_on_first(*args):
                nonlocal calls
                calls += 1
                context.cancel_event.set()
                return None, None
            with patch(f"{__name__}.infer_company_llama", side_effect=cancel_on_first), \
                    patch(f"{__name__}.QWEN_PARALLEL", 1):
                try:
                    simular_impacto(index, reference, report, context, company_runtime=Runtime())
                except StageError as error:
                    assert error.code == "E_CANCELLED"
                else:
                    raise AssertionError("Qwen ignoró la cancelación")
            assert calls == 1, "Qwen siguió ejecutando la cola cancelada"
    return {"status": "passed", "cases": ["source_after_abstention", "source_after_transport_error", "cancel_pending_queue"]}


def _verificar_importacion_sesiones():
    """La importación conserva el mapa anterior si falla y valida sus claves."""
    import duckdb
    from unittest.mock import patch

    with TemporaryDirectory() as temporary:
        root = Path(temporary)
        database, source = root / "trabajo.duckdb", root / "sesiones.csv"
        ctx = ExecutionContext("sessions-fixture", root, Event(), lambda _: None)
        with closing(duckdb.connect(str(database))) as con:
            for statement in BASE_DDL.split(";"):
                if statement.strip():
                    con.execute(statement)
            con.executemany("INSERT INTO news(news_id,title_original,published_at,text_revision) VALUES (?, 'Title', '2020-05-04T13:30:00Z', 0)",
                            [(f"n{i}",) for i in range(1002)])
            con.executemany("INSERT INTO assignments VALUES (?, 'c', 'ACME', 'ACME', 'catalog_rule', 'accepted')",
                            [(f"n{i}",) for i in range(1001)])
            con.execute("INSERT INTO news_sessions VALUES ('n0','c','mapping_v1','2020-05-04','previous','mapped',NULL)")
            before = con.execute("SELECT * FROM news_sessions ORDER BY ALL").fetchall()

        def unchanged():
            with closing(duckdb.connect(str(database), read_only=True)) as con:
                assert con.execute("SELECT * FROM news_sessions ORDER BY ALL").fetchall() == before, \
                    "Una importación fallida alteró la asignación temporal anterior"

        valid = "news_id,entry_session\n" + "".join(f"n{i},2020-05-05\n" for i in range(1001))
        for invalid in (valid + "n1001,INVALID\n", "missing,2020-05-05\n",
                        "news_id,entry_session\nn1001,2020-05-05\n",
                        "news_id,entry_session,company_id\nn0,2020-05-05,wrong\n",
                        "news_id,entry_session\nghost,2020-05-05\n",
                        "news_id,entry_session,availability_utc\nn0,2020-05-05,2020-05-04T12:00:00+00:00\n",
                        "news_id,entry_session,open_utc\nn0,2020-05-05,2020-05-04T14:00:00+00:00\n"):
            source.write_text(invalid, encoding="utf-8")
            try:
                poblar_news_sessions(database, source, ctx)
            except (ValueError, StageError):
                pass
            else:
                raise AssertionError("Se aceptó un CSV inválido o una clave temporal sin procedencia")
            unchanged()

        source.write_text(valid, encoding="utf-8")
        calls, original_check = 0, check_cancelled
        def cancel_during_import(current):
            nonlocal calls
            calls += 1
            if calls == 1003:
                current.cancel_event.set()
            original_check(current)
        with patch(f"{__name__}.check_cancelled", side_effect=cancel_during_import):
            try:
                poblar_news_sessions(database, source, ctx)
            except StageError as error:
                assert error.code == "E_CANCELLED"
            else:
                raise AssertionError("La importación ignoró la cancelación")
        unchanged()
        ctx.cancel_event.clear()
        source.write_text("news_id,entry_session,company_id\nn0,2020-05-05,c\nn1001,2020-05-05,\n", encoding="utf-8")
        result = poblar_news_sessions(database, source, ctx)
        assert result["rows"] == 1 and result["without_company"] == 1
    return {"status": "passed", "cases": ["rollback_invalid_csv", "rollback_cancelled", "validated_keys",
                                          "instant_mismatch", "unlinked_news"]}


def _verificar_importacion_cobertura():
    import duckdb
    import sys
    from unittest.mock import patch
    with TemporaryDirectory(prefix="tfm-coverage-import-") as temporary:
        root = Path(temporary)
        db = root / "work.duckdb"
        source = root / "coverage.csv"
        context = lambda name: ExecutionContext(name, root / name, Event(), lambda _: None)
        with closing(duckdb.connect(str(db))) as con:
            con.execute(BASE_DDL)
            con.execute("INSERT INTO companies VALUES ('c','Company','catalog','fixture')")
        source.write_text("company_id,session,status,source_ref\nc,2020-01-02,complete,fixture-A\n", encoding="utf-8")
        first = importar_cobertura(db, source, "fixture", context("first"))
        assert first["evidence_csv_sha256"] == _hash_archivo(source)
        with closing(duckdb.connect(str(db), read_only=True)) as con:
            prior = con.execute("SELECT * FROM coverage_evidence ORDER BY ALL").fetchall()
        header = "company_id,session,status,source_ref\n"
        source.write_text(header, encoding="utf-8")
        try:
            importar_cobertura(db, source, "fixture", context("empty"))
        except ValueError:
            pass
        else:
            raise AssertionError("Una cabecera sola sustituyó la cobertura")
        source.write_text("company_id,session,status,source_ref\nc,2020-01-02,gap,replacement-fixture-B\n", encoding="utf-8")
        report = Path(first["report_path"])
        previous_report = report.read_bytes()
        try:
            importar_cobertura(db, source, "fixture", context("first"))
        except FileExistsError:
            pass
        else:
            raise AssertionError("Se sobrescribió el informe de cobertura anterior")
        with closing(duckdb.connect(str(db), read_only=True)) as con:
            assert con.execute("SELECT * FROM coverage_evidence ORDER BY ALL").fetchall() == prior
        assert report.read_bytes() == previous_report
        checks = 0
        original_check = check_cancelled
        def change_before_commit(ctx):
            nonlocal checks
            original_check(ctx)
            if ctx.run_id == "changed":
                checks += 1
                if checks == 3:
                    source.write_text("company_id,session,status,source_ref\nc,2020-01-02,unknown,changed-fixture-C\n", encoding="utf-8")
        with patch(f"{__name__}.check_cancelled", side_effect=change_before_commit):
            try:
                importar_cobertura(db, source, "fixture", context("changed"))
            except StageError as error:
                assert error.code == "E_SOURCE_CHANGED"
            else:
                raise AssertionError("La cobertura cambió antes de commit sin invalidar la importación")
        assert not (root / "changed" / "cobertura_importada.json").exists()
        with closing(duckdb.connect(str(db), read_only=True)) as con:
            assert con.execute("SELECT * FROM coverage_evidence ORDER BY ALL").fetchall() == prior
        abort_before_commit = """import os, sys, duckdb
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import backend as b
con = duckdb.connect(sys.argv[2])
con.execute("BEGIN TRANSACTION")
con.execute("DELETE FROM coverage_evidence")
ctx = b.ExecutionContext("aborted", Path(sys.argv[3]), b.Event(), lambda _: None)
with b._informe_cambio_cientifico("cobertura_importada.json", {"status": "complete"}, ctx):
    os._exit(0)
"""
        aborted = root / "aborted"
        subprocess.run([sys.executable, "-B", "-c", abort_before_commit, str(Path(__file__).parent),
                        str(db), str(aborted)], check=True, timeout=30)
        assert not (aborted / "cobertura_importada.json").exists(), "Se publicó un informe antes de confirmar DuckDB"
        assert (aborted / ".cobertura_importada.json.pending").is_file()
        with closing(duckdb.connect(str(db))) as con:
            assert con.execute("SELECT * FROM coverage_evidence ORDER BY ALL").fetchall() == prior
        fallback = context("publish-failed")
        replace_file = Path.replace

        def fail_final_rename(path, destination):
            if Path(destination).name == "cobertura_importada.json":
                raise PermissionError("fallo simulado al publicar el informe")
            return replace_file(path, destination)

        with patch.object(Path, "replace", fail_final_rename):
            report = importar_cobertura(db, source, "fixture", fallback)
        assert report["status"] == "complete" and report["report_warning"]
        assert Path(report["report_path"]).is_file()
        with closing(duckdb.connect(str(db), read_only=True)) as con:
            assert con.execute("SELECT status FROM coverage_evidence").fetchone() == ("unknown",)
    return 0


def _verificar_volumen_e2e():
    from unittest.mock import patch

    with TemporaryDirectory(prefix="tfm-volume-e2e-") as temporary:
        root = Path(temporary)
        source = root / "source.csv"
        source.write_text("title;ticker;date\nheadline one;NA;2020-01-02T12:00:00+0000\nheadline two;NA;2020-01-02T13:00:00+0000\n", encoding="utf-8")
        ctx = ExecutionContext("audit", root / "audit", Event(), lambda _: None)
        audit = auditar_noticias(source, ctx.output_dir, 42, config=AuditConfig(CsvSpec("utf-8", ";", '"', None, True, True, {}),
            csv_confirmed=True, date_formats=("%Y-%m-%dT%H:%M:%S%z",), daily_volume_threshold=1), ctx=ctx)
        assert audit.status == Status.SUCCEEDED
        index, ref, report = abrir_auditoria(ctx.output_dir / "manifest.json")
        rules = borrador_auditoria(ref, report, {"VOLUME_SPIKE": {"action": "keep_and_flag", "reason": "Extremo informativo"}})
        simulated = simular_impacto(index, ref, report, ExecutionContext("sim", root / "sim", Event(), lambda _: None), expected_rules=rules)
        assert simulated["kept_count"] == 2 and simulated["excluded_unique_count"] == 0
        cancel_event = Event()
        cancel_event.set()
        cancelled_ctx = ExecutionContext("cancel-impacto", root / "cancel-impacto", cancel_event, lambda _: None)
        with patch(f"{__name__}._clean_pipeline", side_effect=sqlite3.OperationalError("interrupted")):
            try:
                simular_impacto(index, ref, report, cancelled_ctx, expected_rules=rules)
            except StageError as error:
                assert error.code == "E_CANCELLED" and error.status == Status.CANCELLED
            else:
                raise AssertionError("Una interrupción SQLite durante la cancelación no se reclasificó")
    return 0


def _verificar_catalogo_multiclase_t147():
    """La anotación de origen sobrevive a clases ambiguas y al límite de Qwen."""
    from unittest.mock import patch

    with TemporaryDirectory() as temporary:
        root = Path(temporary)
        entries = [{"company_id": "issuer", "aliases": ["Dual Corporation"], "ticker": symbol,
                    "valid_from": "2020-01-01", "valid_to": "2020-12-31"}
                   for symbol in ("AAA", "AAB")]
        entries.extend({"company_id": f"c{i}", "aliases": [f"Entity{i}"], "ticker": f"T{i}",
                        "valid_from": "2020-01-01", "valid_to": "2020-12-31"} for i in range(17))
        write_json(root / "catalogo_empresas.json", {"version": "fixture", "entries": entries})
        source = root / "news.csv"
        with source.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["title", "ticker", "date"])
            for title, ticker in (("Dual Corporation announces profits", "AAA"),
                                  (" ".join(f"Entity{i}" for i in range(17)), "AAA"),
                                  ("Entity0 Entity1 " + "outlook " * 260, "AAA"),
                                  ("Unrelated market update", "")):
                writer.writerow([title, ticker, "2020-05-01T14:00:00+0000"])
        ctx = ExecutionContext("audit", root / "audit", Event(), lambda _: None)
        result = auditar_noticias(source, ctx.output_dir, 42, ctx=ctx,
            config=AuditConfig(CsvSpec("utf-8", ",", '"', None, True, True, {}),
                               csv_confirmed=True, date_formats=("%Y-%m-%dT%H:%M:%S%z",)))
        assert result.status == Status.SUCCEEDED, result.blockers
        index, reference, report = abrir_auditoria(ctx.output_dir / "manifest.json")
        borrador_auditoria(reference, report, {"COMPANY_ROLE_UNVERIFIED": {
            "action": "disambiguate_company_llama", "reason": "Fixture de anotación original"}})
        class Runtime:
            def start(self, ctx):
                raise AssertionError("Estas filas no requieren inferencia")
            def close(self):
                pass
        ctx = ExecutionContext("sim", root / "sim", Event(), lambda _: None)
        with patch(f"{__name__}.DATA_DIR", root):
            preview = simular_impacto(index, reference, report, ctx, company_runtime=Runtime())
        ledger = [json.loads(line) for line in (ctx.output_dir / "evaluacion_filas.jsonl").read_bytes().splitlines()]
        assert preview["kept_count"] == 4
        assert preview["company_assigned_count"] == 3, "Se perdió el ticker fuente fuera de la ruta Qwen"
        for item in ledger[:3]:
            assert (item["company_id"], item["ticker_inferred"], item["company_proposal"]["method"]) == (
                "issuer", "AAA", "source_ticker")
        assert ledger[3]["company_id"] is None
        counts = preview["company_disambiguation"]
        assert (counts["examined"], counts["proposed"], counts["pending"], counts["queried"]) == (4, 3, 1, 0)
        assert sum(counts["candidate_counts"].values()) == 4
    return {"status": "passed", "cases": ["source_multiclass", "source_many_candidates", "source_long_title", "complete_counts"]}


def _verificar_referencia_obsoleta_t147():
    """Cambiar el gold por API invalida la evaluación final previa."""
    import duckdb
    with TemporaryDirectory(prefix="tfm-reference-stale-") as temporary:
        root = Path(temporary)
        db = root / "synthetic.duckdb"
        context = lambda name: ExecutionContext(name, root / name, Event(), lambda _: None)
        with closing(duckdb.connect(str(db))) as con:
            con.execute(BASE_DDL)
            con.execute("INSERT INTO companies VALUES ('c','Acme','synthetic','synthetic')")
            con.execute("INSERT INTO news VALUES ('n','Good growth',NULL,'synthetic',NULL,'2020-01-02',NULL,'day',1)")
            con.execute("INSERT INTO assignments VALUES ('n','c',NULL,NULL,'synthetic','accepted')")
            con.execute("INSERT INTO measurements VALUES ('lm','loughran_mcdonald','synthetic','synthetic','{}','synthetic')")
            con.execute("INSERT INTO sentiment VALUES ('n','c','lm','positive',.5,0,.5,1,0,2,'scored',false,NULL)")
            con.execute("""CREATE TABLE sentiment_titles (news_id VARCHAR,measurement_id VARCHAR,label VARCHAR,
                p_positive DOUBLE,p_negative DOUBLE,p_neutral DOUBLE,token_count BIGINT,
                truncated BOOLEAN,language_signal VARCHAR)""")
            con.execute("INSERT INTO sentiment_titles VALUES ('n','lm','positive',.5,0,.5,2,false,'synthetic')")
        batch = preparar_anotacion(db, "synthetic-protocol", "evaluation", 1, 1, context("batch"))
        round_id = json.loads(batch.path.read_bytes())["batch_id"]
        for evaluator in ("a", "b"):
            registrar_anotacion(db, "synthetic-protocol", round_id, "n", "c", evaluator,
                               "positive", context("annotate-" + evaluator))
        def evaluate(name):
            report = evaluar_anotaciones(db, batch, ["a", "b"], ["lm"], context(name))
            assert report["status"] == "complete"
            reference = {"status": "complete", "schema_version": 1, "path": report["report_path"],
                         "sha256": report["report_sha256"], "producer_run_id": report["run_id"]}
            with closing(duckdb.connect(str(db), read_only=True)) as con:
                _validar_referencia_analisis(con, reference, "lm", "synthetic-protocol")
            return report, reference
        def require_stale(reference):
            with closing(duckdb.connect(str(db), read_only=True)) as con:
                try:
                    _validar_referencia_analisis(con, reference, "lm", "synthetic-protocol")
                except StageError as error:
                    assert error.code == "E_REVISION_STALE"
                else:
                    raise AssertionError("Una evaluación de referencias obsoleta habilitó el análisis")
        initial, reference = evaluate("initial")
        assert initial["metrics"]["lm"]["accuracy"] == 1.0
        adjudicar(db, "synthetic-protocol", round_id, "n", "c", "negative",
                  "Corrección sintética posterior a la evaluación", context("adjudicate"))
        require_stale(reference)
        corrected, reference = evaluate("corrected")
        assert corrected["metrics"]["lm"]["accuracy"] == 0.0
        # El informe incluye las filas de todos los evaluadores en su hash,
        # aunque el acuerdo se calcule solo con los dos declarados.
        registrar_anotacion(db, "synthetic-protocol", round_id, "n", "c", "other",
                           "neutral", context("other"))
        require_stale(reference)
        evaluate("current")
    return 0


def _verificar_proyeccion_lexica_t147():
    import duckdb
    with TemporaryDirectory(prefix="tfm-lexical-t147-") as temp:
        root = Path(temp)
        db = root / "test.duckdb"
        with closing(duckdb.connect(str(db))) as con:
            con.execute(BASE_DDL)
            con.execute("INSERT INTO companies VALUES ('c','Fixture','fixture','fixture')")
            con.execute("INSERT INTO news VALUES ('n','Fixture',NULL,'fixture',NULL,NULL,'2020-01-02T14:29:00Z','fixture',1)")
            con.execute("INSERT INTO assignments VALUES ('n','c',NULL,NULL,'fixture','accepted')")
            con.execute("INSERT INTO measurements VALUES ('lm','loughran_mcdonald','fixture','fixture','{}','fixture')")
            con.execute("CREATE TABLE sentiment_titles (news_id VARCHAR,measurement_id VARCHAR,label VARCHAR,p_positive DOUBLE,p_negative DOUBLE,p_neutral DOUBLE,token_count BIGINT,truncated BOOLEAN,language_signal VARCHAR)")
            con.execute("INSERT INTO sentiment_titles VALUES ('n','lm','positive',.5,0,.5,2,false,'indeterminado')")
            con.execute("INSERT INTO sentiment VALUES ('n','c','lm','positive',.5,0,.5,2,0,2,'scored',false,NULL)")
            con.execute("INSERT INTO news_sessions VALUES ('n','c','mapping_v1','2020-01-02','fixture','mapped',NULL)")
        ctx = lambda name: ExecutionContext(name, root / name, Event(), lambda _: None)
        report = evaluar_mediciones(db, ['lm'], ctx('quality'))
        assert report['status'] == 'blocked', 'Recuentos inconsistentes no detectados'
        config = {'confirmed': True, 'decision_revision': 'fixture', 'purpose': 'synthetic', 'aggregation': 'pooled_tokens',
                  'mapping_revision': 'mapping_v1', 'price_revision': 'none', 'coverage_revision': None,
                  'company_ids': ['c'], 'start': '2020-01-02', 'end': '2020-01-02', 'calendar_id': 'XNYS',
                  'adjustment_policy': 'unadjusted', 'return_kind': 'simple', 'coverage_policy': 'observed_news_only'}
        try:
            construir_panel(db, 'lm', ctx('panel'), config=config)
        except StageError as error:
            assert error.code == 'E_INVARIANT'
        else:
            raise AssertionError('El panel agregó conteos inconsistentes')
    return 0


def _verificar_extremos_precio_t147():
    """Cada retorno usa solo sus extremos, conservando la política de ajuste."""
    import duckdb
    import math
    from unittest.mock import Mock, patch
    with TemporaryDirectory(prefix="tfm-price-endpoints-") as temporary:
        root = Path(temporary)
        db = root / "synthetic.duckdb"
        context = lambda name: ExecutionContext(name, root / name, Event(), lambda _: None)
        end20 = _calendario_xnys(date(2020, 1, 2), date(2020, 3, 2))[0][19][0]
        with closing(duckdb.connect(str(db))) as con:
            con.execute(BASE_DDL)
            con.execute("INSERT INTO companies VALUES ('c','Acme','synthetic','synthetic')")
            con.execute("INSERT INTO measurements VALUES ('fb','finbert','synthetic','synthetic','{}','synthetic')")
        config = {"confirmed": True, "decision_revision": "synthetic-endpoints-v1", "purpose": "synthetic",
            "aggregation": "title_mean", "mapping_revision": "mapping_v1", "price_revision": "synthetic",
            "coverage_revision": None, "coverage_policy": "observed_news_only", "company_ids": ["c"],
            "start": "2020-01-02", "end": "2020-01-02", "calendar_id": "XNYS",
            "adjustment_policy": "unadjusted", "return_kind": "simple"}
        complete = (.02, .10, 110 / 102 - 1)
        cases = (
            ("complete", 100, 102, 105, 110, "unadjusted", "unadjusted", complete, 0),
            ("missing_end_open", 100, 102, None, 110, "unadjusted", "unadjusted", complete, 0),
            ("missing_entry_close", 100, None, None, 110, "unadjusted", "unadjusted", (None, .10, None), 1),
            ("missing_entry_open", None, 102, None, 110, "unadjusted", "unadjusted", (None, None, complete[2]), 1),
            ("missing_end_close", 100, 102, 105, None, "unadjusted", "unadjusted", (.02, None, None), 0),
            ("incompatible_entry", 100, 102, None, 110, "other", "unadjusted", (None, None, None), 1),
            ("incompatible_end", 100, 102, None, 110, "unadjusted", "other", (.02, None, None), 0))
        for name, op0, close0, op20, close20, policy0, policy20, expected, missing in cases:
            source = root / (name + ".csv")
            with source.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(["instrument_id", "session", "open", "close", "adjustment_policy"])
                writer.writerow(["c", "2020-01-02", op0, close0, policy0])
                writer.writerow(["c", end20, op20, close20, policy20])
            importar_precios(db, source, context(name + "-import"), price_revision="synthetic")
            result = construir_panel(db, "fb", context(name + "-panel"), config=config)
            with closing(duckdb.connect(str(db), read_only=True)) as con:
                actual = con.execute("SELECT r_1,r_20,r_1_20 FROM panel WHERE measurement_id='fb'").fetchone()
            assert all((got is None if want is None else got is not None and math.isclose(got, want))
                       for got, want in zip(actual, expected)), (name, actual, expected)
            assert result["without_entry_price"] == missing, (name, result["without_entry_price"], missing)
        with closing(duckdb.connect(str(db), read_only=True)) as con:
            original_prices = con.execute("SELECT * FROM prices ORDER BY ALL").fetchall()
            original_panel = con.execute("SELECT * FROM panel ORDER BY ALL").fetchall()
        source.write_text("instrument_id,session,open,close\nc,2020-01-02,100\n", encoding="utf-8")
        try:
            importar_precios(db, source, context("truncated-import"), price_revision="synthetic")
        except ValueError:
            pass
        else:
            raise AssertionError("Una fila de cotizaciones truncada sustituyó la revisión")
        with closing(duckdb.connect(str(db), read_only=True)) as con:
            assert con.execute("SELECT * FROM prices ORDER BY ALL").fetchall() == original_prices

        cancelled = context("cancelled-panel")
        save = write_json

        def cancel_after_report(path, result):
            digest = save(path, result)
            cancelled.cancel_event.set()
            return digest

        with patch(f"{__name__}.write_json", side_effect=cancel_after_report):
            try:
                construir_panel(db, "fb", cancelled, config={**config, "decision_revision": "cancelled"})
            except StageError as error:
                assert error.code == "E_CANCELLED"
            else:
                raise AssertionError("El panel confirmó un cambio tras cancelar al preparar el informe")
        with closing(duckdb.connect(str(db), read_only=True)) as con:
            assert con.execute("SELECT * FROM panel ORDER BY ALL").fetchall() == original_panel
        assert not (cancelled.output_dir / "panel_manifest.json").exists()

        # Otra conexión modifica el precio después de la lectura, antes de la huella.
        real_connect = duckdb.connect
        with closing(real_connect(str(db))) as reader, closing(real_connect(str(db))) as writer:
            wrapped = Mock(wraps=reader)
            wrapped.close = reader.close

            def read_then_update(query, *parameters):
                cursor = reader.execute(query, *parameters)
                if query.startswith("SELECT instrument_id,session,open,close,adjustment_policy"):
                    rows = cursor.fetchall()
                    writer.execute("UPDATE prices SET close=120 WHERE instrument_id='c' AND session='2020-01-02'")
                    return Mock(fetchall=lambda: rows)
                return cursor

            wrapped.execute.side_effect = read_then_update
            with patch("duckdb.connect", return_value=wrapped):
                construir_panel(db, "fb", context("concurrent-price"), config=config)
            assert math.isclose(writer.execute("SELECT r_1 FROM panel").fetchone()[0], .02)
            try:
                _estado_panel(writer, "fb")
            except StageError as error:
                assert error.code == "E_REVISION_STALE"
            else:
                raise AssertionError("El panel identificó como insumo un precio que no utilizó")
    return 0


def _verificar_covarianza_t163():
    """Tolerancia relativa, efectos fijos absorbidos y sensibilidad HAC (T163)."""
    import math
    import numpy as np
    import sys
    from datetime import date, timedelta

    # El contrato relativo detecta la indefinición incluso a escala 1e-12.
    small = [[1e-12, 0.0], [0.0, -2e-12]]
    try:
        contraste_lineal([2.0, 1.0], small, [2.0, 1.0])
    except ValueError as error:
        assert "semidefinida positiva" in str(error)
    else:
        raise AssertionError("Se aceptó una matriz indefinida de escala pequeña")
    clipped_small = contraste_lineal([2.0, 1.0], small, [2.0, 1.0],
                                     covariance_adjustment="clip_eigenvalues_to_zero")
    assert clipped_small["covariance_adjustment"]["negative_eigenvalues"] == 1
    assert math.isclose(clipped_small["variance"], 4e-12, rel_tol=1e-9)
    big = contraste_lineal([2.0, 1.0], [[1.0, 0.0], [0.0, -2.0]], [2.0, 1.0],
                           covariance_adjustment="clip_eigenvalues_to_zero")
    assert big["covariance_adjustment"]["negative_eigenvalues"] == 1
    assert math.isclose(big["variance"] / clipped_small["variance"], 1e12, rel_tol=1e-9)

    x = np.array([[1.0, i / 10] for i in range(12)])
    y = np.array([0.1 + 0.2 * i for i in range(12)])
    fit = _estimar_ols(x, y, "hc1", None, correction_k=4)
    assert fit["dof"] == 8 and fit["correction_k"] == 4
    groups = [(f"f{i % 3}", f"d{i // 3}") for i in range(12)]
    hac_fit = _estimar_ols(x, y, "cluster_firm_hac", groups, hac_lags=2)
    assert hac_fit["dof"] == 10 and hac_fit["hac_lags"] == 2
    assert np.min(np.linalg.eigvalsh(hac_fit["covariance"])) >= -1e-10

    import duckdb
    with TemporaryDirectory(prefix="tfm-cov-t163-") as temporary:
        root = Path(temporary)
        db = root / "panel.duckdb"
        with closing(duckdb.connect(str(db))) as con:
            con.execute(BASE_DDL)
            con.execute("CREATE TABLE scientific_panels (measurement_id VARCHAR,config_json JSON,data_sha256 VARCHAR)")
            con.execute("INSERT INTO measurements VALUES ('lm','loughran_mcdonald','fixture','fixture','{}','fixture')")
            sessions = [day for day, _, _ in _calendario_xnys(date(2020, 1, 1), date(2020, 3, 1))[0]][:25]
            observed = sessions[:10] + sessions[11:]
            for firm in ("a", "b"):
                for i in range(24):
                    day = observed[i]
                    pos, neg = ((i % 5) + (1 if firm == "a" else 0)) / 20, (i % 7) / 25
                    value = .01 + .2 * pos - .3 * neg + .002 * ((i % 3) - 1)
                    con.execute("INSERT INTO aggregates VALUES ('a',?,?,'lm',?,?,0.,?,'complete','eligible')",
                                [firm, day, pos, neg, 1 + i % 3])
                    con.execute("INSERT INTO panel VALUES ('a',?,?,'lm',?,?,?,?,?)",
                                [firm, day, day, day + timedelta(days=19), value, value * 1.2, None])
            state = {"purpose": "synthetic", "decision_revision": "D08-t163",
                     "coverage_policy": "require_complete", "start": str(sessions[0]), "end": str(sessions[-1])}
            state["input_sha256"] = _huella_insumos_panel(con, "lm", state)
            con.execute("INSERT INTO scientific_panels VALUES ('lm',?,?)", [json.dumps(state), _huella_panel(con, "lm")])
        base_cfg = {"confirmed": True, "decision_revision": "D10-t163", "purpose": "synthetic", "estimator": "ols",
                    "covariance": "cluster_two_way", "covariance_adjustment": "none", "fixed_effects": "absorb_company",
                    "controls": ["news_count"], "benchmark": "none", "targets": ["r_1"], "delta_positive": .01,
                    "delta_negative": .01, "alternative": "two_sided", "alpha": .05, "multiplicity": "bonferroni",
                    "reference_distribution": "normal", "panel_decision_revision": "D08-t163", "min_clusters": 2,
                    "sample_policy": "common", "increment_policy": "report_extrapolation",
                    "coverage_policy": "require_complete", "hac_lags": 3}
        ctx = lambda name: ExecutionContext(name, root / name, Event(), lambda _: None)
        absorbed = analizar_asociaciones(db, "lm", ctx("absorbed"), config=base_cfg)
        result = absorbed["results"]["r_1"]
        assert "intercept" not in result["coefficient_names"] and result["rank"] == 3
        assert result["psd_diagnostics"]["omitted_company"] is None
        assert result["psd_diagnostics"]["negative_eigenvalues"] == 0
        assert math.isclose(result["psd_diagnostics"]["contrast_variance_original"],
                            result["contrast"]["variance"], rel_tol=1e-12)
        hac_result = analizar_asociaciones(db, "lm", ctx("hac"), config={**base_cfg, "covariance": "cluster_firm_hac"})
        hac_entry = hac_result["results"]["r_1"]
        assert hac_entry["hac_lags"] == 3 and hac_entry["psd_diagnostics"]["negative_eigenvalues"] == 0
        assert hac_entry["contrast"]["variance"] > 0
        dual = analizar_asociaciones(db, "lm", ctx("hac-largos"),
                                     config={**base_cfg, "covariance": "cluster_firm_hac", "targets": ["r_1", "r_20"]})
        assert dual["results"]["r_1"]["hac_lags"] == 3
        assert dual["results"]["r_20"]["hac_lags"] == 20
        assert hac_entry["hac_time_index"] == {"unit": "observed_date", "periods": 24, "observed_periods": 24}
        rng = np.random.default_rng(0)
        with closing(duckdb.connect(str(db))) as con:
            con.executemany("UPDATE panel SET r_1=? WHERE company_id=? AND entry_session=?",
                            [(float(rng.normal()), firm, day) for firm in ("a", "b") for day in observed])
            con.execute("UPDATE scientific_panels SET data_sha256=? WHERE measurement_id='lm'", [_huella_panel(con, "lm")])
        observed_fit = analizar_asociaciones(db, "lm", ctx("observed"), config={**base_cfg, "covariance": "cluster_firm_hac"})
        with closing(duckdb.connect(str(db))) as con:
            con.executemany("INSERT INTO sessions VALUES ('XNYS',?,NULL,NULL,'fixture')", [(day,) for day in sessions])
            state["calendar_id"] = "XNYS"
            state["input_sha256"] = _huella_insumos_panel(con, "lm", state)
            con.execute("UPDATE scientific_panels SET config_json=? WHERE measurement_id='lm'", [json.dumps(state)])
        calendar_fit = analizar_asociaciones(db, "lm", ctx("xnys"), config={**base_cfg,
            "covariance": "cluster_firm_hac", "reference_distribution": "t_clusters"})
        assert calendar_fit["results"]["r_1"]["hac_time_index"] == {"unit": "XNYS_session", "periods": 25, "observed_periods": 24}
        assert not np.allclose(calendar_fit["results"]["r_1"]["covariance"], observed_fit["results"]["r_1"]["covariance"])
        assert "t de Student" in calendar_fit["limitations"][0]
        decision = root / "d10.json"
        write_json(decision, base_cfg)
        output = root / "blocked"
        run = subprocess.run([sys.executable, __file__, "asociaciones", str(db), "lm", "--config", str(decision),
                              "--salida", str(output)], capture_output=True)
        assert run.returncode == 2 and b"E_MATRIX_SINGULAR" in run.stderr, run.stderr
        report = json.loads((output / "analisis_asociaciones.json").read_bytes())
        entry = report["results"]["r_1"]
        assert report["status"] == entry["contrast"]["status"] == "blocked"
        assert report["measurement_id"] == "lm" and report["config"]["decision_revision"] == "D10-t163"
        assert entry["contrast"].get("p") is None and "p_adjusted" not in entry["contrast"] and "reject" not in entry["contrast"]
        diagnostic = entry["psd_diagnostics"]
        covariance = np.asarray(entry["covariance_original"])
        assert np.allclose(diagnostic["eigenvalues"], np.linalg.eigvalsh(covariance))
        assert diagnostic["negative_eigenvalues"] > 0 and diagnostic["min_eigenvalue"] < -diagnostic["tolerance"]
        assert math.isclose(diagnostic["contrast_variance_original"], .01**2 * covariance[:2, :2].sum())
        assert entry["covariance_effective"] is None and diagnostic["contrast_variance_effective"] is None
        write_json(decision, {**base_cfg, "covariance_adjustment": "clip_eigenvalues_to_zero", "delta_positive": 1e200})
        overflow_output = root / "overflow"
        overflow_run = subprocess.run([sys.executable, __file__, "asociaciones", str(db), "lm", "--config", str(decision),
                                       "--salida", str(overflow_output)], capture_output=True)
        assert overflow_run.returncode == 2 and b"E_MATRIX_SINGULAR" in overflow_run.stderr, overflow_run.stderr
        overflow_entry = json.loads((overflow_output / "analisis_asociaciones.json").read_bytes())["results"]["r_1"]
        assert overflow_entry["contrast"]["variance"] is None and overflow_entry["contrast"]["p"] is None
        assert overflow_entry["psd_diagnostics"]["contrast_variance_original"] is None
        matrix_path = Path(report["matrix_ref"]["path"])
        assert _hash_archivo(matrix_path) == report["matrix_ref"]["sha256"]
        snapshot = json.loads(matrix_path.read_bytes())["r_1"]
        assert diagnostic["design_sha256"] == sha256(json_bytes({key: snapshot[key] for key in ("keys", "X", "y")}))
    return 0


def _verificar_orden_hac_t167():
    import numpy as np
    # Una fecha intermedia falta en la primera empresa y otra falta en todo el panel.
    days = ["2020-01-02", "2020-01-03", "2020-01-06", "2020-01-07", "2020-01-08"]
    keys = [(firm, days[i]) for firm, observed in (("a", (0, 3, 4)), ("b", (0, 1, 3, 4))) for i in observed]
    x = np.column_stack([np.ones(7), [0., 2., 1., 3., 1., 4., 2.]])
    y = np.array([1., 4., 2., 5., 2., 4., 3.])
    scores = np.linalg.pinv(x).T * (y - x @ np.linalg.lstsq(x, y, rcond=None)[0])[:, None]
    for calendar in (None, days):
        periods = calendar or sorted({day for _, day in keys})
        index = np.array([periods.index(day) for _, day in keys])
        kernel = np.maximum(1 - np.abs(index[:, None] - index[None, :]) / 3, 0)
        expected = scores.T @ kernel @ scores * 2 * (7 - 1) / (7 - 2)
        for order in (np.arange(7), np.arange(6, -1, -1), np.argsort(index)):
            fit = _estimar_ols(x[order], y[order], "cluster_firm_hac", [keys[i] for i in order],
                               hac_lags=2, hac_sessions=calendar)
            np.testing.assert_allclose(fit["covariance"], expected, rtol=1e-12, atol=1e-14)


def _verificar_metodo_t165():
    """Críticos t por clúster y congruencia del contraste (T165)."""
    import math
    assert math.isclose(_p_t_bilateral(2.04523, 29), .05, abs_tol=1e-4)
    assert math.isclose(_p_t_bilateral(2.26216, 9), .05, abs_tol=1e-4)
    assert math.isclose(_p_t_bilateral(0., 29), 1., abs_tol=1e-12)
    covariance = [[.04, 0.], [0., .09]]
    normal = contraste_lineal([.2, -.3], covariance, [1, 1])
    student = contraste_lineal([.2, -.3], covariance, [1, 1],
                               reference_distribution="t_clusters", df_clusters=29)
    assert student["reference_distribution"] == "t_clusters" and student["df_clusters"] == 29
    assert student["p"] > normal["p"] and student["p"] <= 1.
    for alternative in ("greater", "less"):
        one_sided = contraste_lineal([.2, -.3], covariance, [1, 1], alternative=alternative,
                                     reference_distribution="t_clusters", df_clusters=29)
        assert 0. <= one_sided["p"] <= 1.
    return 0


def _verificar_cierre_poblacion():
    import duckdb
    from unittest.mock import patch

    with TemporaryDirectory() as temp:
        root = Path(temp)
        db = root / "calendario.duckdb"
        source = root / "evidencia.txt"
        db.write_bytes(b"base de fixture")
        source.write_bytes(b"evidencia de fixture")
        ref = {"path": source.name, "sha256": _hash_archivo(source)}
        historical = root / "informe_historico.html"
        quote = "Synthetic TEST common stock was incorporated in Delaware and remained the same instrument throughout 2010 through 2019."
        historical.write_text("<html><body><h1>Synthetic historical report</h1><p>" + quote + "</p></body></html>", encoding="utf-8")
        historical_ref = {"path": historical.name, "sha256": _hash_archivo(historical),
                          "format": "html", "document_type": "annual_report", "document_date": "2020-02-01",
                          "source_url": "https://example.test/synthetic-historical-report"}
        def historical_review(rejected=False):
            attributes = ("identity", "exclusion") if rejected else ("identity", "instrument", "domicile", "continuity")
            return {"schema_version": 1, "study_period": list(STUDY_PERIOD), "assessed_by": "synthetic fixture",
                    "assessed_at": "2026-11-25", "claims": [
                        {"attribute": attribute, "finding": "Synthetic documentary assessment for regression testing.",
                         "period": list(STUDY_PERIOD), "passages": [{"document": historical_ref, "quote": quote,
                            "locator": {"section": "Synthetic historical report"}}]} for attribute in attributes]}
        ranks = root / "noticias_por_empresa.csv"
        pairs = root / "noticias_por_empresa_e_instrumento.csv"
        identifiers = [f"sec:{number:03d}" for number in range(53)]
        ranks.write_text("empresa,noticias_canonicas\n" + "".join(
            f"{company},100\n" for company in identifiers), encoding="utf-8")
        pairs.write_text("empresa,ticker_historico_propuesto,noticias_canonicas\n" + "".join(
            f"{company},TEST,100\n" for company in identifiers), encoding="utf-8")
        ranking = root / "ranking_manifest.json"
        write_json(ranking, {"start": STUDY_PERIOD[0], "end": STUDY_PERIOD[1], "mapping_revision": "mapping_v1",
                             "database": db.name, "database_sha256": _hash_archivo(db),
                             "ranked_companies": 53, "ranked_pairs": 53,
                             "rankings": {path.name: _hash_archivo(path) for path in (ranks, pairs)}})
        evidence = root / "candidatas.json"
        dossiers = {company: {"identity_status": "verified", "price_status": "complete", "ticker": "TEST",
                              "domicile": "US", "instrument_kind": "common_stock",
                              "identity_evidence": [historical_ref], "price_evidence": [ref], "coverage": 1.0,
                              "historical_review": historical_review()}
                    for company in identifiers}
        dossiers[identifiers[0]].update(identity_status="rejected", reason="Ficha de descarte",
                                       historical_review=historical_review(rejected=True))
        first_pending = dossiers.pop(identifiers[1])
        inputs = root / "insumos.json"
        write_json(inputs, {"lm": ref, "finbert": {"id": "ProsusAI/finbert", "revision": "fixture", "files": [ref]},
                            "benchmark_spy": {"raw": ref}})
        dates = [date(2010, 1, 1) + timedelta(days=index) for index in range(20)]
        prices = root / "precios.csv"
        header = ("instrument_id", "session", "open", "close", "instrument_kind", "adjustment_policy", "source_ref")
        with prices.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(header)
            for company in identifiers + ["SPY"]:
                length = 18 if company == identifiers[2] else 19
                for day in dates[:length]:
                    writer.writerow((company, day, 100, 101, "benchmark" if company == "SPY" else "equity",
                                     "total_return_adjusted_same_factor_ohlc", ref["sha256"]))
        def execute(name):
            return cerrar_poblacion_estudio(
                ranking, evidence, prices, inputs, ExecutionContext(name, root / name, Event(), lambda _: None))
        with patch(f"{__name__}._calendario_xnys", return_value=([(day, None, None) for day in dates], "fixture")):
            write_json(evidence, {"companies": dossiers})
            preflight_ctx = ExecutionContext("preflight", root, Event(), lambda _: None)
            preflight = verificar_expedientes(evidence, root / "preflight.json", ranking, preflight_ctx)
            assert preflight["status"] == "complete" and preflight["counts"] == {
                "ready_to_include": 51, "ready_to_exclude": 1, "pending": 0}
            assert preflight["candidates"][identifiers[0]]["status"] == "ready_to_exclude"
            assert preflight["candidates"][identifiers[0]]["missing"] == []
            assert preflight["candidates"][identifiers[2]]["status"] == "ready_to_include"
            assert identifiers[1] not in preflight["candidates"]
            del dossiers[identifiers[3]]["identity_evidence"]
            write_json(evidence, {"companies": dossiers})
            no_identity = verificar_expedientes(evidence, root / "preflight_no_identity.json", ranking, preflight_ctx)
            assert no_identity["counts"] == {"ready_to_include": 50, "ready_to_exclude": 1, "pending": 1}
            assert "identity_evidence_missing_or_invalid" in no_identity["candidates"][identifiers[3]]["missing"]
            dossiers[identifiers[3]]["identity_evidence"] = [historical_ref]
            dossiers[identifiers[4]]["domicile"] = ""
            write_json(evidence, {"companies": dossiers})
            no_domicile = verificar_expedientes(evidence, root / "preflight_no_domicile.json", ranking, preflight_ctx)
            assert "domicile_missing" in no_domicile["candidates"][identifiers[4]]["missing"]
            assert no_domicile["candidates"][identifiers[4]]["status"] == "pending"
            dossiers[identifiers[4]]["domicile"] = "US"
            dossiers[identifiers[5]] = None
            write_json(evidence, {"companies": dossiers})
            invalid_dossier = verificar_expedientes(evidence, root / "preflight_invalid.json", ranking, preflight_ctx)
            assert invalid_dossier["counts"]["pending"] >= 1
            assert invalid_dossier["candidates"][identifiers[5]]["status"] == "pending"
            dossiers[identifiers[5]] = json.loads(json.dumps(first_pending))
            write_json(evidence, {"companies": dossiers})
            blocked = execute("blocked")
            assert blocked["status"] == "blocked" and blocked["eligible_count"] == 50
            assert blocked["blockers"] == ["unresolved_higher_ranked_candidates"]
            assert not (root / "blocked" / "poblacion_congelada.json").exists()
            dossiers[identifiers[1]] = first_pending
            write_json(evidence, {"companies": dossiers})
            done = execute("complete")
            frozen = leer_config_cientifica(Path(done["population"]))
            selection = [row["company_id"] for row in frozen["companies"]]
            assert selection == [identifiers[1], *identifiers[3:52]]
            assert all(row["coverage"] == .95 for row in frozen["companies"])
            report = leer_config_cientifica(Path(done["report"]))
            assert report["reviews"][2]["reason"] == "coverage_below_95_percent"
            assert report["reviews"][2]["coverage"] == .90
            assert report["frozen_sha256"] == _hash_archivo(Path(done["population"]))
            with Path(frozen["prices"]["path"]).open(encoding="utf-8", newline="") as stream:
                output = list(csv.DictReader(stream))
            assert len(output) == 51 * 19
            assert {row["instrument_id"] for row in output} == set(selection) | {"SPY"}
            imported = root / "cotizaciones.duckdb"
            with closing(duckdb.connect(str(imported))) as con:
                con.execute(BASE_DDL)
            price_ctx = ExecutionContext("prices", root / "load-prices", Event(), lambda _: None)
            result = importar_precios(imported, Path(frozen["prices"]["path"]), price_ctx, frozen["prices"]["revision"])
            assert result["rows"] == len(output)
            assert result["source_sha256"] == frozen["prices"]["sha256"]
            assert leer_poblacion_definitiva(Path(done["population"])) == frozen
            original_prices = prices.read_bytes()
            with prices.open(encoding="utf-8", newline="") as stream:
                records = list(csv.DictReader(stream))
            with prices.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=header)
                writer.writeheader()
                writer.writerows(row for row in records if row["instrument_id"] != "SPY" or row["session"] == str(dates[0]))
            assert execute("spy-incomplete")["status"] == "blocked", "Se aceptó SPY con una sola sesión."
            prices.write_bytes(original_prices)
            # Una inclusión o exclusión anterior no puede apoyarse solo en una ficha.
            accepted_review = dossiers[identifiers[1]].pop("historical_review")
            write_json(evidence, {"companies": dossiers})
            assert execute("legacy-inclusion")["status"] == "blocked"
            dossiers[identifiers[1]]["historical_review"] = accepted_review
            rejected_review = dossiers[identifiers[0]].pop("historical_review")
            write_json(evidence, {"companies": dossiers})
            assert execute("legacy-exclusion")["status"] == "blocked"
            dossiers[identifiers[0]]["historical_review"] = rejected_review
            # Un pasaje inventado no valida un original auténtico.
            accepted_review["claims"][0]["passages"][0]["quote"] = "Invented historical sentence absent from the archived source."
            write_json(evidence, {"companies": dossiers})
            assert execute("invented-passage")["status"] == "blocked"
            invented = verificar_expedientes(evidence, root / "preflight_invented.json", ranking, preflight_ctx)
            invented_case = invented["candidates"][identifiers[1]]
            assert invented["status"] == "blocked" and invented_case["status"] == "pending"
            assert "identity:passage_not_found_in_original" in invented_case["missing"]
            accepted_review["claims"][0]["passages"][0]["quote"] = quote
            write_json(evidence, {"companies": dossiers})
            original_bytes = historical.read_bytes()
            historical.write_bytes(original_bytes + b"altered")
            try:
                leer_poblacion_definitiva(Path(done["population"]))
            except ValueError as error:
                assert "huella" in str(error).lower()
            else:
                raise AssertionError("Se aceptó una fuente histórica modificada tras el cierre.")
            historical.write_bytes(original_bytes)
            original_manifest = root / "originales.json"
            originals = {}
            for company in identifiers + ["SPY"]:
                length = 18 if company == identifiers[2] else 19
                symbol = "SPY" if company == "SPY" else "TEST"
                original = root / f"{company.replace(':', '-')}.json"
                write_json(original, {"chart": {"error": None, "result": [{
                    "meta": {"symbol": symbol, "currency": "USD", "dataGranularity": "1d",
                             "instrumentType": "ETF" if company == "SPY" else "EQUITY",
                             "exchangeTimezoneName": "America/New_York"},
                    "timestamp": [int(datetime(day.year, day.month, day.day, 16, tzinfo=timezone.utc).timestamp())
                                  for day in dates[:length]],
                    "indicators": {"quote": [{"open": [102] * length, "close": [104] * length}],
                                   "adjclose": [{"adjclose": [52] * length}]}
                }]}})
                originals[company] = {"path": original.name, "sha256": _hash_archivo(original), "symbol": symbol}
            write_json(original_manifest, {"window": ["2009-12-01", "2020-02-28"], "series": originals})
            for dossier in dossiers.values():
                dossier.pop("price_status")
                dossier.pop("price_evidence")
            write_json(evidence, {"companies": dossiers})
            source_config = leer_config_cientifica(inputs)
            source_config["benchmark_spy"]["raw"] = originals["SPY"]
            write_json(inputs, source_config)
            archived_result = cerrar_poblacion_estudio(
                ranking, evidence, original_manifest, inputs,
                ExecutionContext("originals", root / "originals", Event(), lambda _: None))
            archived_population = Path(archived_result["population"])
            archive_frozen = leer_poblacion_definitiva(archived_population)
            assert [row["company_id"] for row in archive_frozen["companies"]] == selection
            with Path(archive_frozen["prices"]["path"]).open(encoding="utf-8", newline="") as stream:
                assert all((float(row["open"]), float(row["close"])) == (51, 52)
                           for row in csv.DictReader(stream))
            archived_population.write_bytes(archived_population.read_bytes() + b" ")
            try:
                leer_poblacion_definitiva(archived_population)
            except ValueError as error:
                assert "huella" in str(error)
            else:
                raise AssertionError("Se aceptó una lista congelada modificada.")
            historical_ref["sha256"] = historical_ref["sha256"].upper()
            write_json(evidence, {"companies": dossiers})
            uppercase = cerrar_poblacion_estudio(ranking, evidence, original_manifest, inputs,
                ExecutionContext("uppercase-digest", root / "uppercase-digest", Event(), lambda _: None))
            assert leer_poblacion_definitiva(Path(uppercase["population"]))["companies"]
            upper_preflight = verificar_expedientes(evidence, root / "preflight_upper.json", ranking, preflight_ctx)
            assert upper_preflight["status"] == "complete"
            assert upper_preflight["candidates"][identifiers[1]]["status"] == "ready_to_include"
            ranks.write_text("empresa,noticias_canonicas\n", encoding="utf-8")
            try:
                execute("manipulated")
            except ValueError as error:
                assert "Huella incorrecta" in str(error)
            else:
                raise AssertionError("Se aceptó una clasificación alterada.")
    return 0



def verificar_sistema(suite: str) -> int:
    if suite == "poblacion":
        return _verificar_cierre_poblacion()
    if suite == "e2e":
        for verifier in (_verificar_volumen_e2e, _verificar_importacion_sesiones,
                         _verificar_importacion_cobertura, _verificar_respaldo_y_cancelacion_qwen,
                         _verificar_catalogo_multiclase_t147, _verificar_referencia_obsoleta_t147,
                         _verificar_proyeccion_lexica_t147, _verificar_extremos_precio_t147):
            result = verifier()
            assert result == 0 or (isinstance(result, dict) and result.get("status") == "passed")
        return 0
    if suite == "ridge":
        return _verificar_ridge()
    if suite == "publicacion":
        return _verificar_publicacion_cientifica()
    if suite == "aceptacion":
        ctx = ExecutionContext(uuid4().hex, DEFAULT_WORK_ROOT / "runs" / uuid4().hex, Event(), print)
        result = ejecutar_aceptacion(ctx)
        print(result["report_path"])
        return 0 if result["status"] == "complete" else 2
    if suite == "ciencia":
        import math
        import numpy as np
        _verificar_orden_hac_t167()
        _verificar_covarianza_t163()
        _verificar_metodo_t165()
        a = contraste_lineal([.2, -.3], [[.04, 0], [0, .09]], [1, 1])
        b = contraste_lineal([.2, -.3], [[.04, .03], [.03, .09]], [1, 1])
        assert math.isclose(a["estimate"], -.1) and math.isclose(a["variance"], .13)
        assert math.isclose(b["variance"], .19)
        scaled = contraste_lineal([.4, -1.2], [[.16, .24], [.24, 1.44]], [.5, .25])
        assert math.isclose(scaled["estimate"], b["estimate"]) and math.isclose(scaled["variance"], .19)
        non_psd = [[1.0, 0.0], [0.0, -0.2]]
        try:
            contraste_lineal([1.0, 1.0], non_psd, [1.0, 0.0])
        except ValueError as error:
            assert "semidefinida positiva" in str(error)
        else:
            raise AssertionError("Se aceptó covarianza no PSD sin ajuste")
        clipped = contraste_lineal([1.0, 1.0], non_psd, [1.0, 0.0], covariance_adjustment="clip_eigenvalues_to_zero")
        assert clipped["covariance_adjustment"]["adjusted"] is True
        assert clipped["covariance_adjustment"]["negative_eigenvalues"] == 1
        assert clipped["status"] == "complete" and clipped["variance"] >= 0
        # La varianza publicada debe reconstruirse con la matriz efectiva, no con la original.
        c = np.asarray([1.0, 0.5])
        raw = np.asarray([[1.0, 0.3], [0.3, -0.2]])
        weighted = contraste_lineal([0.2, -0.3], raw, c, covariance_adjustment="clip_eigenvalues_to_zero")
        effective = np.asarray(weighted["covariance_adjustment"]["covariance"])
        assert math.isclose(float(c @ effective @ c), weighted["variance"], rel_tol=1e-12)
        assert not math.isclose(float(c @ raw @ c), weighted["variance"], rel_tol=1e-6)
        with np.errstate(over="ignore", invalid="ignore"):
            overflow = contraste_lineal([1e200], [[1e200]], [1e200], covariance_adjustment="clip_eigenvalues_to_zero")
        assert overflow["status"] == "blocked" and overflow["se"] is None
        x = np.column_stack((np.ones(5), np.arange(-2., 3.)))
        fit_known = _estimar_ols(x, np.array([-4., 0., 1., 4., 4.]), "classic", None)
        assert np.allclose(fit_known["beta"], [1, 2])
        assert np.allclose(fit_known["covariance"], [[4 / 15, 0], [0, 2 / 15]])
        cross_x = np.array([[1., i / 10] for i in range(12)])
        cross_y = np.array([.1 + .2 * i + (i % 3) * .03 for i in range(12)])
        company_groups, date_groups = [i // 4 for i in range(12)], [i % 4 for i in range(12)]
        vc = np.asarray(_estimar_ols(cross_x, cross_y, "cluster_company", company_groups)["covariance"])
        vd = np.asarray(_estimar_ols(cross_x, cross_y, "cluster_company", date_groups)["covariance"])
        vi = np.asarray(_estimar_ols(cross_x, cross_y, "hc1", None)["covariance"])
        vtwo = _estimar_ols(cross_x, cross_y, "cluster_two_way", list(zip(company_groups, date_groups)))["covariance"]
        assert np.allclose(vtwo, vc + vd - vi)
        simplex = np.array([[1, i / 20, (i % 3) / 10, 1 - i / 20 - (i % 3) / 10] for i in range(8)])
        try:
            _estimar_ols(simplex, np.arange(8.), "hc1", None)
        except StageError as error:
            assert error.code == "E_MATRIX_SINGULAR"
        else:
            raise AssertionError("El simplex con intercepto no se declaró singular")
        try:
            _estimar_ols(np.ones((6, 2)), np.arange(6.), "hc1", None)
        except StageError as error:
            assert error.status == Status.BLOCKED
        else:
            raise AssertionError("Se aceptó una matriz singular")
        for function in (construir_panel, analizar_asociaciones, entrenar_ridge):
            try:
                function(Path("no_existe.duckdb"), "m", ExecutionContext("test", Path(gettempdir()), Event(), lambda _: None))
            except StageError as error:
                assert error.code == "E_CONFIG_PENDING"
            else:
                raise AssertionError("La decisión científica ausente no bloquea")
        with TemporaryDirectory(prefix="tfm-ciencia-v144-") as temporary:
            import duckdb
            root = Path(temporary)
            db = root / "panel.duckdb"
            ctx = lambda name: ExecutionContext(name, root / name, Event(), lambda _: None)
            with closing(duckdb.connect(str(db))) as con:
                con.execute(BASE_DDL)
                con.execute("INSERT INTO companies VALUES ('c','Acme','catalog','fixture')")
                con.execute("INSERT INTO measurements VALUES ('lm','loughran_mcdonald','fixture','fixture','{}','fixture')")
                for nid, tokens, pos in (("a", 2, 1), ("b", 100, 0)):
                    con.execute("INSERT INTO news VALUES (?,? ,NULL,'source',NULL,NULL,'2020-01-02T14:29:00Z','fixture',1)", [nid, nid])
                    con.execute("INSERT INTO assignments VALUES (?,'c',NULL,NULL,'fixture','accepted')", [nid])
                    con.execute("INSERT INTO news_sessions VALUES (?,'c','mapping_v1','2020-01-02','fixture','mapped',NULL)", [nid])
                    con.execute("INSERT INTO sentiment VALUES (?,'c','lm','neutral',?,0,?,?,0,?,'scored',false,NULL)", [nid, pos / tokens, 1 - pos / tokens, pos, tokens])
                con.execute("CREATE TABLE coverage_evidence (coverage_revision VARCHAR,company_id VARCHAR,session DATE,status VARCHAR,source_ref VARCHAR,PRIMARY KEY(coverage_revision,company_id,session))")
                con.execute("INSERT INTO coverage_evidence VALUES ('cov','c','2020-01-02','complete','fixture-source'),('cov','c','2020-01-03','complete','fixture-source')")
            config = {"confirmed": True, "decision_revision": "D08-fixture", "purpose": "synthetic", "aggregation": "title_mean",
                      "mapping_revision": "mapping_v1", "price_revision": "fixture", "coverage_revision": "cov",
                      "company_ids": ["c"], "start": "2020-01-02", "end": "2020-01-03", "calendar_id": "XNYS",
                      "adjustment_policy": "unadjusted", "return_kind": "simple", "coverage_policy": "require_complete"}
            with closing(duckdb.connect(str(db))) as con:
                con.execute("UPDATE news_sessions SET entry_session='2020-01-03' WHERE news_id='a'")
            try:
                construir_panel(db, "lm", ctx("legacy-invalid"), config=config)
            except StageError as error:
                assert error.code == "E_INVARIANT" and "D05" in str(error)
            else:
                raise AssertionError("El panel aceptó una sesión heredada incompatible con D05.")
            with closing(duckdb.connect(str(db))) as con:
                con.execute("UPDATE news_sessions SET entry_session='2020-01-02' WHERE news_id='a'")
            mean = construir_panel(db, "lm", ctx("mean"), config=config)
            with closing(duckdb.connect(str(db), read_only=True)) as con:
                rows = con.execute("SELECT entry_session,positive_indicator,news_count,coverage_status FROM aggregates WHERE measurement_id='lm' ORDER BY entry_session").fetchall()
                assert len(rows) == 2 and math.isclose(rows[0][1], .25) and rows[0][2] == 2
                assert rows[1][1] == 0 and rows[1][2] == 0 and rows[1][3] == "no_news"
            with closing(duckdb.connect(str(db))) as con:
                con.execute("UPDATE news_sessions SET status='pending'")
            pending_map = construir_panel(db, "lm", ctx("pending-mapping"), config=config)
            assert pending_map["coverage_counts"] == {"temporal_gap": 2}
            with closing(duckdb.connect(str(db))) as con:
                assert con.execute("SELECT count(*) FROM aggregates WHERE positive_indicator IS NOT NULL").fetchone()[0] == 0
                con.execute("UPDATE news_sessions SET status='mapped'")
                con.execute("INSERT INTO news VALUES ('outside','Outside',NULL,'source',NULL,'2021-01-04',NULL,'day',1)")
                con.execute("INSERT INTO assignments VALUES ('outside','c',NULL,NULL,'fixture','accepted')")
            outside = construir_panel(db, "lm", ctx("outside-period"), config=config)
            assert outside["coverage_counts"] == {"complete": 1, "no_news": 1}
            pooled = construir_panel(db, "lm", ctx("pooled"), config={**config, "aggregation": "pooled_tokens"})
            assert mean["aggregate_revision"] != pooled["aggregate_revision"]
            with closing(duckdb.connect(str(db), read_only=True)) as con:
                assert math.isclose(con.execute("SELECT positive_indicator FROM aggregates WHERE entry_session='2020-01-02'").fetchone()[0], 1 / 102)
            construir_panel(db, "lm", ctx("unknown"), config={**config, "coverage_revision": None})
            with closing(duckdb.connect(str(db), read_only=True)) as con:
                assert con.execute("SELECT positive_indicator,coverage_status FROM aggregates WHERE entry_session='2020-01-03'").fetchone() == (None, "unknown")
            construir_panel(db, "lm", ctx("observed-only"), config={**config, "coverage_revision": None, "coverage_policy": "observed_news_only"})
            with closing(duckdb.connect(str(db), read_only=True)) as con:
                observed = con.execute("SELECT entry_session,coverage_status,eligibility_status,positive_indicator FROM aggregates ORDER BY entry_session").fetchall()
                assert observed[0][1:3] == ("unknown", "eligible_observed") and math.isclose(observed[0][3], .25)
                assert observed[1][1:] == ("unknown", "incomplete", None)
            # V14: extremos del calendario, no vigésima cotización disponible.
            end20 = _calendario_xnys(date(2020, 1, 2), date(2020, 3, 2))[0][19][0]
            with closing(duckdb.connect(str(db))) as con:
                con.execute("INSERT INTO prices VALUES ('fixture','c','2020-01-02','equity',100,102,1000,'unadjusted','fixture')")
            construir_panel(db, "lm", ctx("missing20"), config=config)
            with closing(duckdb.connect(str(db))) as con:
                r = con.execute("SELECT r_1,r_20,end_20 FROM panel WHERE entry_session='2020-01-02'").fetchone()
                assert math.isclose(r[0], .02) and r[1] is None and r[2] == end20
                con.execute("INSERT INTO prices VALUES ('fixture','c',?,'equity',100,110,1000,'incompatible','fixture')", [end20])
            construir_panel(db, "lm", ctx("bad-adjustment"), config=config)
            with closing(duckdb.connect(str(db))) as con:
                assert con.execute("SELECT r_20 FROM panel WHERE entry_session='2020-01-02'").fetchone()[0] is None
                prices_before = con.execute("SELECT * FROM prices WHERE price_revision='fixture' ORDER BY session").fetchall()
            invalid_price = root / "invalid_price.csv"
            invalid_price.write_text("instrument_id,session,open,close\nc,2020-01-02,100,nan\n", encoding="utf-8")
            try:
                importar_precios(db, invalid_price, ctx("invalid-price"), price_revision="fixture")
            except ValueError:
                pass
            else:
                raise AssertionError("Un precio no finito fue aceptado")
            with closing(duckdb.connect(str(db))) as con:
                assert con.execute("SELECT * FROM prices WHERE price_revision='fixture' ORDER BY session").fetchall() == prices_before
                # Fixture de regresión con variación y errores no degenerados.
                con.execute("DELETE FROM aggregates")
                con.execute("DELETE FROM panel")
                for i in range(40):
                    day = date(2020, 1, 2) + timedelta(days=i)
                    pos, neg = (i % 5) / 20, (i % 7) / 25
                    y = .01 + .2 * pos - .3 * neg + .003 * ((i % 3) - 1)
                    con.execute("INSERT INTO aggregates VALUES ('fit','c',?,'lm',?,?,0.5,1,'complete','eligible')", [day, pos, neg])
                    con.execute("INSERT INTO panel VALUES ('fit','c',?,'lm',?,?,?,?,NULL)", [day, day, day, y, y * 1.2 if i < 39 else None])
                fit_config = {**config, "input_sha256": _huella_insumos_panel(con, "lm", config)}
                con.execute("INSERT OR REPLACE INTO scientific_panels VALUES ('lm',?,?)", [json.dumps(fit_config), _huella_panel(con, "lm")])
            method = {"confirmed": True, "decision_revision": "D10-fixture", "purpose": "synthetic", "estimator": "ols",
                      "covariance": "hc1", "fixed_effects": "none", "controls": [], "benchmark": "none", "targets": ["r_1"],
                      "delta_positive": 1, "delta_negative": 1, "alternative": "two_sided", "alpha": .05,
                      "multiplicity": "bonferroni", "reference_distribution": "normal", "panel_decision_revision": "D08-fixture", "min_clusters": 2,
                      "sample_policy": "common", "increment_policy": "report_extrapolation", "coverage_policy": "require_complete"}
            fitted = analizar_asociaciones(db, "lm", ctx("fit"), config=method)
            assert fitted["results"]["r_1"]["n"] == 40
            fit = fitted["results"]["r_1"]
            with closing(duckdb.connect(str(db))) as con:
                membership_rows = con.execute("SELECT * FROM aggregate_membership").fetchall()
                con.execute("DELETE FROM aggregate_membership")
                try:
                    _estado_panel(con, "lm")
                except StageError as error:
                    assert error.code == "E_INVARIANT"
                else:
                    raise AssertionError("Se perdió la pertenencia de noticias sin invalidar el panel")
                con.executemany("INSERT INTO aggregate_membership VALUES (?,?,?,?,?)", membership_rows)
            assert len(fit["covariance"]) == 3 and fit["rank"] == 3
            assert math.isclose(fit["contrast"]["variance"], fit["covariance"][1][1] + fit["covariance"][2][2] + 2 * fit["covariance"][1][2])
            common = analizar_asociaciones(db, "lm", ctx("common-targets"), config={**method, "targets": ["r_1", "r_20"]})
            assert common["n"] == {"r_1": 39, "r_20": 39}
            assert common["results"]["r_1"]["support_diagnostics"]["extrapolation"] is True
            with closing(duckdb.connect(str(db))) as con:
                con.execute("INSERT INTO panel SELECT 'duplicate',company_id,entry_session,measurement_id,end_1,end_20,r_1,r_20,r_1_20 FROM panel LIMIT 1")
            try:
                analizar_asociaciones(db, "lm", ctx("duplicate-join"), config=method)
            except StageError as error:
                assert error.code == "E_INVARIANT"
            else:
                raise AssertionError("Claves duplicadas permitieron regresión")
            with closing(duckdb.connect(str(db))) as con:
                con.execute("DELETE FROM panel WHERE panel_revision='duplicate'")
            with closing(duckdb.connect(str(db))) as con:
                con.execute("UPDATE panel SET r_1=.99 WHERE entry_session='2020-01-02'")
            try:
                analizar_asociaciones(db, "lm", ctx("tampered-panel"), config=method)
            except StageError as error:
                assert error.code == "E_INVARIANT"
            else:
                raise AssertionError("Un panel manipulado permitió inferencia")
        return 0
    if suite == "medicion":
        import duckdb
        import math

        # V34: matriz calculada a mano; clases fijas, incluso sin predicciones.
        metric = metricas_sentimiento(["positive", "positive", "negative", "neutral"],
                                     ["positive", "positive", "negative", "negative"])
        assert metric["confusion_matrix"] == [[2, 0, 0], [0, 1, 0], [0, 1, 0]]
        assert math.isclose(metric["macro_f1"], 5 / 9)
        assert metric["f1_by_class"] == {"positive": 1.0, "negative": 2 / 3, "neutral": 0.0}
        assert metricas_sentimiento([], [])["macro_f1"] is None
        assert metricas_sentimiento(["positive"], ["positive"])["absent_reference_classes"] == ["negative", "neutral"]
        assert _probabilidades_finbert([.2, .5, .3], {0: "neutral", 1: "negative", 2: "positive"}) == {
            "neutral": .2, "negative": .5, "positive": .3}
        for labels in ({0: "LABEL_0", 1: "LABEL_1", 2: "LABEL_2"},
                       {0: "positive", 1: "positive", 2: "neutral"}):
            try:
                _probabilidades_finbert([.2, .5, .3], labels)
            except ValueError:
                pass
            else:
                raise AssertionError("FinBERT aceptó etiquetas desconocidas o repetidas")
        with TemporaryDirectory(prefix="tfm-medicion-") as temporary:
            root = Path(temporary)
            db = root / "work.duckdb"
            with closing(duckdb.connect(str(db))) as con:
                con.execute(BASE_DDL)
                con.execute("INSERT INTO companies VALUES ('c','Company','catalog','fixture')")
                for i, title in enumerate(("Strong gains", "Profit growth", "Loss warning", "Update today", "!!!", "")):
                    con.execute("INSERT INTO news VALUES (?,?,NULL,'source',NULL,NULL,NULL,'unknown',1)", [f"n{i}", title])
                    con.execute("INSERT INTO assignments VALUES (?,'c',NULL,NULL,'catalog','accepted')", [f"n{i}"])
            dictionary = root / "dictionary.csv"
            dictionary.write_text("Word,Positive,Negative\ngains,2009,0\nprofit,2009,0\nloss,0,2009\n", encoding="utf-8")
            context = lambda name: ExecutionContext(name, root / name, Event(), lambda _: None)
            result = aplicar_sentimiento_diccionario(db, dictionary, context("dict"))
            scored = Path(result["database_path"])
            with closing(duckdb.connect(str(scored), read_only=True)) as con:
                assert con.execute("SELECT count(*) FROM sentiment_titles").fetchone()[0] == 4
                assert con.execute("SELECT count(*) FROM sentiment WHERE status='not_scored'").fetchone()[0] == 2
                assert con.execute("SELECT count(*) FROM sentiment WHERE status='not_scored' AND p_neutral IS NULL").fetchone()[0] == 2
            other = root / "other.csv"
            other.write_text("word,sentiment\ngains,negative\n", encoding="utf-8")
            changed = aplicar_sentimiento_diccionario(db, other, context("dict2"))
            assert changed["measurement_id"] != result["measurement_id"], "El recurso debe identificar la medición"
            for name, payload in (("empty", "Word,Positive,Negative\n"),
                                  ("nan", "Word,Positive,Negative\ngains,nan,0\n"),
                                  ("wrong", "word,unknown\ngains,positive\n")):
                bad_dict = root / (name + ".csv")
                bad_dict.write_text(payload, encoding="utf-8")
                try:
                    aplicar_sentimiento_diccionario(db, bad_dict, context(name))
                except ValueError:
                    pass
                else:
                    raise AssertionError("Se aceptó un diccionario vacío o inválido: " + name)
            removed = root / "removed.csv"
            removed.write_text("Word,Positive,Negative\ngains,2009,0\nloss,0,-2020\n", encoding="utf-8")
            removal_result = aplicar_sentimiento_diccionario(db, removed, context("removed-words"))
            assert removal_result["positive_words"] == 1 and removal_result["negative_words"] == 0
            report = evaluar_mediciones(scored, [result["measurement_id"]], context("quality"))
            assert report["reference_evaluation"] == "not_measured"
            assert report["measurements"][0]["scored_titles"] == 4
            assert report["measurements"][0]["unscored_eligible_titles"] == 1
            assert report["measurements"][0]["scale"] == "lexical_frequency"
            assert report["measurements"][0]["invalid_rows"] == 0
            pilot_db = root / "pilot_work.duckdb"
            shutil.copyfile(scored, pilot_db)
            pilot = preparar_anotacion(pilot_db, "protocol-v1", "pilot", 2, 42, context("pilot"))
            final_after_pilot = preparar_anotacion(pilot_db, "protocol-v1", "evaluation", 2, 42, context("after-pilot"))
            pilot_keys = {i["news_id"] for i in json.loads(pilot.path.read_bytes())["items"]}
            final_keys = {i["news_id"] for i in json.loads(final_after_pilot.path.read_bytes())["items"]}
            assert not pilot_keys & final_keys, "Piloto y evaluación final deben ser disjuntos"
            batch = preparar_anotacion(scored, "protocol-v1", "evaluation", 4, 42, context("batch"))
            manifest = json.loads(batch.path.read_bytes())
            template = Path(manifest["template"]["path"])
            with template.open(encoding="utf-8", newline="") as stream:
                items = list(csv.DictReader(stream))
            assert len(items) == 4 and all(not r["label"] for r in items)
            assert not {"prediction", "price", "sentiment"} & items[0].keys()
            def filled(name, labels):
                path = root / (name + ".csv")
                with path.open("w", newline="", encoding="utf-8") as stream:
                    writer = csv.DictWriter(stream, fieldnames=list(items[0]))
                    writer.writeheader()
                    for item, label in zip(items, labels):
                        writer.writerow({**item, "label": label})
                return path
            labels = ["positive", "positive", "negative", "neutral"]
            a = filled("a", labels)
            imported = importar_anotaciones(scored, batch, a, "a", context("import-a"))
            assert imported["imported"] == 4 and imported["omitted"] == 0
            alien = root / "alien.csv"
            alien.write_text(a.read_text(encoding="utf-8").replace(manifest["batch_id"], "foreign-batch", 1), encoding="utf-8")
            try:
                importar_anotaciones(scored, batch, alien, "alien-evaluator", context("alien-import"))
            except ValueError:
                pass
            else:
                raise AssertionError("Se aceptaron IDs de ítem con un batch_id ajeno")
            with closing(duckdb.connect(str(scored), read_only=True)) as con:
                assert con.execute("SELECT count(*) FROM annotations").fetchone()[0] == 4
            # V17: lote duplicado o ajeno se rechaza, sin inserciones parciales.
            for bad, evaluator in ((a, "a"), (filled("invalid", labels[:3] + ["invented"]), "bad")):
                try:
                    importar_anotaciones(scored, batch, bad, evaluator, context("rejected"))
                except ValueError:
                    pass
                else:
                    raise AssertionError("Se aceptó una importación inválida")
            incomplete = evaluar_anotaciones(scored, batch, ("a", "b"), [result["measurement_id"]], context("incomplete"))
            assert incomplete["status"] == "blocked" and incomplete["metrics"] is None
            b = filled("b", labels[:3] + ["positive"])
            importar_anotaciones(scored, batch, b, "b", context("import-b"))
            pending = evaluar_anotaciones(scored, batch, ("a", "b"), [result["measurement_id"]], context("pending"))
            assert pending["status"] == "blocked" and pending["agreement"]["observed"] == .75
            item = items[-1]
            adjudicar(scored, "protocol-v1", manifest["batch_id"], item["news_id"], item["company_id"],
                      "neutral", "Reference adjudication", context("adjudicate"))
            evaluated = evaluar_anotaciones(scored, batch, ("a", "b"), [result["measurement_id"]], context("evaluated"))
            assert evaluated["status"] == "complete" and evaluated["metrics"][result["measurement_id"]]["n"] == 4
            reference = {"path": evaluated["report_path"], "sha256": evaluated["report_sha256"], "schema_version": 1,
                         "producer_run_id": "evaluated", "status": "complete"}
            with closing(duckdb.connect(str(scored), read_only=True)) as con:
                assert _validar_referencia_analisis(con, reference, result["measurement_id"], "protocol-v1") == reference
                for name, changes, mid in (("pilot-reference", {"phase": "pilot"}, result["measurement_id"]),
                                           ("incomplete-reference", {"status": "blocked"}, result["measurement_id"]),
                                           ("different-measurement", {}, "other-measurement")):
                    bad_path = root / (name + ".json")
                    payload = {**json.loads(Path(evaluated["report_path"]).read_bytes()), **changes}
                    bad_ref = {**reference, "path": str(bad_path), "sha256": write_json(bad_path, payload)}
                    try:
                        _validar_referencia_analisis(con, bad_ref, mid, "protocol-v1")
                    except StageError as error:
                        assert error.status == Status.BLOCKED
                    else:
                        raise AssertionError("Una referencia incompatible pasó el gate de análisis")
            assert evaluar_anotaciones(pilot_db, pilot, ("a", "b"), [result["measurement_id"]], context("pilot-eval"))["status"] == "blocked"
            corrupt_db = root / "corrupt.duckdb"
            shutil.copyfile(scored, corrupt_db)
            with closing(duckdb.connect(str(corrupt_db))) as con:
                con.execute("UPDATE sentiment SET p_positive='NaN'::DOUBLE WHERE measurement_id=? AND news_id=?", [result["measurement_id"], items[0]["news_id"]])
            corrupt = evaluar_anotaciones(corrupt_db, batch, ("a", "b"), [result["measurement_id"]], context("corrupt-evaluation"))
            assert corrupt["status"] == "blocked" and corrupt["metrics"] is None, "La evaluación debe rechazar predicciones corruptas"
            broken = ArtifactRef(batch.path, "0" * 64, batch.schema_version, batch.producer_run_id, batch.status)
            try:
                importar_anotaciones(scored, broken, a, "third", context("tampered"))
            except ValueError:
                pass
            else:
                raise AssertionError("Se aceptó una tanda sin huella válida")
            # Una referencia inválida no debe poder entrar por el formulario manual.
            try:
                registrar_anotacion(scored, "protocol-v1", "manual", "n0", "c", "a", "invented", context("bad-manual"))
            except ValueError:
                pass
            else:
                raise AssertionError("Se aceptó una etiqueta manual inválida")
            # V15/V16: modelo y tokenizador reales diminutos, pesos aleatorios
            # con semilla 42, sin descarga ni pretensión de calidad predictiva.
            import torch
            from transformers import BertConfig, BertForSequenceClassification, BertTokenizerFast
            from unittest.mock import patch
            torch.manual_seed(42)
            model_dir = root / "tiny_model"
            model_dir.mkdir()
            (model_dir / "vocab.txt").write_text(
                "[PAD]\n[UNK]\n[CLS]\n[SEP]\n[MASK]\nstrong\ngains\nprofit\ngrowth\nloss\nwarning\nupdate\ntoday\n!\n", encoding="utf-8")
            tokenizer = BertTokenizerFast(vocab_file=str(model_dir / "vocab.txt"), do_lower_case=True)
            tokenizer.save_pretrained(model_dir)
            config = BertConfig(vocab_size=14, hidden_size=12, num_hidden_layers=1,
                                num_attention_heads=2, intermediate_size=16, num_labels=3,
                                id2label={0: "neutral", 1: "negative", 2: "positive"},
                                hidden_dropout_prob=0, attention_probs_dropout_prob=0)
            BertForSequenceClassification(config).save_pretrained(model_dir)
            model_db = root / "model_source.duckdb"
            shutil.copyfile(scored, model_db)
            with closing(duckdb.connect(str(model_db))) as con:
                for nid, text in (("duplicate", "Strong gains"), ("long", "gains " * 600)):
                    con.execute("INSERT INTO news VALUES (?,?,NULL,'source',NULL,NULL,NULL,'unknown',1)", [nid, text])
                    con.execute("INSERT INTO assignments VALUES (?,'c',NULL,NULL,'catalog','accepted')", [nid])
            initial_hash = _hash_archivo(model_db)
            from transformers import AutoModelForSequenceClassification
            with patch.object(AutoModelForSequenceClassification, "from_pretrained", side_effect=OSError("fixture model unavailable")):
                try:
                    aplicar_sentimiento_finbert(model_db, model_name=str(model_dir), ctx=context("model-failure"))
                except OSError:
                    pass
                else:
                    raise AssertionError("Un fallo del modelo se convirtió en puntuación")
            assert not (context("model-failure").output_dir / "sentimiento.duckdb").exists()
            assert _hash_archivo(model_db) == initial_hash
            with patch.object(torch.cuda, "is_available", return_value=False):
                one = aplicar_sentimiento_finbert(model_db, model_name=str(model_dir), batch_size=1, ctx=context("one"))
                many = aplicar_sentimiento_finbert(model_db, model_name=str(model_dir), batch_size=4, ctx=context("many"))
            assert _hash_archivo(model_db) == initial_hash
            assert one["news"] == 7 and one["unique_texts"] == 6 and one["device"] == "cpu"
            assert one["measurement_id"] == many["measurement_id"]
            with closing(duckdb.connect(one["database_path"], read_only=True)) as con:
                scores_one = con.execute("SELECT news_id,label,p_positive,p_negative,p_neutral FROM sentiment_titles WHERE measurement_id=? ORDER BY news_id", [one["measurement_id"]]).fetchall()
                assert con.execute("SELECT truncated FROM sentiment_titles WHERE measurement_id=? AND news_id='long'", [one["measurement_id"]]).fetchone()[0]
            with closing(duckdb.connect(many["database_path"], read_only=True)) as con:
                scores_many = con.execute("SELECT news_id,label,p_positive,p_negative,p_neutral FROM sentiment_titles WHERE measurement_id=? ORDER BY news_id", [many["measurement_id"]]).fetchall()
            for arow, brow in zip(scores_one, scores_many):
                assert arow[:2] == brow[:2]
                assert all(math.isclose(a, b, abs_tol=1e-6) for a, b in zip(arow[2:], brow[2:]))
            # T183: interrupt after inference, then recover with model execution forbidden.
            resume_ctx = context("resume-checkpoint")
            original_informar = _informar
            def interrupt_save(ctx, done, total, text):
                if text.startswith("Guardado FinBERT"):
                    raise RuntimeError("fixture interruption during save")
                return original_informar(ctx, done, total, text)
            with patch.object(torch.cuda, "is_available", return_value=False):
                with patch(__name__ + "._informar", side_effect=interrupt_save):
                    try:
                        aplicar_sentimiento_finbert(model_db, model_name=str(model_dir), ctx=resume_ctx)
                    except RuntimeError as error:
                        assert "fixture interruption" in str(error)
                    else:
                        raise AssertionError("No se interrumpió el guardado")
                assert not (resume_ctx.output_dir / "sentimiento.duckdb").exists()
                assert list(resume_ctx.output_dir.glob("finbert-*.sqlite"))
                partial = resume_ctx.output_dir / "sentimiento_parcial.duckdb"
                assert partial.is_file()
                with closing(duckdb.connect(str(partial), read_only=True)) as con:
                    saved_progress = con.execute("SELECT completed_news FROM finbert_progress WHERE singleton=1").fetchone()[0]
                    assert saved_progress == one["news"]
                with patch.object(BertForSequenceClassification, "forward",
                                  side_effect=AssertionError("Se repitió inferencia guardada")):
                    recovered = aplicar_sentimiento_finbert(model_db, model_name=str(model_dir), ctx=resume_ctx)
            assert not partial.exists()
            assert recovered["news"] == one["news"]
            with closing(duckdb.connect(recovered["database_path"], read_only=True)) as con:
                recovered_scores = con.execute("SELECT news_id,label,p_positive,p_negative,p_neutral FROM sentiment_titles WHERE measurement_id=? ORDER BY news_id", [one["measurement_id"]]).fetchall()
            for arow, brow in zip(scores_one, recovered_scores, strict=True):
                assert arow[:2] == brow[:2]
                assert all(math.isclose(a, b, abs_tol=1e-6) for a, b in zip(arow[2:], brow[2:]))
            # T181: DEL-only titles remain traceable without a fabricated label,
            # including titles without assignments and entirely unscorable batches.
            zero_db = root / "zero-content.duckdb"
            shutil.copyfile(model_db, zero_db)
            with closing(duckdb.connect(str(zero_db))) as con:
                for table in ("sentiment", "sentiment_titles", "measurements"):
                    con.execute("DELETE FROM " + table)
                for nid, text in (("zero-linked", "\x7f" * 27), ("zero-unlinked", "\x7f" * 21)):
                    con.execute("INSERT INTO news VALUES (?,?,NULL,'source',NULL,NULL,NULL,'unknown',1)", [nid, text])
                con.execute("INSERT INTO assignments VALUES ('zero-linked','c',NULL,NULL,'catalog','accepted')")
            for batch_size in (1, 4):
                with patch.object(torch.cuda, "is_available", return_value=False):
                    zero = aplicar_sentimiento_finbert(zero_db, model_name=str(model_dir), batch_size=batch_size,
                                                       ctx=context(f"zero-{batch_size}"))
                assert zero["news"] == one["news"] + 2 and zero["unscored_titles"] == 2
                with closing(duckdb.connect(zero["database_path"], read_only=True)) as con:
                    assert con.execute("SELECT count(*) FROM sentiment_titles WHERE news_id LIKE 'zero-%'").fetchone()[0] == 0
                    assert con.execute("SELECT count(*) FROM sentiment_unscored_titles").fetchone()[0] == 2
                    assert con.execute("SELECT status,reason,label,p_positive,p_negative,p_neutral,token_count FROM sentiment WHERE news_id='zero-linked'").fetchone() == (
                        "not_scored", "title_zero_content_tokens", None, None, None, None, 0)
                    _validar_mediciones_publicables(con, {r[0] for r in con.execute("SHOW TABLES").fetchall()})
                exported_zero = root / f"zero-{batch_size}.csv"
                assert exportar_sentimiento(Path(zero["database_path"]), exported_zero, measurement_id=zero["measurement_id"])["rows"] == one["export_rows"] + 2
                with exported_zero.open(encoding="utf-8-sig", newline="") as stream:
                    no_scores = [r for r in csv.DictReader(stream) if r["news_id"].startswith("zero-")]
                assert len(no_scores) == 2 and all(r["status"] == "not_scored" and not r["p_neutral"] for r in no_scores)
                quality_zero = evaluar_mediciones(Path(zero["database_path"]), [zero["measurement_id"]], context(f"zero-quality-{batch_size}"))
                assert quality_zero["status"] == "complete" and quality_zero["measurements"][0]["unscored_titles"] == 2
            with closing(duckdb.connect(zero["database_path"])) as con:
                con.execute("UPDATE sentiment_unscored_titles SET input_sha256='altered' WHERE news_id='zero-linked'")
            corrupted_zero = evaluar_mediciones(Path(zero["database_path"]), [zero["measurement_id"]], context("corrupt-zero"))
            assert corrupted_zero["status"] == "blocked"
            with closing(duckdb.connect(zero["database_path"], read_only=True)) as con:
                try:
                    _validar_mediciones_publicables(con, {r[0] for r in con.execute("SHOW TABLES").fetchall()})
                except StageError:
                    pass
                else:
                    raise AssertionError("Se publicó un no puntuable con texto alterado")
            only_zero_db = root / "only-zero.duckdb"
            with closing(duckdb.connect(str(only_zero_db))) as con:
                con.execute(BASE_DDL)
                con.execute("INSERT INTO companies VALUES ('c','Company','catalog','fixture')")
                for nid, text in (("only-linked", "\x7f" * 27), ("only-unlinked", " \x7f\u00a0")):
                    con.execute("INSERT INTO news VALUES (?,?,NULL,'source',NULL,NULL,NULL,'unknown',1)", [nid, text])
                con.execute("INSERT INTO assignments VALUES ('only-linked','c',NULL,NULL,'catalog','accepted')")
            with patch.object(torch.cuda, "is_available", return_value=False), patch.object(
                    BertForSequenceClassification, "forward", side_effect=AssertionError("Modelo llamado sin contenido")):
                only_zero = aplicar_sentimiento_finbert(only_zero_db, model_name=str(model_dir), ctx=context("only-zero"))
            assert only_zero["news"] == only_zero["unscored_titles"] == 2 and only_zero["distribution"] == {}
            with closing(duckdb.connect(only_zero["database_path"], read_only=True)) as con:
                _validar_mediciones_publicables(con, {r[0] for r in con.execute("SHOW TABLES").fetchall()})
            compare = evaluar_mediciones(Path(one["database_path"]), None, context("compare"))
            assert compare["comparisons"][0]["common_titles"] == 4
            assert compare["comparisons"][0]["interpretation"] == "agreement_not_accuracy"
            assert compare["predictive_performance"] is None
            # Regresión e2e: las bases reales de comparación tienen dos métodos.
            exported = exportar_sentimiento(Path(one["database_path"]), root / "finbert.csv", measurement_id=one["measurement_id"])
            assert exported["rows"] == one["export_rows"]
            lexical_export = exportar_sentimiento(scored, root / "lexical.csv", measurement_id=result["measurement_id"])
            assert lexical_export["rows"] == 6
            with (root / "lexical.csv").open(encoding="utf-8-sig", newline="") as stream:
                exported_rows = list(csv.DictReader(stream))
            assert sum(r["status"] == "not_scored" and bool(r["reason"]) for r in exported_rows) == 2
        return 0
    if suite == "integracion":
        # Integración de preprocesamiento y carga; P07-P12 científicos quedan fuera.
        for component in ("limpieza", "tratamientos", "duckdb"):
            component_result = verificar_sistema(component)
            assert component_result == 0 or (isinstance(component_result, dict) and
                                             component_result.get("status") == "passed")
        with TemporaryDirectory(prefix="tfm-ciencia-") as temporary:
            root = Path(temporary)
            flow = _flujo_tratamientos_sintetico(root)
            load_ctx = ExecutionContext("load", root / "load", Event(), lambda _: None)
            first = cargar_datos_validados(flow["manifest"], flow["normalizacion"], load_ctx, work_root=root)
            assert first.status == Status.SUCCEEDED, first.blockers
            base = _copiar_base_trabajo(first.artifacts[0].path,
                                       ExecutionContext("science", root / "science", Event(), lambda _: None), "science")
            import duckdb as _d
            _con = _d.connect(str(first.artifacts[0].path), read_only=True)
            _ids = [r[0] for r in _con.execute("SELECT news_id FROM news").fetchall()]
            _con.close()
            sesiones_csv = root / "sesiones.csv"
            with sesiones_csv.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.writer(stream)
                writer.writerow(["news_id", "company_id", "entry_session", "rule"])
                for nid in _ids:
                    writer.writerow([nid, "", "2020-05-04", "first_open_strictly_after"])
            poblar_news_sessions(base, sesiones_csv, ExecutionContext("s", root / "s", Event(), lambda _: None))
            precios_csv = root / "precios.csv"
            with precios_csv.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.writer(stream)
                writer.writerow(["instrument_id", "session", "open", "close", "volume"])
                for i in range(22):
                    day = (date(2020, 5, 4) + timedelta(days=i)).isoformat()
                    writer.writerow(["sec:1", day, 100 + i, 101 + i, 1000])
            importar_precios(base, precios_csv, ExecutionContext("p", root / "p", Event(), lambda _: None))
            dict_csv = root / "dict.csv"
            dict_csv.write_text("word,sentiment\nreports,positive\nquarter,negative\n", encoding="utf-8")
            dres = aplicar_sentimiento_diccionario(base, dict_csv, ExecutionContext("d", root / "d", Event(), lambda _: None))
            base = Path(dres["database_path"])
            mid = dres["measurement_id"]
            # Regresión: rules_json se lee de la columna correcta (no model_revision).
            cons = consultar_sentimiento(base, mid)
            assert cons["system"] == "loughran_mcdonald" and cons["model"] == _hash_archivo(dict_csv)
            assert cons["by_title"] is True and cons["news"] >= 1
            # Regresión: el CSV de asignar_sesiones no trae company_id; se deriva
            # de las asignaciones aceptadas y nunca se inserta un vínculo nulo.
            sin_empresa_csv = root / "sesiones_sin_empresa.csv"
            with sin_empresa_csv.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.writer(stream)
                writer.writerow(["news_id", "availability_utc", "entry_session", "open_utc", "rule"])
                for nid in _ids:
                    writer.writerow([nid, "2020-05-01T14:00:00+00:00", "2020-05-04",
                                     "2020-05-04T13:30:00+00:00", "first_open_strictly_after"])
            sin_empresa_db = _copiar_base_trabajo(
                base, ExecutionContext("s3", root / "s3", Event(), lambda _: None), "sin_empresa")
            res_sin = poblar_news_sessions(
                sin_empresa_db, sin_empresa_csv,
                ExecutionContext("s4", root / "s4", Event(), lambda _: None))
            assert res_sin["rows"] >= 1
            with closing(_d.connect(str(sin_empresa_db), read_only=True)) as _sc:
                assert _sc.execute(
                    "SELECT count(*) FROM news_sessions WHERE company_id IS NULL").fetchone()[0] == 0
            # poblar sesiones y precios en la copia de trabajo
            poblar_news_sessions(base, sesiones_csv, ExecutionContext("s2", root / "s2", Event(), lambda _: None))
            importar_precios(base, precios_csv, ExecutionContext("p2", root / "p2", Event(), lambda _: None))
            panel_config = {"confirmed": True, "decision_revision": "D08-integration-fixture", "purpose": "synthetic",
                            "aggregation": "title_mean", "mapping_revision": "mapping_v1", "price_revision": "manual",
                            "coverage_revision": None, "company_ids": ["sec:1"], "start": "2020-05-04", "end": "2020-05-04",
                            "calendar_id": "XNYS", "adjustment_policy": "unadjusted", "return_kind": "simple", "coverage_policy": "require_complete"}
            pres = construir_panel(base, mid, ExecutionContext("panel", root / "panel", Event(), lambda _: None), config=panel_config)
            assert pres["rows"] == 1 and pres["coverage_counts"] == {"unknown": 1}
            # V13 (maestro 15.26.1): O_s=100, C_s=102, C_{s+19}=110 debe dar
            # .02 / .10 / 110/102-1. La entrada cuenta como primera sesión.
            v13_ctx = ExecutionContext("v13", root / "v13", Event(), lambda _: None)
            v13_db = _copiar_base_trabajo(base, v13_ctx, "v13")
            v13_csv = root / "precios_v13.csv"
            with v13_csv.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.writer(stream)
                writer.writerow(["instrument_id", "session", "open", "close", "volume"])
                for i, (day, _, _) in enumerate(_calendario_xnys(date(2020, 5, 4), date(2020, 6, 15))[0][:20]):
                    writer.writerow(["sec:1", day, 100 if i == 0 else 110,
                                     102 if i == 0 else 110, 1000])
            importar_precios(v13_db, v13_csv,
                             ExecutionContext("pv13", root / "pv13", Event(), lambda _: None))
            construir_panel(v13_db, mid,
                            ExecutionContext("panel_v13", root / "panel_v13", Event(), lambda _: None), config=panel_config)
            with closing(_d.connect(str(v13_db), read_only=True)) as _vc:
                v13 = _vc.execute(
                    "SELECT end_1, end_20, r_1, r_20, r_1_20 FROM panel "
                    "WHERE measurement_id=? AND r_1 IS NOT NULL LIMIT 1", [mid]).fetchone()
            assert v13 is not None
            assert str(v13[0]) == "2020-05-04" and str(v13[1]) == "2020-06-01"
            assert abs(v13[2] - 0.02) < 1e-12
            assert abs(v13[3] - 0.10) < 1e-12
            assert abs(v13[4] - (110 / 102 - 1)) < 1e-12
            assert abs((1 + v13[2]) * (1 + v13[4]) - (1 + v13[3])) < 1e-12
            try:
                analizar_asociaciones(base, mid, ExecutionContext("a", root / "a", Event(), lambda _: None))
            except StageError as error:
                assert error.code == "E_CONFIG_PENDING"
            else:
                raise AssertionError("D10 ausente permitió inferencia")
            # Anotacion y adjudicacion en la copia de trabajo.
            anot = registrar_anotacion(base, "proto1", "tanda1", _ids[0], "sec:1", "eval1",
                                       "positive", ExecutionContext("an", root / "an", Event(), lambda _: None))
            assert anot["status"] == "registered"
            adj = adjudicar(base, "proto1", "tanda1", _ids[0], "sec:1", "negative", "acuerdo",
                            ExecutionContext("ad", root / "ad", Event(), lambda _: None))
            assert adj["status"] == "adjudicated"
            import duckdb as _d2
            with closing(_d2.connect(str(base), read_only=True)) as _con2:
                assert _con2.execute("SELECT count(*) FROM annotations").fetchone()[0] == 1
                assert _con2.execute("SELECT count(*) FROM adjudications").fetchone()[0] == 1
        return 0
    if suite == "limpieza":
        assert not clean_quality_gate(10, 1)["blocked"], "El 10 % exacto está permitido"
        assert clean_quality_gate(9, 1)["blocked"], "Más del 10 % debe bloquear"
        assert clean_quality_gate(0, 0)["blocked"], "No cargar población vacía"
        assert clean_title(" <b>Acme</b> &amp; earnings ") == "Acme & earnings"
        assert midnight_previous_day("2020-01-01 00:00:00 UTC", ("%Y-%m-%d %H:%M:%S %Z",)) == "2019-12-31"
        assert midnight_previous_day("2020-03-01T00:00:00+0200", ("%Y-%m-%dT%H:%M:%S%z",)) == "2020-02-29"
        assert midnight_previous_day("2020-01-01", ("%Y-%m-%d",)) is None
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
        # Sin candidatas ambiguas no se abre ni se consulta Qwen: la fusión de
        # propuestas debe funcionar sin las variables de la fase de consultas.
        with TemporaryDirectory(prefix="tfm-no-qwen-") as temporary:
            root = Path(temporary)
            flow = _flujo_tratamientos_sintetico(root)
            catalog = root / "catalogo_empresas.json"
            payload = json.loads(catalog.read_bytes().decode("utf-8"))
            payload["entries"] = [e for e in payload["entries"] if e["company_id"] == "sec:1"]
            catalog.write_text(json.dumps(payload), encoding="utf-8")
            index = flow["files"]["audit.sqlite"]
            ref = flow["files"]["informe_auditoria.json"]
            rules = borrador_auditoria(ref, flow["report"])

            class FakeRuntime:
                def start(self, ctx):
                    pass

                def close(self):
                    pass

            with patch(f"{__name__}.DATA_DIR", root), \
                 patch(f"{__name__}.infer_company_llama", side_effect=AssertionError("Qwen innecesario")):
                ctx = ExecutionContext("no-qwen", root / "no-qwen", Event(), lambda _: None)
                preview = simular_impacto(index, ref, flow["report"], ctx,
                                          expected_rules=rules, company_runtime=FakeRuntime())
            assert preview["company_disambiguation"]["queried"] == 0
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
            assert base_duckdb_activa(root) == base_path
            assert revision["status"] == "complete" and revision["counts"]["news"] == 20
            assert _hash_archivo(base_path) == revision["outputs"][0]["sha256"]
            from unittest.mock import patch
            index = flow["files"]["audit.sqlite"]
            report_ref = flow["files"]["informe_auditoria.json"]
            rules = borrador_auditoria(report_ref, flow["report"])
            prepared_root = root / "prepared"
            prepare_ctx = ExecutionContext("prepare", root / "prepare", Event(), lambda _: None)
            with patch(f"{__name__}.DATA_DIR", root), \
                 patch(f"{__name__}.infer_company_llama", return_value=("sec:1", "Acme Incorporated")), \
                 patch(f"{__name__}.CompanyModelRuntime.start"), \
                 patch(f"{__name__}.CompanyModelRuntime.close"):
                prepared = preparar_datos(index, report_ref, flow["report"], rules,
                                          prepare_ctx, work_root=prepared_root)
            assert prepared.status == Status.SUCCEEDED, prepared.blockers
            assert base_duckdb_activa(prepared_root) == prepared.artifacts[0].path
            with closing(duckdb.connect(str(prepared.artifacts[0].path), read_only=True)) as prepared_db:
                assert cobertura_finbert(prepared_db) == {
                    "news_total": 20, "news_without_accepted_link": 2,
                    "news_without_title": 0, "news_eligible": 20, "news_eligible_with_link": 18}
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
                assert registry.execute("SELECT count(*) FROM revisions WHERE status='active'").fetchone()[0] == 1
                assert registry.execute("SELECT status FROM revisions WHERE revision_id=?",
                                        (second_revision,)).fetchone()[0] == "active"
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
    sentiment.add_argument("--revision-modelo", help="Commit de Hugging Face; si se omite, se resuelve y registra")
    sentiment.add_argument("--alcance", choices=("title",), default="title", help="Texto a analizar")
    sentiment.add_argument("--lote", type=int, default=32, help="Tamaño de lote")
    sentiment.add_argument("--forzar", action="store_true", help="Recalcular aunque ya exista la medición")
    quality = commands.add_parser("evaluar-mediciones", help="Cobertura, integridad y desacuerdos sin referencias")
    quality.add_argument("duckdb", type=Path)
    quality.add_argument("--medicion", action="append")
    batch = commands.add_parser("preparar-anotacion", help="Preparar referencia opcional ciega")
    batch.add_argument("duckdb", type=Path)
    batch.add_argument("--protocolo", required=True)
    batch.add_argument("--fase", choices=("pilot", "evaluation"), required=True)
    batch.add_argument("--limite", type=int, default=150)
    batch.add_argument("--semilla", type=int, required=True)
    annotated = commands.add_parser("importar-anotaciones", help="Importar plantilla de una tanda opcional")
    annotated.add_argument("duckdb", type=Path)
    annotated.add_argument("manifest", type=Path)
    annotated.add_argument("csv", type=Path)
    annotated.add_argument("--evaluador", required=True)
    evaluation = commands.add_parser("evaluar-anotaciones", help="Evaluar contra referencia opcional completa")
    evaluation.add_argument("duckdb", type=Path)
    evaluation.add_argument("manifest", type=Path)
    evaluation.add_argument("--evaluador", action="append", required=True)
    evaluation.add_argument("--medicion", action="append", required=True)
    for command in (quality, batch, annotated, evaluation):
        command.add_argument("--salida", type=Path, required=True)
    for name, help_text in (
        ("asignar-sesiones", "Exportar la primera apertura XNYS posterior a cada noticia"),
        ("importar-sesiones", "Cargar sesiones D05 en una copia de trabajo"),
        ("importar-precios", "Cargar precios versionados en una copia de trabajo"),
        ("sentimiento-diccionario", "Medir sentimiento con el CSV Loughran–McDonald"),
    ):
        command = commands.add_parser(name, help=help_text)
        command.add_argument("duckdb", type=Path)
        if name != "asignar-sesiones":
            command.add_argument("csv", type=Path)
        if name == "importar-precios":
            command.add_argument("--revision", required=True)
        command.add_argument("--salida", type=Path, required=True)
    for name in ("panel", "asociaciones", "ridge"):
        command = commands.add_parser(name, help="Etapa científica con decisiones explícitas y versionadas")
        command.add_argument("duckdb", type=Path)
        command.add_argument("medicion")
        command.add_argument("--config", type=Path, required=True)
        command.add_argument("--salida", type=Path, required=True)
    coverage = commands.add_parser("importar-cobertura", help="Importar evidencia independiente por empresa-sesión")
    coverage.add_argument("duckdb", type=Path)
    coverage.add_argument("csv", type=Path)
    coverage.add_argument("--revision", required=True)
    coverage.add_argument("--salida", type=Path, required=True)
    publish = commands.add_parser("publicar-etapa", help="Publicar hija inmutable de un padre activo explícito")
    publish.add_argument("duckdb", type=Path)
    publish.add_argument("--padre", required=True)
    publish.add_argument("--etapa", choices=("calendar", "measurement", "panel"), required=True)
    publish.add_argument("--trabajo", type=Path, default=DEFAULT_WORK_ROOT)
    publish.add_argument("--salida", type=Path, required=True)
    accept = commands.add_parser("aceptacion", help="Generar matriz V01–V58 con pruebas frescas y pendientes explícitos")
    accept.add_argument("--salida", type=Path, required=True)
    population = commands.add_parser("cerrar-poblacion", help="Verificar y congelar las 50 empresas del estudio")
    population.add_argument("clasificacion", type=Path, help="ranking_manifest.json")
    population.add_argument("--evidencia", type=Path, required=True, help="Expedientes JSON de las candidatas")
    population.add_argument("--precios", type=Path, required=True, help="CSV de cotizaciones o manifiesto JSON de originales Yahoo")
    population.add_argument("--insumos", type=Path, required=True, help="JSON con referencias a LM y FinBERT")
    population.add_argument("--salida", type=Path, required=True, help="Directorio nuevo para esta revisión")
    preflight = commands.add_parser("verificar-expedientes", help="Validar expedientes y originales sin DuckDB ni precios")
    preflight.add_argument("expedientes", type=Path)
    preflight.add_argument("--salida", type=Path, required=True)
    preflight.add_argument("--ranking", type=Path, help="Clasificación para verificar identificadores y tickers")
    drafts = commands.add_parser("plantillas-ciencia", help="Guardar propuesta de configuración sin confirmar")
    drafts.add_argument("--salida", type=Path, required=True)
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
                        choices=("contratos", "fuente", "auditoria", "tratamientos", "duckdb", "limpieza", "medicion", "ciencia", "ridge", "publicacion", "e2e", "aceptacion", "integracion", "poblacion"))
    args = parser.parse_args()
    try:
        if args.command == "diagnostico":
            print(diagnose())
        elif args.command == "resolver-ticker":
            print(json.dumps(resolver_ticker(args.nombre, args.fecha, args.catalogo), ensure_ascii=True))
        elif args.command == "importar-cotizaciones":
            print(importar_cotizaciones(args.catalogo, args.origen, args.destino, args.revision))
        elif args.command == "verificar":
            result = verificar_sistema(args.suite)
            if result:
                return result
            print(f"Comprobaciones de {args.suite} superadas.")
        elif args.command == "cerrar-poblacion":
            ctx = ExecutionContext(uuid4().hex, args.salida, Event(), lambda _: None)
            try:
                result = cerrar_poblacion_estudio(args.clasificacion, args.evidencia, args.precios, args.insumos, ctx)
            except (csv.Error, KeyError, TypeError) as error:
                raise ValueError(f"Archivo de población con estructura inválida: {error}.") from error
            print(json.dumps(result, ensure_ascii=False, indent=2))
            if result["status"] == "blocked":
                return 2
        elif args.command == "verificar-expedientes":
            ctx = ExecutionContext(uuid4().hex, args.salida.parent, Event(), print)
            result = verificar_expedientes(args.expedientes, args.salida, args.ranking, ctx)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            if result["status"] == "blocked":
                return 2
        elif args.command == "plantillas-ciencia":
            print(json.dumps(guardar_plantillas_cientificas(args.salida), ensure_ascii=False, indent=2))
        elif args.command in ("asignar-sesiones", "importar-sesiones", "importar-precios", "sentimiento-diccionario"):
            ctx = ExecutionContext(uuid4().hex, args.salida, Event(), print)
            if args.command == "asignar-sesiones":
                result = asignar_sesiones(args.duckdb, ctx)
            elif args.command == "importar-sesiones":
                result = poblar_news_sessions(args.duckdb, args.csv, ctx)
            elif args.command == "importar-precios":
                result = importar_precios(args.duckdb, args.csv, ctx, args.revision)
            else:
                result = aplicar_sentimiento_diccionario(args.duckdb, args.csv, ctx)
            print(json.dumps(result, ensure_ascii=False, indent=2))
        elif args.command in ("panel", "asociaciones", "ridge", "importar-cobertura", "publicar-etapa", "aceptacion"):
            ctx = ExecutionContext(uuid4().hex, args.salida, Event(), print)
            if args.command == "aceptacion":
                result = ejecutar_aceptacion(ctx)
            elif args.command == "publicar-etapa":
                result = publicar_revision_cientifica(args.duckdb, args.padre, args.etapa, ctx, work_root=args.trabajo)
            elif args.command == "importar-cobertura":
                result = importar_cobertura(args.duckdb, args.csv, args.revision, ctx)
            else:
                operation = {"panel": construir_panel, "asociaciones": analizar_asociaciones, "ridge": entrenar_ridge}[args.command]
                result = operation(args.duckdb, args.medicion, ctx, config=leer_config_cientifica(args.config))
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 2 if result.get("status") in ("incomplete", "blocked") else 0
        elif args.command in ("evaluar-mediciones", "preparar-anotacion", "importar-anotaciones", "evaluar-anotaciones"):
            ctx = ExecutionContext(uuid4().hex, args.salida, Event(), print)
            if args.command == "evaluar-mediciones":
                result = evaluar_mediciones(args.duckdb, args.medicion, ctx)
            elif args.command == "preparar-anotacion":
                result = asdict(preparar_anotacion(args.duckdb, args.protocolo, args.fase, args.limite, args.semilla, ctx))
                result["path"] = str(result["path"])
            elif args.command == "importar-anotaciones":
                result = importar_anotaciones(args.duckdb, abrir_tanda(args.manifest), args.csv, args.evaluador, ctx)
            else:
                result = evaluar_anotaciones(args.duckdb, abrir_tanda(args.manifest), args.evaluador, args.medicion, ctx)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 2 if result.get("status") == "blocked" else 0
        elif args.command == "confirmar-plan":
            run_id = uuid4().hex
            ctx = ExecutionContext(run_id, PROJECT_ROOT / "output" / "runs" / run_id, Event(), lambda _: None)
            print(confirmar_plan(args.manifest, args.impact, ctx))
        elif args.command == "sentimiento":
            run_id = uuid4().hex
            ctx = ExecutionContext(run_id, PROJECT_ROOT / "output" / "runs" / run_id, Event(), print)
            print(json.dumps(aplicar_sentimiento_finbert(args.duckdb, model_name=args.modelo,
                                                        scope=args.alcance, batch_size=args.lote,
                                                        forzar=args.forzar, ctx=ctx, model_revision=args.revision_modelo), ensure_ascii=False, indent=2))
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
    except StageError as error:
        parser.exit(2 if error.status == Status.BLOCKED else 1, f"{error.code}: {error}\n")
    except ValueError as error:
        parser.exit(2, f"{error}\n")
    except (OSError, RuntimeError) as error:
        parser.exit(1, f"{error}\n")
    except KeyboardInterrupt:
        return 130
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
