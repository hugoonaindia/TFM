"""Resuelve insumos trasladados sin reescribir el cierre científico original."""
import json
from pathlib import Path

ORIGIN = Path('D:/proyectos/TFM')
PROJECT = Path(__file__).resolve().parents[2]

def local_path(value):
    path = Path(value)
    if path.is_relative_to(ORIGIN):
        return PROJECT/path.relative_to(ORIGIN)
    return path

def remap(value):
    if isinstance(value, dict):
        return {key: remap(item) for key, item in value.items()}
    if isinstance(value, list):
        return [remap(item) for item in value]
    if isinstance(value, str) and (value.startswith(str(ORIGIN)+'\\') or value.startswith(ORIGIN.as_posix()+'/')):
        return str(local_path(value))
    return value

def leer_poblacion(population, backend):
    """Verifica el sello original y reproduce su revisión con copias locales."""
    population = Path(population).resolve(strict=True)
    original_bytes = population.read_bytes()
    frozen = json.loads(original_bytes)
    original_report = json.loads(population.with_name('revision_poblacion.json').read_bytes())
    if original_report.get('frozen_sha256') != backend.sha256(original_bytes):
        raise ValueError('La copia de la población no conserva el sello original.')
    original_evidence = local_path(original_report['evidence']['path']).resolve(strict=True)
    if backend._hash_archivo(original_evidence) != original_report['evidence']['sha256']:
        raise ValueError('La copia del expediente no conserva su huella original.')
    runtime = Path(__file__).resolve().parent/'traslado_T193_manifiestos'
    runtime.mkdir(exist_ok=True)
    relocated_evidence = runtime/'expedientes.json'
    evidence_sha = backend.write_json(relocated_evidence, remap(json.loads(original_evidence.read_bytes())))
    local_frozen = remap(frozen)
    local_report = remap(original_report)
    evidence_ref = {'path':str(relocated_evidence), 'sha256':evidence_sha}
    local_frozen['evidence'] = evidence_ref
    local_report['evidence'] = evidence_ref
    local_population = runtime/'poblacion_congelada.json'
    local_report['frozen_sha256'] = backend.write_json(local_population, local_frozen)
    backend.write_json(runtime/'revision_poblacion.json', local_report)
    validated = backend.leer_poblacion_definitiva(local_population)
    if validated != local_frozen or validated['companies'] != remap(frozen['companies']):
        raise ValueError('El traslado alteró la población o sus dictámenes históricos.')
    backend.write_json(runtime/'verificacion.json', {
        'original_population_sha256':backend.sha256(original_bytes),
        'original_evidence_sha256':original_report['evidence']['sha256'],
        'runtime_population_sha256':local_report['frozen_sha256'],
        'runtime_evidence_sha256':evidence_sha,
        'origin':str(ORIGIN), 'destination':str(PROJECT),
        'policy':'Originales inalterados; validación completa con rutas locales y sellos derivados; identidad científica original conservada.',
        'companies':len(validated['companies']), 'status':'verified'})
    return frozen
