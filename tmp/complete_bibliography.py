from pathlib import Path
import urllib.request,json,io,hashlib
from pypdf import PdfReader
out=Path('Bibliografia'); manifest=json.loads((out/'manifest.json').read_text(encoding='utf-8'))
updates=[(3,'https://peachf.org/images/SoScience/BiasNegativityCrossNationSoroka.pdf','Copia pública del artículo de PNAS de 2019'),(5,'https://leeds-faculty.colorado.edu/garcia/media_v33.pdf','Versión del autor de 4 de diciembre de 2012, anterior a publicación de 2013')]
for i,url,note in updates:
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=25) as r: data=r.read(); final=r.url
  if not data.startswith(b'%PDF'): raise ValueError('Respuesta no PDF')
  reader=PdfReader(io.BytesIO(data)); first=' '.join((reader.pages[0].extract_text() or '').split())[:400]
  (out/manifest[i]['file']).write_bytes(data)
  manifest[i]=dict(file=manifest[i]['file'],url=url,final_url=final,note=note,pages=len(reader.pages),bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),first_page=first,status='descargado')
  print(manifest[i]['file'],len(reader.pages),first[:200])
 except Exception as e: print('PENDIENTE',url,str(e))
manifest[2]['note']='Versión de los autores fechada agosto de 2006 del artículo publicado en 2008'
(out/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
lines=['# Bibliografía para lectura','', 'Descargada el 9 de noviembre de 2026. Los números siguen el orden de las ocho referencias recomendadas en el chat. Algunas copias son versiones previas a la publicación y se identifican a continuación. Los archivos se han comprobado como PDF legible y se ha revisado el título de la primera página; no se ha realizado una lectura académica completa.','']
for r in manifest:
 lines += ['## '+r['file'],'',f"Estado: {r['status']}. {r['note']}.",'',f"Fuente: {r['url']}",'']
 if r['status']=='descargado': lines += [f"Páginas: {r['pages']}. Archivo: [{r['file']}]({r['file']})",'']
lines += ['## Orden sugerido','', 'Comenzar por 01 Heston y Sinha, 04 Soroka, 02 Tetlock y 03 Tetlock y colaboradores. Continuar con 05 para marco psicológico, 06 para contexto económico y 07 y 08 para los métodos de sentimiento.','', 'La versión definitiva del artículo puede diferir del manuscrito descargado. Comprobar fechas y versión al citar; los años de algunos nombres de archivo corresponden a la publicación de referencia, no a la fecha del manuscrito.','']
(out/'LEEME.md').write_text('\n'.join(lines),encoding='utf-8')
print('Total PDF válidos',sum(r['status']=='descargado' for r in manifest))
