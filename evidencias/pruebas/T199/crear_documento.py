import csv
import hashlib
import json
from datetime import datetime
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT

ROOT = Path('D:/proyectos/TFM')
WORK = ROOT / 'pruebas/T199'
ACTIVE = Path('C:/Users/hugoo/Desktop/TFM')
S = json.loads((WORK / 'datos_consolidados.json').read_bytes())
DOC = Document()
sec = DOC.sections[0]
sec.page_width, sec.page_height = Inches(8.5), Inches(11)
sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Inches(1)
for style in DOC.styles:
    if style.type == 1:
        style.font.name = 'Times New Roman'
        style.font.color.rgb = RGBColor(0,0,0)
        for rfonts in style.element.xpath('./w:rPr/w:rFonts'):
            for key in ('asciiTheme','hAnsiTheme','eastAsiaTheme','cstheme'):
                rfonts.attrib.pop(qn('w:'+key),None)
DOC.styles['Normal'].font.size = Pt(12)
DOC.styles['Normal'].paragraph_format.line_spacing = 1.1
DOC.styles['Normal'].paragraph_format.space_after = Pt(6)
DOC.styles['Title'].font.size = Pt(18)
for name,size in [('Heading 1',15),('Heading 2',13)]:
    DOC.styles[name].font.size=Pt(size)
    DOC.styles[name].paragraph_format.keep_with_next=True
    DOC.styles[name].paragraph_format.space_before=Pt(12)
for border in DOC.styles['Title'].element.xpath('./w:pPr/w:pBdr/w:bottom'):
    border.set(qn('w:val'),'nil')
foot=sec.footer.paragraphs[0]
foot.alignment=WD_ALIGN_PARAGRAPH.CENTER
field=OxmlElement('w:fldSimple'); field.set(qn('w:instr'),'PAGE'); foot._p.append(field)
MD=[]
sources={str(Path(x['path']).resolve()):f'S{i:02}' for i,x in enumerate(S['sources'],1)}

def ref(rel):
    path=ACTIVE / rel
    return sources[str(path.resolve())]

def link(p,label,path):
    hyp=OxmlElement('w:hyperlink')
    hyp.set(qn('r:id'),p.part.relate_to(Path(path).as_uri(),RT.HYPERLINK,is_external=True))
    run=OxmlElement('w:r'); prop=OxmlElement('w:rPr')
    font=OxmlElement('w:rFonts'); font.set(qn('w:ascii'),'Times New Roman');font.set(qn('w:hAnsi'),'Times New Roman');prop.append(font)
    color=OxmlElement('w:color');color.set(qn('w:val'),'24527A');prop.append(color)
    run.append(prop);txt=OxmlElement('w:t');txt.text=label;run.append(txt);hyp.append(run);p._p.append(hyp)

def para(text, refs=()):
    p=DOC.add_paragraph(text)
    md=text
    if refs:
        p.add_run(' Fuentes: ')
        for i,r in enumerate(refs):
            source=S['sources'][int(r[1:])-1]
            if i:p.add_run(', ')
            link(p,r,source['path'])
        md+=' Fuentes: '+', '.join(f'[{r}]({S["sources"][int(r[1:])-1]["path"].replace(chr(92),"/")})' for r in refs)+'.'
    MD.extend([md,''])
    return p

def heading(text,level=1,newpage=False):
    if newpage:DOC.add_page_break()
    DOC.add_heading(text,level)
    MD.extend(['#'*(level+1)+' '+text,''])

def table(headers,rows,widths=None):
    tab=DOC.add_table(rows=1,cols=len(headers));tab.autofit=False
    if widths is None:widths=[6.5/len(headers)]*len(headers)
    for cell,width in zip(tab.rows[0].cells,widths):cell.width=Inches(width)
    for c,t in zip(tab.rows[0].cells,headers):c.text=str(t)
    props=tab._tbl.tblPr
    borders=OxmlElement('w:tblBorders')
    for key in ('top','left','bottom','right','insideH','insideV'):
        el=OxmlElement('w:'+key);el.set(qn('w:val'),'single');el.set(qn('w:sz'),'4');el.set(qn('w:color'),'D9D9D9');borders.append(el)
    props.append(borders)
    for row in rows:
        cells=tab.add_row().cells
        for cell,t,width in zip(cells,row,widths):cell.text=str(t);cell.width=Inches(width)
    for index,row in enumerate(tab.rows):
        trpr=row._tr.get_or_add_trPr()
        no_split=OxmlElement('w:cantSplit');trpr.append(no_split)
        if index==0:
            repeat=OxmlElement('w:tblHeader');trpr.append(repeat)
        for j,cell in enumerate(row.cells):
            for p in cell.paragraphs:
                p.paragraph_format.space_after=Pt(2)
                p.paragraph_format.space_before=Pt(2)
                p.paragraph_format.line_spacing=1.0
                if index==0:p.paragraph_format.keep_with_next=True
                if j>0 and max((len(str(row[j])) for row in rows),default=0)<=60:
                    p.alignment=WD_ALIGN_PARAGRAPH.RIGHT
                for run in p.runs:
                    run.font.name='Times New Roman';run.font.size=Pt(10.5)
                    run.bold=index==0
            if index==0:
                shade=OxmlElement('w:shd');shade.set(qn('w:fill'),'E9EEF2');cell._tc.get_or_add_tcPr().append(shade)
    MD.append('| '+' | '.join(str(t) for t in headers)+' |')
    MD.append('| '+' | '.join('---' for _ in headers)+' |')
    for row in rows:MD.append('| '+' | '.join(str(t).replace('\n','<br>') for t in row)+' |')
    MD.append('')

def num(v,d=6):
    return f'{v:.{d}g}'.replace('.',',')
def integer(v):return f'{v:,}'.replace(',','.')
def pct(v,d=2):return f'{100*v:.{d}f}'.replace('.',',')+' %'
def getcoef(fit,name):return fit['beta'][fit['coefficient_names'].index(name)]

title='Conclusiones y resultados del TFM'
DOC.add_paragraph(title,'Title');MD.extend(['# '+title,''])
para('Sentimiento de titulares financieros y asimetría de los rendimientos posteriores a 1 y 20 sesiones bursátiles.')
para('Informe consolidado de la ejecución T185 y su recuperación T198. Fecha: 1 de diciembre de 2026. Documento de trabajo para revisión académica; no sustituye la memoria ni la revisión humana independiente.')
heading('1. Conclusiones principales')
para('El análisis no aporta evidencia estadística suficiente de asimetría en el contraste preespecificado entre sentimiento positivo y negativo. Los seis contrastes principales tienen valores p ajustados superiores a 0,05, y las tres sensibilidades mantienen la ausencia de rechazo. No se demuestra equivalencia ni ausencia de asociación; tampoco se identifica un mecanismo psicológico causal.',[ref('pruebas/T185/estudio/finbert-principal/analisis_asociaciones.json'),ref('pruebas/T185/estudio/lm-principal/analisis_asociaciones.json')])
para('En predicción fuera de muestra, FinBERT reduce el error absoluto medio de Ridge un 0,269 % relativo frente a la referencia basada en número de noticias, y aumenta el acierto direccional de 51,21 % a 54,05 %. LM aporta una mejora del MAE del 0,054 %. Son mejoras descriptivas pequeñas: no se ha contrastado la significación de su diferencia ni se ha probado rentabilidad con costes.',[ref('pruebas/T185/estudio/ridge/ridge.json')])
para('El cierre computacional es complete y no hay etapas bloqueadas. Esta finalización técnica debe distinguirse de las limitaciones científicas: cobertura de noticias desconocida, ausencia de referencia humana de sentimiento, señales de idioma no validadas y 726.109 titulares sin puntuación LM que la evaluación marca como no explicados.',[ref('pruebas/T185/estudio/resultado.json'),ref('pruebas/T185/estudio/evaluar-mediciones/evaluacion_mediciones.json')])
table(['Resultado','FinBERT','LM'],[
    ['p ajustada, 1 sesión','0,875055','0,473241'],['p ajustada, 20 sesiones','1,000000','0,448461'],
    ['p ajustada, continuidad 1–20','0,817591','0,610049'],['Mejora relativa de MAE Ridge','0,269 %','0,054 %']],[3.3,1.6,1.6])
para('La formulación defendible es: en esta muestra observacional, bajo este calendario y esta ventana de entrada, no se detecta una diferencia robusta entre polaridades; el sentimiento FinBERT ofrece una mejora predictiva modesta. Los resultados no autorizan afirmar que las noticias no importan, que el mercado es eficiente o que FinBERT constituye una estrategia de inversión.')

heading('2. Datos, población y calendario',newpage=True)
para('La auditoría histórica T088 registró 13.057.514 filas del original FNSPID. La revisión usada por el estudio contiene 13.042.040 noticias y 3.752.275 vínculos empresariales. Son unidades diferentes: una noticia, un texto único, un vínculo y una observación empresa–sesión no son intercambiables. No se atribuye aquí la diferencia entre el original y la revisión a una única causa sin reconciliación fila a fila.')
table(['Unidad','Recuento'],[
 ['Noticias de la revisión',integer(S['evaluation']['coverage']['news_total'])],
 ['Noticias con vínculo aceptado',integer(S['evaluation']['coverage']['news_eligible_with_link'])],
 ['Noticias sin vínculo aceptado',integer(S['evaluation']['coverage']['news_without_accepted_link'])],
 ['Empresas congeladas',50],['Filas de cada panel',integer(S['panel_finbert']['rows'])],
 ['Muestra común de asociaciones',integer(S['analyses']['finbert-principal']['n']['r_1'])],
 ['Filas de Ridge, entrenamiento/validación/prueba','57.004 / 15.201 / 16.199']],[4.4,2.1])
para('El periodo preespecificado es 2010–2019. El cierre T177 seleccionó 50 empresas tras revisar 60 candidatas y excluir diez, con corte en LLY. Hay 2.578 sesiones por serie y por SPY y 131.478 precios congelados entre las 51 series. La selección usa evidencia histórica y cobertura de precios; requiere revisión humana independiente. BKR incorpora la reconciliación BHI/BHGE/BKR.',[ref('pruebas/T177/cierre-validado/poblacion_congelada.json'),ref('pruebas/T177/cierre-validado/revision_poblacion.json'),ref('pruebas/T177/cierre-validado/precios_congelados.csv')])
para('Se utiliza XNYS, versión 4.11.3, y precios con ajuste de rentabilidad total, aplicando el mismo factor a apertura, máximo, mínimo y cierre. SPY es referencia descriptiva, no control de mercado del contraste principal, cuya configuración declara benchmark=none. No se calcula aquí una comparación adicional frente a SPY.')
para('D05 asigna cada noticia a una sesión de entrada según disponibilidad temporal. Una fecha sin hora se trata como disponible al final del día; las marcas a medianoche siguen la regla documentada de fin de la jornada anterior. La ventana comienza en la apertura asignada: no mide el movimiento previo a esa apertura ni la reacción total a la publicación. r_1 llega al cierre de la primera sesión; r_20 al cierre de la vigésima; r_1_20 va del cierre de la primera al cierre de la vigésima.')
para('Los dos paneles tienen 125.800 filas y cero faltas de precio de entrada. La cobertura de noticias consta como unknown en las 125.800 filas de cada panel. La política observed_news_only permite estudiar las noticias observadas, pero no certificar cobertura exhaustiva ni interpretar automáticamente la falta de noticia como sentimiento neutral.',[ref('pruebas/T185/estudio/panel-finbert/panel_manifest.json'),ref('pruebas/T185/estudio/panel-lm/panel_manifest.json')])

heading('3. Medición del sentimiento y cobertura',newpage=True)
para('FinBERT es el método principal y Loughran–McDonald (LM) la comprobación de robustez. FinBERT usa probabilidades de clase; LM usa frecuencias léxicas. No se combinan sus escalas ni se comparan directamente los tamaños de sus coeficientes como si fueran la misma medida. La agregación por sesión es la media de titulares (title_mean).', [ref('pruebas/T185/estudio/finbert/sentimiento_manifest.json'),ref('pruebas/T185/estudio/lm/diccionario_manifest.json')])
measurements=S['evaluation']['measurements']
table(['Medida','FinBERT','LM'],[
 ['Titulares puntuados',integer(measurements[0]['scored_titles']),integer(measurements[1]['scored_titles'])],
 ['Positivos',integer(measurements[0]['labels']['positive']),integer(measurements[1]['labels']['positive'])],
 ['Negativos',integer(measurements[0]['labels']['negative']),integer(measurements[1]['labels']['negative'])],
 ['Neutrales',integer(measurements[0]['labels']['neutral']),integer(measurements[1]['labels']['neutral'])],
 ['Elegibles sin puntuación',integer(measurements[0]['unscored_eligible_titles']),integer(measurements[1]['unscored_eligible_titles'])],
 ['Filas de puntuación inválidas',0,0],['Errores de proyección a empresa',0,0]],[3.3,1.6,1.6])
para('FinBERT procesó 13.042.040 noticias, de las que cinco carecen de contenido puntuable; se usaron 9.525.950 textos únicos y CUDA. Modelo ProsusAI/finbert, revisión 0bc2ac10dda6929bcb1f77ccc43c7ec5c424f031, longitud máxima 512, cero titulares registrados como truncados. El diccionario LM es la edición 1993–2025, con 347 palabras positivas y 2.345 negativas; la negación no se aplica.')
para('La cobertura LM exige una salvedad explícita. Frente a 13.042.040 noticias elegibles, la evaluación encuentra 12.315.931 titulares puntuados y 726.109 sin puntuación, un '+pct(726109/13042040)+'. Esos 726.109 figuran también como unexplained_eligible_titles; no se deben convertir en neutros ni dar por explicado su motivo. El manifiesto de LM registra 3.752.270 asignaciones puntuadas y cinco no puntuables: esos cinco vínculos no explican el déficit global de titulares. Debe reconciliarse esta diferencia antes de presentar la medición LM como exhaustivamente validada.',[ref('pruebas/T185/estudio/evaluar-mediciones/evaluacion_mediciones.json')])
comparison=S['evaluation']['comparisons'][0]
para('Sobre '+integer(comparison['common_titles'])+' titulares comunes, los métodos discrepan en '+integer(comparison['disagreements'])+' etiquetas ('+pct(comparison['disagreement_rate'])+'). La concordancia es acuerdo entre métodos, no precisión. No se dispone de referencia humana para estimar macro-F1 o exactitud.')
cross={(r['left'],r['right']):r['n'] for r in comparison['label_cross_counts']}
table(['FinBERT / LM','Negativo','Neutral','Positivo'],[[{'negative':'Negativo','neutral':'Neutral','positive':'Positivo'}[left]]+[integer(cross[(left,right)]) for right in ('negative','neutral','positive')] for left in ('negative','neutral','positive')],[2.0,1.5,1.5,1.5])
para('Las señales de idioma no son un detector validado. FinBERT registra 799.344 titulares con escritura no latina y 11.565.469 indeterminados; no certifican una población exclusivamente inglesa ni prueban por sí solas un idioma concreto. El sentimiento de un titular se proyecta a sus empresas vinculadas y no equivale a sentimiento específico sobre cada empresa.')

heading('4. Diseño de asociación e interpretación del contraste',newpage=True)
para('El contraste principal usa OLS, efectos de empresa absorbidos, control news_count y covarianza agrupada por empresa y fecha, sin recorte de autovalores. Utiliza las mismas 88.404 claves empresa–sesión en ambos métodos y los tres horizontes. La muestra común representa '+pct(88404/125800)+' de las filas de cada panel; no se atribuyen las exclusiones a un solo filtro sin un desglose adicional.')
para('La hipótesis principal es H0: β_positivo + β_negativo = 0. El contraste publicado es 0,01 × (β_positivo + β_negativo): compara incrementos de un punto porcentual en cada indicador, manteniendo el control y los efectos fijos. Se usa una prueba bilateral, referencia normal y Bonferroni sobre tres horizontes dentro de cada análisis; no es una corrección conjunta sobre los 24 contrastes.')
para('La interpretación como igualdad de magnitudes entre polaridades requiere atender a los signos esperados: β_positivo > 0 y β_negativo < 0. Solo se cumplen a una sesión en los dos métodos. En los horizontes largos, la ausencia de rechazo de la suma no debe describirse como una demostración de respuestas de signo opuesto y magnitud igual.')
rows=[]
for method in ('finbert','lm'):
    report=S['analyses'][method+'-principal']
    for target, label in [('r_1','1'),('r_20','20'),('r_1_20','1–20')]:
        f=report['results'][target];c=f['contrast']
        rows.append(['FB' if method=='finbert' else 'LM',label,num(getcoef(f,'positive')),num(getcoef(f,'negative')),num(c['estimate']*10000),num(c['se']*10000),num(c['p_adjusted'])])
table(['Método','h','β positivo','β negativo','Contraste (pb)','EE (pb)','p ajustada'],rows,[.72,.59,1.03,1.03,1.14,1.0,.99])
para('FB = FinBERT; h = horizonte en sesiones.')
para('Un punto básico (pb) equivale a 0,0001 unidades de rendimiento. Los contrastes y sus errores estándar se convierten multiplicando por 10.000. Las cifras de las tablas se redondean para lectura; los JSON y CSV asociados conservan la precisión original.')
para('A una sesión, el contraste FinBERT es −0,0451 pb, con p ajustada 0,8751; el contraste LM es 0,3437 pb, con p ajustada 0,4732. La dirección del contraste difiere entre métodos y ninguno rechaza la nulidad. En las ventanas largas tampoco hay rechazo, pero faltan los signos esperados para interpretar el contraste como una comparación simple de intensidades positiva y negativa.')

heading('5. Los 24 contrastes y las sensibilidades',newpage=True)
para('Cada método tiene cuatro especificaciones: principal; efectos de empresa con dummies y recorte PSD; agrupación por empresa con HAC temporal; y referencia t con min(G_empresa, G_fecha) − 1 grados de libertad. HAC utiliza cinco rezagos a una sesión y veinte en r_20 y r_1_20. Las sensibilidades califican la robustez y no sustituyen la regla principal preespecificada.')
for method in ('finbert','lm'):
    heading('5.'+('1' if method=='finbert' else '2')+' '+('FinBERT' if method=='finbert' else 'Loughran–McDonald'),2)
    rows=[]
    for mode,label in [('principal','Principal'),('recorte','Recorte PSD'),('hac','HAC'),('t','Referencia t')]:
        for target,tl in [('r_1','1'),('r_20','20'),('r_1_20','1–20')]:
            c=S['analyses'][method+'-'+mode]['results'][target]['contrast']
            rows.append([label,tl,num(c['estimate']*10000),num(c['se']*10000),num(c['p']),num(c['p_adjusted'])])
    table(['Ajuste','h','Contraste (pb)','EE (pb)','p nominal','p ajustada'],rows,[1.35,.65,1.25,1.05,1.1,1.1])
para('Los 24 contrastes están complete y ninguno rechaza al nivel del 5 %. La falta de rechazo permanece con HAC, con la distribución t y con el recorte PSD. Esta consistencia de no rechazo no transforma el resultado en una prueba de equivalencia ni elimina las limitaciones de datos.')

heading('6. Diagnósticos numéricos y soporte',newpage=True)
para('Se conserva la covarianza original y la efectiva de cada ajuste, sus autovalores, tolerancias, rangos y diagnósticos PSD. En la tabla, λ mín. es el menor autovalor de la matriz original, n− cuenta autovalores negativos y recorte indica si se aplicó ajuste. La columna de soporte cuenta filas cuyo incremento simultáneo de indicadores supera la suma uno; no es un recuento de datos originales inválidos.')
rows=[]
for method in ('finbert','lm'):
    for mode,ml in [('principal','P'),('recorte','R'),('hac','H'),('t','T')]:
        for target,tl in [('r_1','1'),('r_20','20'),('r_1_20','1–20')]:
            f=S['analyses'][method+'-'+mode]['results'][target];d=f['psd_diagnostics'];a=f['covariance_adjustment']
            rows.append([method.upper(),ml,tl,num(d['min_eigenvalue'],4),d['negative_eigenvalues'],'Sí' if a['adjusted'] else 'No',f['support_diagnostics']['joint_increment_exceeds_simplex_rows']])
table(['Método','Ajuste','h','λ mín.','n−','Recorte','Fuera de suma 1'],rows,[.78,.57,.65,1.2,.55,.72,2.03])
para('P = principal; R = dummies y recorte; H = HAC; T = referencia t. La política report_extrapolation conserva el diagnóstico de incrementos fuera del soporte en lugar de suprimirlo. En FinBERT, que usa probabilidades, la restricción de suma de polaridades es relevante; en LM los indicadores representan frecuencias léxicas. Los diagnósticos completos, pesos del contraste, matrices originales/efectivas y huellas del diseño se mantienen en los informes JSON de cada ajuste.')

heading('7. Capacidad predictiva con Ridge',newpage=True)
para('El objetivo preespecificado es r_1. La referencia usa news_count; se añaden los indicadores positivo y negativo de LM o FinBERT por separado. Se mantienen intercepto, escalado y reajuste final, con purga temporal purge_equal. La parrilla es 0,01; 0,1; 1; 10; 100 y el desempate selecciona la penalización menor. Las tres variantes eligieron 100, el extremo superior de la parrilla: no se ha ampliado tras observar los resultados.',[ref('pruebas/T185/estudio/ridge/ridge.json')])
rows=[]
for key,label in [('train','Entrenamiento'),('validation','Validación'),('test','Prueba')]:
    v=S['ridge']['partitions'][key];rows.append([label,v['first_session'],v['last_session'],integer(v['n'])])
table(['Partición','Primera sesión','Última sesión','Filas'],rows,[1.7,1.7,1.7,1.4])
para('Los cortes son 31/12/2015 y 31/12/2017. La disponibilidad de predictores se fija en la apertura de entrada y la de la etiqueta al cierre del objetivo. El registro de fechas purgadas en ambas fronteras es vacío: la regla estuvo activa pero no eliminó fechas en esta ejecución. La prueba contiene 16.199 observaciones y no se utiliza para elegir la penalización.')
rows=[]
for name,label in [('reference','Referencia'),('reference_lm','Referencia + LM'),('reference_finbert','Referencia + FinBERT')]:
    v=S['ridge']['variants'][name];imp=v.get('improvement')
    rows.append([label,num(v['mae_test'],8),pct(v['directional_accuracy_test']['accuracy']),str(v['directional_accuracy_test']['hits']),pct(imp['relative'],3) if imp else '—'])
table(['Variante','MAE','Acierto de signo','Aciertos','Mejora MAE'],rows,[2.0,1.2,1.2,.8,1.3])
para('El MAE está expresado en unidades de rendimiento: 0,0109614 equivale a un error absoluto medio de 1,09614 puntos porcentuales. La reducción absoluta del MAE de FinBERT es 0,0000295057, unos 0,2951 pb de error; la de LM es 0,00000587089, unos 0,0587 pb. La mejora relativa es 0,269 % y 0,054 %, respectivamente.')
para('El acierto de signo compara exactamente signo(predicción) y signo(real); cero cuenta como signo propio. FinBERT añade 460 aciertos y 2,84 puntos porcentuales frente a la referencia. LM añade 52 aciertos y 0,32 puntos porcentuales. No se han calculado aquí intervalos, contraste de diferencia predictiva, backtest, costes, riesgo ni rendimiento de una estrategia.')

heading('8. Limitaciones y conclusiones académicas',newpage=True)
for title,text in [
 ('Ausencia de identificación causal','El diseño observacional mide asociaciones posteriores a una apertura asignada. No aísla el efecto causal de publicar una noticia ni mide directamente aversión a las pérdidas u otros mecanismos psicológicos individuales.'),
 ('Resultado no significativo','No rechazar H0 no prueba simetría, equivalencia ni ausencia de efecto. Una conclusión de equivalencia requeriría márgenes preespecificados y su propio contraste.'),
 ('Cobertura y selección','La cobertura de noticias es desconocida y la política usa lo observado. La población de 50 empresas se basa en ranking, disponibilidad y expedientes; no es una muestra aleatoria del mercado ni una certificación histórica externa independiente.'),
 ('Validez de sentimiento','Sin referencia humana no se estima precisión ni macro-F1. El desacuerdo de 31,39 % entre métodos no identifica cuál es correcto. Las señales de idioma y la proyección del titular a cada empresa restringen la interpretación.'),
 ('Cobertura LM pendiente de reconciliación','Los 726.109 titulares que la evaluación marca como no puntuados/no explicados deben investigarse. La finalización complete no cancela esta observación ni acredita validez semántica exhaustiva de LM.'),
 ('Ventana y signos','Los resultados excluyen los movimientos previos a la apertura de entrada. En las ventanas largas no se cumple el patrón de signos necesario para una interpretación directa de mayor intensidad negativa frente a positiva.'),
 ('Predicción y generalización','La mejora Ridge es modesta, la penalización elegida está en el borde de la parrilla y no se ha contrastado su significación. La prueba termina en 2019; no acredita desempeño actual ni rentabilidad económica.')]:
    para(title+'. '+text)
para('Conclusión para la memoria: los resultados no respaldan una asimetría robusta del contraste preespecificado en esta muestra. A una sesión aparecen los signos esperados, pero la diferencia no es estadísticamente concluyente; a horizontes largos tampoco se obtiene rechazo y los signos dificultan la lectura como asimetría de intensidades. FinBERT mejora ligeramente la predicción de una sesión frente a una referencia sencilla. Estas afirmaciones deben presentarse junto con la cobertura desconocida, la falta de referencia humana y la reconciliación LM pendiente.')
para('Revisión humana pendiente: comprobar selección y evidencia histórica, resolver la cobertura LM, contrastar las tablas y la adecuación metodológica, revisar las fuentes bibliográficas y asumir la autoría de la interpretación y las conclusiones académicas. Este informe reúne resultados existentes; no sustituye esas decisiones ni presenta nuevos contrastes como preespecificados.')

heading('9. Flujo reproducible y cronología técnica',newpage=True)
para('El flujo seguido es: conservar original y procedencia; auditar el FNSPID; fijar tratamientos y vínculos empresariales; normalizar y cargar DuckDB; clasificar y congelar la población con originales históricos y precios; asignar calendario XNYS; medir FinBERT y LM; evaluar mediciones; construir ambos paneles; ejecutar D10 y sus sensibilidades sobre muestra común; entrenar Ridge con cortes temporales; verificar huellas y escribir el cierre. Los insumos, configuraciones y resultados originales se conservan.')
table(['Intervención','Hecho y recuperación'],[
 ['T088–T119','Auditoría del original, tratamientos y política de vínculo por ticker de origen o catálogo/Qwen.'],
 ['T154–T177','Protocolo aprobado, LM y precios, preparación completa y cierre histórico de 50 empresas.'],
 ['T178–T181','Pruebas técnicas, CUDA y conservación de cinco titulares no puntuables.'],
 ['T182–T189','Fallos de memoria/transacción y desarrollo de persistencia recuperable por bloques.'],
 ['T191–T193','Ejecución T185, recuperación SQLite/WAL y traslado autorizado al SSD.'],
 ['T194–T196','Encargo de informe, seguimiento y LM transaccional por bloques; FinBERT completo reutilizado.'],
 ['T197','Diagnóstico de apagado Windows a las 03:22:54 del 1/12, durante lm-t.'],
 ['T198','Reanudación 08:34:14; solo lm-t, Ridge y cierre. Final complete a las 09:12:01.']],[1.2,5.3])
para('La reanudación conservó los 5.704.870 titulares LM heredados de la recuperación T196, el ID científico original y el código productor; la implementación de almacenamiento se identificó aparte. No se interpreta el cambio de almacenamiento como un modelo nuevo. El apagado posterior de T197 dejó intactos siete análisis, que T198 verificó y reutilizó; el cierre final comprobó la base y los catorce archivos de esos siete análisis.')
para('Para reproducir desde insumos congelados: verificar población y referencias; usar Python 3.14.7 y las dependencias inline del lanzador, incluidos DuckDB 2.0.0, PyTorch 2.11.0+cu128, Transformers 4.57.6, exchange-calendars 4.11.3 y NumPy 2.5.5; comprobar CUDA para inferencia FinBERT; ejecutar el pipeline en una carpeta nueva conservando las configuraciones. Las rutas históricas D: se resuelven a la copia activa del SSD mediante traslado_runtime_T193.py.')
para('Comandos de verificación del entorno e insumos: uv run --offline --script pruebas/T185/ejecutar_estudio.py --verificar-entorno y uv run --offline --script pruebas/T185/ejecutar_estudio.py --verificar-traslado. La validación usada para la recuperación fue uv run --offline --script pruebas/T185/reanudar_T198.py --validar. Los lanzadores históricos rechazan algunos productos ya existentes: no deben ejecutarse de nuevo sobre la carpeta final como si fueran comandos idempotentes. Una reproducción íntegra necesita una carpeta de salida nueva y referencias equivalentes, no borrar los resultados actuales.')
para('Las huellas de fases anteriores pueden corresponder a estados previos o al ámbito panel_inputs; deben distinguirse de la huella de la base final del apéndice B.')

heading('Apéndice A. Las 50 empresas congeladas',newpage=True)
para('Orden según rango de selección T177; cada serie seleccionada alcanza la cobertura de precios indicada. Esta cobertura de precios no debe confundirse con cobertura de noticias.',[ref('pruebas/T177/cierre-validado/poblacion_congelada.json')])
for start in (0,25):
    if start:heading('Apéndice A. Empresas, continuación',newpage=True)
    table(['Rango','Ticker','Identificador','Cobertura','Sesiones'],[[c['rank'],c['ticker'],c['company_id'],pct(c['coverage']),integer(c['usable_sessions'])] for c in S['companies'][start:start+25]],[.7,1.0,2.1,1.3,1.4])

heading('Apéndice B. Fuentes, ficheros y huellas',newpage=True)
para('Todos los ficheros de este índice se comprobaron por existencia y SHA256 al consolidar la entrega, incluidos la base final y las ocho matrices. Las rutas corresponden al SSD activo. El CSV RESULTADOS_TFM_FUENTES.csv contiene las rutas absolutas, tamaños y huellas completas; RESULTADOS_TFM_DATOS.json conserva la extracción agregada, configuraciones y diagnósticos. No contiene millones de titulares ni sustituye los originales. Las matrices detalladas y las predicciones por observación siguen en sus JSON de origen.')
para('El original FNSPID registra la huella 5d4c018036bd82ca821da71b7a9c0c7db3289642e0fc6f897ea69f4a0c5135c3 en datos/procedencia.json. Es una huella histórica declarada; no se recalculó aquí el original completo.')
for i,src in enumerate(S['sources'],1):
    path=Path(src['path'])
    relative=path.relative_to(ACTIVE).as_posix()
    p=DOC.add_paragraph()
    p.paragraph_format.space_after=Pt(2)
    p.paragraph_format.keep_with_next=True
    link(p,f'S{i:02}. {relative}',path)
    p2=DOC.add_paragraph(src['sha256'][:32]+'\n'+src['sha256'][32:])
    p2.paragraph_format.space_after=Pt(3)
    for run in p2.runs:run.font.size=Pt(9)
    MD.extend([f'**S{i:02}. [{relative}]({path.as_posix()})**',f'SHA256: `{src["sha256"]}`',''])

para('Nota de alcance: se reúnen aquí todas las cifras agregadas de los resultados producidos, sus configuraciones y los diagnósticos relevantes. La evidencia de nivel fila se preserva enlazada en lugar de volcar millones de registros al documento. No se añaden nuevos modelos, datos, contrastes, inferencias causales ni atribuciones de validación humana.')

DOC.core_properties.title=title
DOC.core_properties.subject='Conclusiones, resultados y trazabilidad de T185/T198'
DOC.core_properties.author='Proyecto TFM'
DOC.core_properties.keywords='FinBERT; Loughran–McDonald; asimetría; Ridge; FNSPID'
outdoc=ROOT/'RESULTADOS_TFM.docx';outmd=ROOT/'RESULTADOS_TFM.md'
if outdoc.exists():
    assert Document(outdoc).core_properties.title == title, 'No sobrescribir documento ajeno'
DOC.save(outdoc)
outmd.write_text('\n'.join(MD)+'\n',encoding='utf8')
with (ROOT/'RESULTADOS_TFM_FUENTES.csv').open('w',encoding='utf-8-sig',newline='') as stream:
    writer=csv.DictWriter(stream,fieldnames=['id','path','bytes','sha256','verification'])
    writer.writeheader()
    for i,src in enumerate(S['sources'],1):writer.writerow({'id':f'S{i:02}',**src})
with (ROOT/'RESULTADOS_TFM_ASOCIACIONES.csv').open('w',encoding='utf-8-sig',newline='') as stream:
    fields=['method','mode','target','n','beta_positive','beta_negative','contrast','se','p','p_adjusted','reject','expected_signs']
    writer=csv.DictWriter(stream,fieldnames=fields);writer.writeheader()
    for name,r in S['analyses'].items():
        method,mode=name.split('-')
        for target,f in r['results'].items():
            c=f['contrast'];writer.writerow({'method':method,'mode':mode,'target':target,'n':f['n'],'beta_positive':getcoef(f,'positive'),'beta_negative':getcoef(f,'negative'),'contrast':c['estimate'],'se':c['se'],'p':c['p'],'p_adjusted':c['p_adjusted'],'reject':c['reject'],'expected_signs':f['expected_signs']})
(ROOT/'RESULTADOS_TFM_DATOS.json').write_bytes((WORK/'datos_consolidados.json').read_bytes())
print(json.dumps({'docx':str(outdoc),'markdown':str(outmd),'tables':len(DOC.tables),'paragraphs':len(DOC.paragraphs),'sources':len(S['sources'])}))
