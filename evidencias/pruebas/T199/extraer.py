import hashlib
import json
from pathlib import Path

ROOT = Path('C:/Users/hugoo/Desktop/TFM')
STUDY = ROOT / 'pruebas/T185/estudio'
OUT = Path('D:/proyectos/TFM/pruebas/T199')
OUT.mkdir(exist_ok=True)

def load(path):
    return json.loads(path.read_bytes())

def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

state = load(ROOT / 'pruebas/T185/ejecucion.json')
final = load(STUDY / 'resultado.json')
assert state['status'] == final['status'] == 'complete' and not final['blocked']
freeze = load(ROOT / 'pruebas/T177/cierre-validado/poblacion_congelada.json')
snapshot = {'state': state, 'final': final, 'freeze': {k: v for k, v in freeze.items() if k != 'companies'},
            'companies': [{k: c.get(k) for k in ('company_id','ticker','rank','coverage','usable_sessions','company_name')} for c in freeze['companies']],
            'analyses': {}, 'sources': []}
sources = [STUDY / 'resultado.json', ROOT / 'pruebas/T185/ejecucion.json',
           ROOT / 'pruebas/T177/cierre-validado/poblacion_congelada.json',
           ROOT / 'pruebas/T177/cierre-validado/revision_poblacion.json',
           ROOT / 'pruebas/T177/cierre-validado/precios_congelados.csv',
           ROOT / 'pruebas/T185/reanudar_T198.py', ROOT / 'pruebas/T185/ejecutar_estudio.py',
           ROOT / 'software/backend.py', ROOT / 'pruebas/T198/verificacion_previa.json']
for method in ('finbert','lm'):
    manifest_path = STUDY / method / ('sentimiento_manifest.json' if method == 'finbert' else 'diccionario_manifest.json')
    snapshot[method] = load(manifest_path)
    snapshot[f'panel_{method}'] = load(STUDY / f'panel-{method}/panel_manifest.json')
    sources.extend([manifest_path, STUDY / f'panel-{method}/panel_manifest.json'])
    for mode in ('principal','recorte','hac','t'):
        path = STUDY / f'{method}-{mode}/analisis_asociaciones.json'
        report = load(path)
        assert report['status'] == 'complete'
        matrix = Path(report['matrix_ref']['path'])
        assert digest(matrix) == report['matrix_ref']['sha256']
        sources.extend([path, matrix])
        for target, fit in report['results'].items():
            assert fit['contrast']['status'] == 'complete'
            assert fit['contrast']['p_adjusted'] >= .05
        snapshot['analyses'][f'{method}-{mode}'] = report
snapshot['evaluation'] = load(STUDY / 'evaluar-mediciones/evaluacion_mediciones.json')
ridge_path = STUDY / 'ridge/ridge.json'
ridge = load(ridge_path)
assert ridge['status'] == 'complete'
snapshot['ridge'] = {k:v for k,v in ridge.items() if k not in ('keys','variants')}
snapshot['ridge']['partitions'] = {k: {'n':len(v), 'first_session': min(r['session'] for r in v), 'last_session': max(r['session'] for r in v)} for k,v in ridge['keys'].items()}
snapshot['ridge']['variants'] = {k:{key:value for key,value in v.items() if key != 'predictions'} for k,v in ridge['variants'].items()}
sources.extend([ridge_path, STUDY / 'evaluar-mediciones/evaluacion_mediciones.json'])
sources.extend(sorted((STUDY / 'configuraciones').glob('*.json')))
for path in sources:
    snapshot['sources'].append({'path':str(path), 'bytes':path.stat().st_size, 'sha256':digest(path), 'verification':'recalculated_T199'})
db = Path(final['database'])
print('Verificando huella de la base científica final...', flush=True)
assert digest(db) == final['database_sha256']
snapshot['sources'].append({'path':str(db),'bytes':db.stat().st_size,'sha256':final['database_sha256'],'verification':'recalculated_T199'})
(OUT / 'datos_consolidados.json').write_text(json.dumps(snapshot, ensure_ascii=False, indent=2)+'\n',encoding='utf8')
print(json.dumps({'analyses':len(snapshot['analyses']), 'sources_verified':len(snapshot['sources']),
                  'companies':len(snapshot['companies']), 'ridge_partitions':snapshot['ridge']['partitions'],
                  'fit_keys':list(snapshot['analyses']['finbert-principal']['results']['r_1']),
                  'source_keys':list(snapshot['analyses']['finbert-principal']),
                  'ridge_keys':list(snapshot['ridge']),
                  'company_example':snapshot['companies'][0]}, ensure_ascii=False))
