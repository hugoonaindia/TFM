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
"""Ejecuta el protocolo del TFM una vez verificada y congelada la población."""
"""Reanudación de las etapas pendientes de T185 tras el apagado T197."""
import argparse
import json
import os
import shutil
import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import ejecutar_estudio as original

backend = original.backend
recursos = original.recursos
STUDY = ROOT / 'estudio'
RECORD = ROOT.parent / 'T198'
EXPECTED_CODE = '955f4647af74e554b4c5bd4b6f43f0bb519d473f27a188953d278fde94e4a49d'
SAVED = ('finbert-principal', 'finbert-recorte', 'finbert-hac', 'finbert-t', 'lm-principal', 'lm-recorte', 'lm-hac')


def read(path):
    return json.loads(path.read_bytes())


def validate():
    assert backend._hash_archivo(Path(backend.__file__)) == EXPECTED_CODE, 'Backend distinto de T196'
    old = read(ROOT / 'ejecucion.json')
    freeze_sha = backend._hash_archivo(original.FREEZE)
    assert freeze_sha == old['frozen_population_sha256'], 'Población alterada'
    fb = read(STUDY / 'finbert/sentimiento_manifest.json')
    lm = read(STUDY / 'lm/diccionario_manifest.json')
    assert fb['status'] == lm['status'] == 'complete'
    methods = {'finbert': fb['result']['measurement_id'], 'lm': lm['result']['measurement_id']}
    db = Path(lm['result']['database_path']).resolve(strict=True)
    reports = {}
    retained = {}
    for name in SAVED:
        path = STUDY / name / 'analisis_asociaciones.json'
        report = read(path)
        assert report['status'] == 'complete' and set(report['results']) == {'r_1', 'r_20', 'r_1_20'}, name
        assert report['measurement_id'] == methods[name.split('-')[0]], name
        assert Path(report['source']['path']).resolve() == db, name
        matrix = Path(report['matrix_ref']['path'])
        assert backend._hash_archivo(matrix) == report['matrix_ref']['sha256'], name
        reports[name] = report
        retained[str(path)] = backend._hash_archivo(path)
        retained[str(matrix)] = report['matrix_ref']['sha256']
    expected_hashes = {r['source']['sha256'] for r in reports.values()}
    assert len(expected_hashes) == 1, 'Fuentes de los análisis no coinciden'
    print('Verificando SHA256 de la base científica conservada...', flush=True)
    db_hash = backend._hash_archivo(db)
    assert db_hash in expected_hashes, 'Base distinta de los siete análisis conservados'
    for method, mid in methods.items():
        panel = read(STUDY / f'panel-{method}/panel_manifest.json')
        assert panel['status'] == 'complete' and panel['measurement_id'] == mid
    assert read(STUDY / 'evaluar-mediciones/evaluacion_mediciones.json')['status'] == 'complete'
    import duckdb
    with duckdb.connect(str(db), read_only=True, config={'memory_limit': '6GiB', 'threads': '2', 'preserve_insertion_order': 'true'}) as con:
        ids = {r[0] for r in con.execute('SELECT measurement_id FROM scientific_panels').fetchall()}
        assert set(methods.values()) <= ids
        assert con.execute('SELECT count(*) FROM news').fetchone()[0] == 13042040
    primary = backend.leer_config_cientifica(STUDY / 'configuraciones/asociaciones-principal.json')
    config_t = backend.leer_config_cientifica(STUDY / 'configuraciones/asociaciones-t.json')
    assert config_t == {**primary, 'reference_distribution': 't_clusters'}
    assert primary['panel_decision_revision'] == reports['lm-principal']['config']['panel_decision_revision']
    evidence = {'status': 'validated', 'database': str(db), 'database_sha256': db_hash,
                'frozen_population_sha256': freeze_sha, 'backend_sha256': EXPECTED_CODE,
                'measurements': methods, 'retained_files': retained}
    print('Verificación superada: base, paneles, mediciones y siete análisis conservados.', flush=True)
    return db, methods, freeze_sha, config_t, primary, evidence


def run():
    db, methods, freeze_sha, config_t, primary, evidence = validate()
    RECORD.mkdir(exist_ok=True)
    backend.write_json(RECORD / 'verificacion_previa.json', evidence)
    blocked = {}
    original.context('lm-t').output_dir.mkdir(exist_ok=True)
    try:
        backend.analizar_asociaciones(db, methods['lm'], original.context('lm-t'), config=config_t)
    except backend.StageError as error:
        if error.status != backend.Status.BLOCKED:
            raise
        blocked['lm-t'] = str(error)
    print('Sensibilidad lm-t finalizada; iniciando Ridge.', flush=True)
    ridge = backend.leer_config_cientifica(STUDY / 'configuraciones/plantillas/p11_config.json')
    ridge.update(confirmed=True, decision_revision='T159-D11',
                 panel_decision_revision=primary['panel_decision_revision'],
                 dictionary_measurement_id=methods['lm'], finbert_measurement_id=methods['finbert'])
    backend.write_json(STUDY / 'configuraciones/ridge.json', ridge)
    original.context('ridge').output_dir.mkdir(exist_ok=True)
    try:
        backend.entrenar_ridge(db, methods['finbert'], original.context('ridge'), config=ridge)
    except backend.StageError as error:
        if error.status != backend.Status.BLOCKED:
            raise
        blocked['ridge'] = str(error)
    recursos.update(stage='verificacion-final')
    assert backend._hash_archivo(db) == evidence['database_sha256'], 'La base cambió'
    for path, digest in evidence['retained_files'].items():
        assert backend._hash_archivo(Path(path)) == digest, f'Artefacto previo alterado: {path}'
    if not blocked:
        assert read(STUDY / 'lm-t/analisis_asociaciones.json')['status'] == 'complete'
        assert read(STUDY / 'ridge/ridge.json')['status'] == 'complete'
    result = {'status': 'finished_with_blocked_stages' if blocked else 'complete',
              'frozen_population_sha256': freeze_sha, 'database': str(db),
              'measurements': methods, 'blocked': blocked,
              'resumption': 'T198', 'preserved_analyses': list(SAVED),
              'database_sha256': evidence['database_sha256']}
    backend.write_json(STUDY / 'resultado.json', result)
    backend.write_json(RECORD / 'resultado.json', result)
    recursos.finish(result['status'], stage='finalizado', result=result)
    print(json.dumps(result, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--validar', action='store_true')
    args = parser.parse_args()
    if args.validar:
        validate()
    else:
        RECORD.mkdir(exist_ok=True)
        # Conservar la última instantánea del proceso interrumpido sin reescribir logs.
        for name in ('ejecucion.json', 'lm_avance.json'):
            target = RECORD / (name + '.pre_T198')
            if not target.exists():
                shutil.copy2(ROOT / name, target)
        try:
            recursos.start()
            recursos.update(stage='verificar-reanudacion', intervention='T198',
                            resume_script_sha256=backend._hash_archivo(Path(__file__)))
            run()
        except BaseException as error:
            recursos.finish('failed', error=str(error), traceback=traceback.format_exc())
            raise
