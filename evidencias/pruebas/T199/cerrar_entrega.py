import csv
import hashlib
import json
import shutil
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
from docx import Document

SOURCE=Path('D:/proyectos/TFM')
ACTIVE=Path('C:/Users/hugoo/Desktop/TFM')
WORK=SOURCE/'pruebas/T199'
S=json.loads((WORK/'datos_consolidados.json').read_bytes())
FILES=['RESULTADOS_TFM.docx','RESULTADOS_TFM.md','RESULTADOS_TFM_FUENTES.csv','RESULTADOS_TFM_ASOCIACIONES.csv','RESULTADOS_TFM_DATOS.json']
def sha(path):
    with path.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
with (SOURCE/'RESULTADOS_TFM_ASOCIACIONES.csv').open(encoding='utf-8-sig',newline='') as stream:
    rows=list(csv.DictReader(stream))
assert len(rows)==24
for row in rows:
    fit=S['analyses'][row['method']+'-'+row['mode']]['results'][row['target']]
    for column,key in [('contrast','estimate'),('se','se'),('p','p'),('p_adjusted','p_adjusted')]:
        assert float(row[column])==fit['contrast'][key]
    assert float(row['beta_positive'])==fit['beta'][fit['coefficient_names'].index('positive')]
assert len(Document(SOURCE/'RESULTADOS_TFM.docx').tables)==13
ns={'r':'http://schemas.openxmlformats.org/package/2006/relationships'}
with ZipFile(SOURCE/'RESULTADOS_TFM.docx') as archive:
    rels=ET.fromstring(archive.read('word/_rels/document.xml.rels'))
    links=[r.attrib['Target'] for r in rels if r.attrib.get('Type','').endswith('/hyperlink')]
    assert len(links)==38 and all(link.startswith('file:///') for link in links)
verification={'record':'T199','source_files_verified':len(S['sources']),'analyses':8,'contrasts':24,
              'pages_visually_inspected':14,'tables':13,'native_source_hyperlinks':len(links),
              'csv_full_precision_verified':True,'final_database_sha256':S['final']['database_sha256'],
              'rendering':'Microsoft Word PDF export and pypdfium2; all 14 pages inspected',
              'limitations':['726109 LM unexplained_eligible_titles','unknown news coverage','no human reference','human academic review pending'],
              'outputs':[{ 'name':name,'sha256':sha(SOURCE/name),'bytes':(SOURCE/name).stat().st_size} for name in FILES]}

description='''1 de diciembre de 2026. Cierre técnico observado en T198: status complete, stage finalizado, updated_at 2026-12-01T08:12:01.492805+00:00 (09:12:01 Madrid), blocked vacío. Las ocho asociaciones (dos métodos por cuatro ajustes), sus 24 contrastes y Ridge están complete. Se extraen y consolidan los artefactos existentes, sin repetir inferencia, ajustar modelos nuevos ni cambiar decisiones científicas.

Se recalculan SHA256 de 38 fuentes, incluidas las ocho matrices y la base científica final (25b62e4547bef1e7f141250551b9a9c75e830673bf410d9908aa462eb785ca13). Se verifica equivalencia exacta de las 24 filas del CSV de asociaciones respecto de sus JSON, usando coefficient_names para localizar pendientes e interceptos. Los documentos se generan desde una misma estructura de contenido; Word tiene 14 páginas, 13 tablas y 38 enlaces nativos a fuentes. Se renderiza mediante Microsoft Word en segundo plano, exportación PDF y pypdfium2; las 14 páginas se inspeccionan visualmente y se corrigen encabezados, alineación y saltos de página. No se modifican las bases ni los resultados originales.

Entrega en ambas copias del proyecto: RESULTADOS_TFM.md, RESULTADOS_TFM.docx y anexos RESULTADOS_TFM_FUENTES.csv, RESULTADOS_TFM_ASOCIACIONES.csv y RESULTADOS_TFM_DATOS.json. El informe enlaza los originales y reúne resultados, configuraciones, diagnósticos, población, flujo reproducible y cronología. El original FNSPID se cita por la huella histórica de datos/procedencia.json, sin afirmar una nueva verificación del fichero completo. La automatización de seguimiento encontrada ya figura PAUSED; no se crea ni modifica una automatización.

Límites técnicos y de interpretación preservados: la evaluación registra 726.109 titulares LM como unscored_eligible_titles y unexplained_eligible_titles (5,57 % del corpus); no se recodifican como neutrales ni se da su causa por resuelta. La cobertura de noticias es unknown en las 125.800 filas de cada panel; no hay referencia humana para precisión/F1 ni contraste de significación de la mejora predictiva. El cierre computacional no equivale a validación científica exhaustiva. La reconciliación de LM, revisión humana independiente e interpretación/autoría académica siguen pendientes. Sin apagado, commit ni push.'''
pending=[]
for root in (SOURCE,ACTIVE):
    diary=root/'DIARIO_IA.md';text=diary.read_text(encoding='utf8')
    assert '\n## T199 ' not in text
    entry='\n\n## T199 - Verificación del cierre y consolidación técnica de resultados\n\nHerramienta: Codex; habilidad documents. Prompt literal: «registra todo en un documento de conclusiones que aune todos los datos». Esta entrada registra la extracción y verificación técnicas y la publicación local de los artefactos; no pretende registrar ni atribuir al usuario una revisión académica de la redacción. Información: AGENTS, maestro, diario, JSON, Git, manifiestos y resultados del SSD, fuente congelada y configuraciones.\n\n'+description+'\n'
    pending.append((diary,text.rstrip()+entry))
    master=root/'DOCUMENTO_MAESTRO.md';text=master.read_text(encoding='utf8')
    heading='#### 15.26.69 Cierre T198 y consolidación de resultados (T199)'
    assert heading not in text
    end=text.index('## Biblioteca local de artículos')
    text=text[:end].rstrip()+'\n\n'+heading+'\n\n'+description+'\n\n'+text[end:]
    pending.append((master,text))
    specfile=root/'ESPECIFICACIONES_TECNICAS.json';spec=json.loads(specfile.read_bytes());meta=spec['metadatos']
    assert meta['version_documento']=='0.1.165'
    meta.update(version_documento='0.1.166',fecha_actualizacion='2026-12-01',registro_intervencion='T199',estado='estudio_computacional_completo_resultados_entregados_con_limitaciones')
    meta['integridad_seccion_15']['valor']=hashlib.sha256(text[text.index('## 15 '):text.index('## Biblioteca local de artículos')].strip().encode('utf8')).hexdigest()
    meta['historial_versiones'].insert(0,{'version':'0.1.166','intervencion':'T199','descripcion':'Cierre computacional complete sin bloqueos; ocho análisis y Ridge consolidados. Fuentes/huellas verificadas y entrega Word/Markdown. Cobertura LM y revisión humana pendientes.'})
    pending.append((specfile,json.dumps(spec,ensure_ascii=False,indent=2)+'\n'))
    agents=root/'AGENTS.md';text=agents.read_text(encoding='utf8')
    note='\nT199 (1 de diciembre): T198 finalizó complete sin bloqueos a las 09:12:01 Madrid. Ocho análisis, 24 contrastes y Ridge completos; base final y 38 fuentes SHA256 verificadas. Entrega RESULTADOS_TFM.md/.docx (14 páginas) y anexos CSV/JSON en ambas raíces. LM: 726.109 titulares sin puntuación/no explicados en evaluación; cobertura de noticias desconocida y revisión humana pendientes. Seguimiento ya PAUSED. Ver maestro 15.26.69 y pruebas/T199/verificacion_entrega.json. Sin apagado, commit ni push.\n'
    pending.append((agents,text.replace('## Estado actual\n','## Estado actual\n'+note,1)))
for name in FILES:
    target=ACTIVE/name
    assert not target.exists() or sha(target)==sha(SOURCE/name), f'No sobrescribir entrega ajena: {target}'
for path,content in pending:path.write_text(content,encoding='utf8')
for name in FILES:shutil.copy2(SOURCE/name,ACTIVE/name)
for root in (SOURCE,ACTIVE):
    folder=root/'pruebas/T199';folder.mkdir(exist_ok=True)
    (folder/'verificacion_entrega.json').write_text(json.dumps(verification,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
for name in ('extraer.py','crear_documento.py','cerrar_entrega.py'):
    shutil.copy2(WORK/name,ACTIVE/'pruebas/T199'/name)
print(json.dumps({'recorded':'T199','version':'0.1.166','outputs':FILES,'pages':14}))
