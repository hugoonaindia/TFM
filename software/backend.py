# /// script
# requires-python = "==3.14.7"
# dependencies = []
# ///
"""Contratos y ejecución del TFM."""

from __future__ import annotations

import argparse
import codecs
import csv
import io
import errno
import os
import re
import sqlite3
from contextlib import closing
from collections.abc import Callable, Iterator
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from enum import StrEnum
import hashlib
from http.client import IncompleteRead, InvalidURL
import json
from pathlib import Path
import platform
from tempfile import NamedTemporaryFile, TemporaryDirectory
from threading import Event
from time import monotonic, sleep
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import urlopen
from uuid import uuid4


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_WORK_ROOT = PROJECT_ROOT / "trabajo"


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
class AuditConfig:
    csv: CsvSpec
    seed: int = 42
    batch_size: int = 10_000
    sample_per_stratum: int = 20
    date_formats: tuple[str, ...] = ()
    csv_confirmed: bool = False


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
    manifest = {
        "schema_version": 1, "run_id": ctx.run_id, "stage": "diagnostico",
        "status": Status.RUNNING, "scope": "environment", "started_at": now(),
        "finished_at": None, "input_artifacts": [], "effective_config": {},
        "config_sha256": sha256(json_bytes({})),
        "code_sha256": sha256(Path(__file__).read_bytes()),
        "git_commit": None, "git_dirty": None, "dependencies": {}, "device": None,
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
        return StageResult(ctx.run_id, Status.FAILED, blockers=(
            "E_RUN_EXISTS: El directorio de ejecución ya existe. Use un contexto nuevo.",
        ))
    try:
        config_hash = sha256(json_bytes(config))
    except (TypeError, ValueError):
        config_hash = None
    manifest = {
        "schema_version": 1, "run_id": ctx.run_id, "stage": stage,
        "scope": scope, "status": Status.RUNNING,
        "started_at": datetime.now(timezone.utc).isoformat(), "finished_at": None,
        "effective_config": config if config_hash is not None else None, "config_sha256": config_hash,
        "code_sha256": sha256(Path(__file__).read_bytes()),
        "dependencies": {"python": platform.python_version()}, "input_artifacts": [],
        "git_commit": None, "git_dirty": None, "device": None, "seed": None,
        "counts": {}, "decisions": [], "outputs": [], "warnings": [], "errors": [],
    }
    path = directory / "manifest.json"
    write_json(path, manifest)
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
    parent = work_root / "originales" / digest / "publicados"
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
        if manifest["status"] == Status.SUCCEEDED and any(
            {**item, "path": os.path.normcase(item["path"])} == {**output, "path": os.path.normcase(output["path"])}
            for item in manifest["outputs"]
        ):
            return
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
                     required_columns: tuple[str, ...] = ()) -> Iterator[CsvRecord]:
    """Lee registros delimitados sin transformar valores ni ocultar rechazos."""
    before = fingerprint(path)
    if not 1 <= spec.max_field_chars <= csv.field_size_limit():
        raise ValueError("El límite de campo debe estar entre 1 y el máximo del lector CSV.")
    line_start = 1
    try:
        with path.open(encoding=spec.encoding, errors="tfm_csv_boundary", newline="") as stream:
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
        candidates.append({"delimiter": delimiter, "columns": columns, "records": records,
                           "matching_rows": consistent, "warning": warning})
    plausible = [candidate for candidate in candidates if not candidate["warning"] and (
        config.delimiter is not None or len(candidate["columns"]) > 1 and candidate["matching_rows"] == len(candidate["records"])
    )]
    if config.delimiter is not None and not plausible:
        raise StageError("E_CSV_STRUCTURE", candidates[0]["warning"])
    proposed = plausible[0] if len(plausible) == 1 else None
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
    return run_data_stage(ctx, "auditar", "full", {**asdict(config), "requested_seed": seed},
                          lambda: audit_csv(csv_path.resolve(strict=True), output_dir.resolve(), seed, config, ctx))


def audit_csv(path: Path, directory: Path, seed: int, config: AuditConfig, ctx: ExecutionContext) -> tuple[ArtifactRef, ...]:
    if not config.csv_confirmed:
        raise StageError("E_CONFIG_PENDING", "Confirme el formato y el mapeo CSV de D02.", Status.BLOCKED)
    if type(seed) is not int or type(config.seed) is not int or seed != config.seed:
        raise StageError("E_CONFIG", "La semilla solicitada y la configurada deben ser enteros coincidentes.")
    if type(config.batch_size) is not int or config.batch_size < 1:
        raise StageError("E_CONFIG", "El tamaño del lote debe ser un entero positivo.")
    if type(config.sample_per_stratum) is not int or not 1 <= config.sample_per_stratum <= 1000:
        raise StageError("E_CONFIG", "El tamaño de muestra debe ser un entero entre 1 y 1000.")
    before = fingerprint(path)
    source_hash = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            check_cancelled(ctx)
            source_hash.update(chunk)
    check_unchanged(path, before)
    digest = source_hash.hexdigest()
    directory.mkdir(parents=True, exist_ok=True)
    names = ("audit.sqlite", "informe_auditoria.json", "muestra_aleatoria.csv", "muestra_incidencias.csv")
    published = directory / "auditoria"
    if published.exists():
        raise StageError("E_RUN_EXISTS", "Ya existen productos de auditoría en el destino.")
    with TemporaryDirectory(dir=directory) as temporary:
        staged = Path(temporary) / "auditoria"
        staged.mkdir()
        with closing(sqlite3.connect(staged / names[0])) as db:
            report = index_audit(db, path, digest, seed, config, ctx)
            export_audit_samples(db, staged, config.sample_per_stratum, ctx)
        check_unchanged(path, before)
        check_cancelled(ctx)
        write_json(staged / names[1], report)
        refs = []
        for name in names:
            with (staged / name).open("rb") as stream:
                checksum = hashlib.file_digest(stream, "sha256").hexdigest()
            refs.append(ArtifactRef(published / name, checksum, 1, ctx.run_id,
                                    "complete" if report["audit_complete"] else "partial"))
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
        CREATE TABLE issues (
            audit_id TEXT NOT NULL, source_row_id TEXT NOT NULL REFERENCES audit_rows(source_row_id),
            code TEXT NOT NULL, field TEXT NOT NULL, severity TEXT NOT NULL,
            evidence TEXT NOT NULL, rule_version INTEGER NOT NULL,
            PRIMARY KEY (audit_id, source_row_id, code, field)
        );
    """)
    spec = config.csv
    header = []
    original_header = []
    parser_error = None
    next_progress = 0.0
    try:
        for record in iter_csv_records(path, spec, ctx, header_out=header, repeated_header=original_header,
                                       required_columns=("title", "ticker")):
            is_repeated = bool(original_header) and tuple(original_header) == record.fields
            index_audit_record(db, record, header, digest, seed, config, ctx.run_id, is_repeated)
            if record.ordinal % config.batch_size == 0:
                db.commit()
                if monotonic() >= next_progress:
                    ctx.emit(f"{record.ordinal} registros auditados")
                    next_progress = monotonic() + 0.2
    except StageError as error:
        if error.code not in ("E_CSV_STRUCTURE", "E_ENCODING"):
            raise
        parser_error = {"code": error.code, "message": str(error)}
    db.commit()
    counts = db.execute("SELECT count(*), coalesce(sum(parsed), 0) FROM audit_rows").fetchone()
    total, parsed = counts
    rejected = total - parsed
    populations = {"COLUMN_COUNT_INVALID": total, "ROW_EXACT_DUPLICATE": parsed}
    if spec.header:
        populations["HEADER_REPEATED"] = total
    names = set(header)
    populations.update({code: parsed for code, field in (
        ("TITLE_MISSING", "title"), ("BODY_MISSING", "body"), ("TICKER_MISSING", "ticker"),
        ("TICKER_UNVERIFIED", "ticker"), ("TEXT_HTML", "title"), ("TEXT_ENCODING_SUSPECT", "title"),
    ) if field in names})
    if "date" in names and config.date_formats:
        populations.update(DATE_INVALID=parsed, TIME_AMBIGUOUS=parsed)
    issues = {}
    observed = dict(db.execute("SELECT code, count(*) FROM issues GROUP BY code"))
    for code, denominator in populations.items():
        numerator = observed.get(code, 0)
        issues[code] = {"numerator": numerator, "denominator": denominator,
                        "ratio": numerator / denominator if denominator else None,
                        "population": "delimited" if code in ("COLUMN_COUNT_INVALID", "HEADER_REPEATED") else "parsed",
                        "rule_version": 1}
    affected, incident_count = db.execute("SELECT count(DISTINCT source_row_id), count(*) FROM issues").fetchone()
    return {
        "schema_version": 1, "audit_id": ctx.run_id, "scope": "full", "source_sha256": digest,
        "audit_complete": parser_error is None, "eof": parser_error is None,
        "parser_error": parser_error, "columns": header, "parser": asdict(spec),
        "input_state": "empty_file" if path.stat().st_size == 0 else "incomplete" if parser_error else
                       "header_only" if not total else "no_parsed_rows" if not parsed else "parsed_rows",
        "counts": {"records_delimited": total, "records_parsed": parsed, "records_rejected": rejected,
                   "affected_rows": affected, "incidences": incident_count},
        "issues": issues, "sampling": {"seed": seed, "method": "hash_bottom_k_v1", "k": config.sample_per_stratum},
        "coverage": {"status": "unknown", "reason": "Sin referencia de cobertura confirmada"},
        "aptitudes": {"status": "unknown", "reason": "Pendiente de controles y plan"},
        "pending_controls": ["TITLE_REPEAT_CANDIDATE", "TEXT_LENGTH_EXTREME", "VOLUME_SPIKE",
                             "coverage_intervals", "independent_accuracy", "full_missingness_breakdowns"],
        "inactive_controls": {
            code: "Requiere columna canónica o formatos de fecha confirmados"
            for code in ("TITLE_MISSING", "BODY_MISSING", "TICKER_MISSING", "TICKER_UNVERIFIED",
                         "TEXT_HTML", "TEXT_ENCODING_SUSPECT", "DATE_INVALID", "TIME_AMBIGUOUS")
            if code not in populations
        },
    }


def parse_audit_date(value: str, formats: tuple[str, ...]) -> tuple[int | None, bool] | None:
    matches = set()
    for date_format in formats:
        directives = set(re.findall(r"%([A-Za-z%])", date_format))
        has_year = bool(directives & {"Y", "y", "G", "c", "x"})
        try:
            if has_year:
                date = datetime.strptime(value, date_format)
            else:
                date = datetime.strptime(value + "|2000", date_format + "|%Y")
        except ValueError:
            continue
        # isoformat distingue representaciones con offsets distintos del mismo instante.
        matches.add((date.isoformat(), date.year if has_year else None,
                     date.tzinfo is None or not any((date.hour, date.minute, date.second, date.microsecond))))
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
        source = values.get("source", "").strip() or None
        ticker = values.get("ticker", "").strip() or None
        for field, code, severity in (("title", "TITLE_MISSING", "error"), ("body", "BODY_MISSING", "info"),
                                      ("ticker", "TICKER_MISSING", "warning")):
            if field in values and not values[field].strip():
                incidences.append((code, field, severity, "vacío o espacios"))
        if ticker:
            incidences.append(("TICKER_UNVERIFIED", "ticker", "info", "sin referencia confirmada"))
        title = values.get("title", "")
        if re.search(r"</?[a-zA-Z][^<>]*>", title):
            incidences.append(("TEXT_HTML", "title", "warning", "etiqueta HTML aparente"))
        if "\ufffd" in title or any(ord(char) < 32 and char not in "\r\n\t" for char in title):
            incidences.append(("TEXT_ENCODING_SUSPECT", "title", "warning", "carácter de control o sustitución"))
        if "date" in values and config.date_formats:
            parsed_date = parse_audit_date(values["date"].strip(), config.date_formats)
            if parsed_date is None:
                incidences.append(("DATE_INVALID", "date", "error", "fecha inválida o ambigua"))
            else:
                year, ambiguous_time = parsed_date
                if ambiguous_time:
                    incidences.append(("TIME_AMBIGUOUS", "date", "warning", "zona ausente o medianoche"))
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
        rows = db.execute(query, (limit,))
        with (directory / filename).open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow([column[0] for column in rows.description])
            for row in rows:
                check_cancelled(ctx)
                writer.writerow(row)


def verificar_sistema(suite: str) -> int:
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
            with ThreadPoolExecutor(max_workers=2) as executor:
                tasks = [executor.submit(descargar_original, source, root / "concurrent", context()) for _ in range(2)]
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
            assert list(iter_csv_records(original, spec, context()))[0].line_start == 3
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

            producer = context()
            original_writer = write_json

            def fail_final_manifest(path, value):
                if path == producer.output_dir / "manifest.json" and value["status"] == Status.SUCCEEDED:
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
            recovered = descargar_original(source, root / "recovery", context())
            assert recovered.status == Status.SUCCEEDED, recovered.blockers
            assert recovered.artifacts[0].producer_run_id == producer.run_id
            producer_manifest = json.loads((producer.output_dir / "manifest.json").read_bytes())
            assert producer_manifest["status"] == Status.SUCCEEDED
            assert producer_manifest["outputs"][0]["sha256"] == sha256(payload)
        return 0
    if suite != "contratos":
        raise ValueError(f"Suite pendiente de implementación: {suite}")
    if PROJECT_ROOT != Path(__file__).resolve().parent.parent:
        raise RuntimeError("La raíz debe resolverse desde el archivo de código")
    with TemporaryDirectory(prefix="tfm-contratos-") as directory:
        path = Path(directory) / "manifest.json"
        digest = write_json(path, {"z": 2, "a": "diagnóstico"})
        expected = '{"a":"diagnóstico","z":2}'.encode("utf-8")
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
    verify = commands.add_parser("verificar", help="Ejecutar comprobaciones internas")
    verify.add_argument("--suite", required=True, choices=("contratos", "fuente", "auditoria", "integracion"))
    args = parser.parse_args()
    try:
        if args.command == "diagnostico":
            print(diagnose())
        elif args.command == "verificar":
            verificar_sistema(args.suite)
            print(f"Comprobaciones de {args.suite} superadas.")
        else:
            run_id = uuid4().hex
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
                                     date_formats=tuple(args.date_format), csv_confirmed=args.confirmar_d02)
                result = auditar_noticias(args.csv, ctx.output_dir, args.seed, config=config, ctx=ctx)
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
