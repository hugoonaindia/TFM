from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import urllib.request, json, hashlib
from pypdf import PdfReader
import io

out=Path('Bibliografia'); out.mkdir(exist_ok=True)
papers=[
('01_Heston_Sinha_2016_News_versus_Sentiment','https://www.federalreserve.gov/econresdata/feds/2016/files/2016048pap.pdf','Versión de trabajo 2016 del artículo publicado en 2017'),
('02_Tetlock_2007_Giving_Content_to_Investor_Sentiment','https://www.uts.edu.au/globalassets/sites/default/files/adg_cons2015_tetlock-journal-of-finance-2007.pdf','Copia académica del artículo'),
('03_Tetlock_et_al_2008_More_Than_Words','https://www.columbia.edu/~pt2238/papers/TSM_More_Than_Words_08_06.pdf','Versión de los autores; comprobar fecha interna frente a publicación 2008'),
('04_Soroka_et_al_2019_Negativity_Bias','https://pmc.ncbi.nlm.nih.gov/articles/PMC6754543/pdf/pnas.201908369.pdf','Artículo en repositorio público'),
('05_Baumeister_et_al_2001_Bad_Is_Stronger_Than_Good','https://fbaum.unc.edu/teaching/articles/Baumeister_2001.pdf','Copia académica del artículo'),
('06_Garcia_2013_Sentiment_during_Recessions','https://www.nbs.rs/export/sites/NBS_site/documents/seminari/2011/DiegoGarcia_wp2.pdf','Versión de trabajo anterior a la publicación de 2013'),
('07_Loughran_McDonald_2011_When_Is_a_Liability_Not_a_Liability','https://www.uts.edu.au/globalassets/sites/default/files/adg_cons2015_loughran-mcdonald-je-2011.pdf','Copia académica del artículo'),
('08_Araci_2019_FinBERT','https://arxiv.org/pdf/1908.10063','Preprint de arXiv')]
def fetch(item):
 name,url,note=item
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
  with urllib.request.urlopen(req,timeout=25) as r: data=r.read(); final=r.url
  if not data.startswith(b'%PDF'): raise ValueError('La respuesta no es PDF')
  reader=PdfReader(io.BytesIO(data)); first=' '.join((reader.pages[0].extract_text() or '').split())[:650]
  (out/(name+'.pdf')).write_bytes(data)
  return dict(file=name+'.pdf',url=url,final_url=final,note=note,pages=len(reader.pages),bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),first_page=first,status='descargado')
 except Exception as e: return dict(file=name+'.pdf',url=url,note=note,status='pendiente',error=str(e))
with ThreadPoolExecutor(max_workers=8) as pool: results=list(pool.map(fetch,papers))
(out/'manifest.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
for r in results: print(json.dumps(r,ensure_ascii=False))
