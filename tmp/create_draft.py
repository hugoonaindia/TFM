from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT=Path('output/documentos'); OUT.mkdir(parents=True,exist_ok=True)
d=Document(); sec=d.sections[0]
sec.top_margin=sec.bottom_margin=Inches(.7)
sec.left_margin=sec.right_margin=Inches(.75)
sec.page_height=Inches(11.7); sec.page_width=Inches(8.3)
for name in ['Normal','Title','Subtitle','Heading 1','Heading 2']:
 s=d.styles[name]; s.font.name='Calibri'; s.font.color.rgb=RGBColor(0,0,0)
d.styles['Normal'].font.size=Pt(11)
d.styles['Normal'].paragraph_format.space_after=Pt(7)
d.styles['Normal'].paragraph_format.line_spacing=1.12
d.styles['Title'].font.size=Pt(23)
d.styles['Heading 1'].font.size=Pt(15)
d.styles['Heading 2'].font.size=Pt(12)
for style in d.styles:
 if style.element is not None:
  for border in list(style.element.iter(qn('w:pBdr'))): border.getparent().remove(border)
def p(t): d.add_paragraph(t)
def h(t): d.add_heading(t,1)
def table(headers,rows,widths):
 t=d.add_table(rows=1, cols=len(headers)); t.autofit=False
 for c,w in zip(t.columns,widths): c.width=Inches(w)
 for c,x in zip(t.rows[0].cells,headers): c.text=x
 for row in rows:
  for c,x in zip(t.add_row().cells,row): c.text=x
 for ri,row in enumerate(t.rows):
  pr=row._tr.get_or_add_trPr(); e=OxmlElement('w:cantSplit'); pr.append(e)
  if ri==0: pr.append(OxmlElement('w:tblHeader'))
  for c,w in zip(row.cells,widths):
   c.width=Inches(w)
   cp=c._tc.get_or_add_tcPr()
   borders=OxmlElement('w:tcBorders')
   for side in ['top','left','bottom','right']:
    e=OxmlElement('w:'+side); e.set(qn('w:val'),'single'); e.set(qn('w:sz'),'4'); e.set(qn('w:color'),'D9D9D9'); borders.append(e)
   cp.append(borders)
   shade=OxmlElement('w:shd'); shade.set(qn('w:fill'),'E7EDF2' if ri==0 else ('F5F7F9' if ri%2==0 else 'FFFFFF')); cp.append(shade)
   margins=OxmlElement('w:tcMar')
   for side in ['top','left','bottom','right']:
    e=OxmlElement('w:'+side); e.set(qn('w:w'),'90'); e.set(qn('w:type'),'dxa'); margins.append(e)
   cp.append(margins)
   for pa in c.paragraphs:
    pa.paragraph_format.space_after=Pt(3); pa.paragraph_format.line_spacing=1.05
    for run in pa.runs: run.font.size=Pt(10); run.bold=ri==0
 d.add_paragraph().paragraph_format.space_after=Pt(0)

d.add_paragraph('Noticias financieras y rendimientos bursátiles', 'Title')
d.add_paragraph('Borrador de propuesta para comparar modelos de análisis textual y predicción', 'Subtitle')
p('9 de noviembre de 2026')
h('Propósito y enfoque')
p('Se propone estudiar si la información extraída de noticias financieras se relaciona con los rendimientos posteriores de distintas acciones y mejora su predicción frente a un modelo basado únicamente en precios. FNSPID sería la fuente inicial, condicionada a una auditoría de cobertura y calidad. Este documento plantea un diseño de investigación; no presenta resultados empíricos.')
p('La comparación principal combinaría un diccionario financiero, FinBERT y un modelo de lenguaje generativo. Para aislar su aportación, se utilizarían las mismas noticias, empresas, fechas y modelos predictivos. Un enfoque con representaciones semánticas serviría como ampliación si los recursos lo permiten.')
h('Pregunta de investigación')
p('¿Aporta el sentimiento de las noticias información incremental para explicar y predecir rendimientos bursátiles posteriores, y depende esa aportación del método utilizado para analizar el texto?')
p('Se distinguirán tres resultados: asociación contemporánea, capacidad predictiva fuera de muestra y utilidad de una estrategia después de costes. Ninguno de ellos demuestra por sí solo una relación causal.')
h('Datos y alcance provisional')
p('Se comenzaría con titulares en inglés, frecuencia diaria y entre 20 y 30 valores de varios sectores. El periodo común se decidiría según la cobertura real, intentando disponer de varios años. Las empresas se seleccionarían por criterios de disponibilidad fijados antes de examinar los resultados financieros. Las conclusiones se limitarían a esa muestra.')
p('FNSPID integra noticias y precios históricos [1]. La vista previa contiene registros sin cuerpo de noticia y con hora 00:00:00 [2]; por tanto, no se asumirá precisión intradía. Se revisarán duplicados, identificación de empresas, cambios de ticker, huecos y ajuste de precios por operaciones corporativas. La disponibilidad pública no sustituye la revisión de las condiciones de uso.')

d.add_page_break(); h('Comparación de tecnologías para analizar las noticias')
p('Estos métodos transforman texto en variables. Un clasificador de sentimiento no es, por sí mismo, un predictor de cotizaciones. Los costes indicados son relativos y no presupuestos de ejecución.')
table(['Método','Qué aporta','Límites y coste relativo'],[
('Diccionario financiero\nLoughran y McDonald [3]','Cuenta términos positivos, negativos y de incertidumbre. Base transparente y reproducible.','Pierde contexto y negaciones si no se añaden reglas. Nació del análisis de documentos financieros; hay que validar su adaptación a titulares. Coste bajo.'),
('Reglas generales\nVADER','Referencia auxiliar basada en léxico y reglas de intensidad y negación.','Vocabulario no especializado en finanzas. No sería la referencia principal. Coste bajo.'),
('Aprendizaje clásico\nTF IDF y regresión logística o SVM','Aprende asociaciones entre palabras y etiquetas; permite una referencia supervisada sencilla.','Necesita etiquetas. Si se entrena con rendimientos futuros, predice dirección bursátil y no sentimiento. Coste bajo o medio.'),
('Transformer financiero\nProsusAI FinBERT [4]','Clasifica texto financiero como positivo, negativo o neutro usando contexto. Puntuación propuesta: P positivo menos P negativo.','Su acierto lingüístico no garantiza rentabilidad. Fijar versión, límite de entrada y revisar dominio y fechas de entrenamiento. Coste medio.'),
('LLM generativo','Extrae sentimiento referido a una empresa, incertidumbre y tipo de evento mediante una instrucción fija.','Puede usar conocimiento posterior, variar o generar respuestas inválidas. Congelar modelo e instrucciones y guardar salidas. Coste medio o alto.'),
('Embeddings y modelo supervisado [5]','Representa significado y temas más allá de una etiqueta de sentimiento. Combinar con Ridge o boosting.','Menor interpretación y riesgo de sobreajuste por muchas variables. Ajustar reducción de dimensión solo con entrenamiento. Coste medio.')
],[1.45,2.35,2.95])
p('Propuesta para el LLM: solicitar una salida estructurada con empresa objetivo, polaridad, evento y evidencia textual, sin pedir predicciones de precio. La confianza declarada por el modelo no se tratará como una probabilidad calibrada. No se entrenaría un LLM desde cero.')

d.add_page_break(); h('Modelos para relacionar texto y rendimientos')
table(['Familia','Uso en el estudio','Prioridad'],[
('Correlación y regresión de panel','Pearson y Spearman como descripción inicial; regresión con controles de mercado, retornos previos y efectos de empresa. Errores compatibles con dependencia temporal y entre valores.','Principal para interpretación.'),
('Ridge y regresión logística','Ridge para rendimiento continuo; logística para dirección. Referencias regularizadas y fáciles de comparar.','Principal para predicción.'),
('Boosting de árboles','XGBoost o LightGBM para relaciones no lineales entre texto, volumen y precios. Mismo presupuesto de ajuste entre variantes.','Ampliación recomendada.'),
('ARIMAX o VAR','Explorar dinámica temporal y variables externas en series agregadas. Exigen supuestos y suficiente longitud temporal.','Opcional.'),
('LSTM o Transformer temporal','Combinar secuencias de señales textuales y bursátiles. Mayor coste de ajuste y riesgo de sobreajuste.','Fuera del núcleo inicial.')
],[1.45,3.9,1.4])
h('Diseño de la comparación')
p('Experimento A: precios y volumen únicamente. Experimento B: las mismas variables más sentimiento del diccionario. Experimento C: más sentimiento de FinBERT. Experimento D: más variables del LLM. Una extensión E añadiría embeddings. Cada variante se comparará sobre las mismas observaciones; no se atribuirán diferencias a modelos que utilizan muestras distintas.')
p('Las noticias se agruparán por empresa y jornada mediante media de sentimiento, proporción negativa, dispersión y número de noticias. Se distinguirá ausencia de noticias de sentimiento neutro. Los duplicados se eliminarán antes de agregar. Un artículo con varias empresas requerirá comprobar a quién se refiere el sentimiento.')
p('Si solo se conoce el día, las noticias de t se considerarán disponibles después de terminar esa jornada. Para una prueba operable, la entrada se situará en la apertura de la siguiente sesión y la salida al cierre de la sesión 1, 3 o 5 desde esa entrada. Se comparará también el rendimiento del índice durante exactamente el mismo intervalo. El horizonte de una sesión será el principal; los demás serán secundarios.')
h('Evaluación y resultados medibles')
p('La calidad lingüística se comprobará con una muestra manual estratificada de aproximadamente 300 titulares, etiquetada sin mostrar los rendimientos. Se medirán macro F1, acuerdo entre evaluadores y errores por categoría. Si se añaden eventos al LLM, se incluirá también una variante de solo sentimiento para separar ambas aportaciones.')
p('En predicción se medirán MAE y R cuadrado fuera de muestra frente a la referencia; para dirección, exactitud equilibrada y AUC. Se informarán intervalos de incertidumbre y resultados por periodo. Solo si hay señal consistente se añadirá un backtest con rentabilidad, Sharpe, caída máxima, rotación y sensibilidad a costes.')

d.add_page_break(); h('Controles para obtener conclusiones defendibles')
p('La partición será cronológica y común a todas las empresas: entrenamiento, validación y prueba final, con evaluación progresiva en el tiempo. Las transformaciones y los hiperparámetros se ajustarán únicamente con datos de entrenamiento y validación. Se excluirán etiquetas cuyos intervalos futuros crucen una frontera entre conjuntos. En datos de varias empresas, la separación se hará por fechas completas, no por filas [6].')
p('Las noticias que narran subidas o caídas ya ocurridas se identificarán y se repetirá el análisis sin ellas. Se controlarán retornos previos y el movimiento del mercado. Se limitarán las pruebas principales y se corregirá la multiplicidad cuando proceda; no se seleccionará retrospectivamente la combinación más rentable como resultado principal.')
p('Todos los modelos preentrenados pueden incorporar información posterior al periodo estudiado. Se documentarán sus versiones y la información disponible sobre su entrenamiento. Ocultar nombres o fechas no garantiza eliminar esa contaminación. Si no puede descartarse, el resultado se presentará como comparación retrospectiva, sin afirmar que reproduce una estrategia históricamente ejecutable.')
h('Propuesta de trabajo durante un mes')
p('Semana 1: auditar FNSPID, fijar muestra y preparar precios y calendario. Semana 2: aplicar diccionario y FinBERT y etiquetar la muestra manual. Semana 3: ejecutar el LLM sobre una muestra común de tamaño asumible y comparar los modelos predictivos. Semana 4: evaluar robustez, interpretar resultados y redactar. Embeddings y backtest quedarían condicionados al avance del núcleo principal.')
p('El resultado esperado es una comparación reproducible de coste, calidad textual y valor predictivo incremental. Una ausencia de mejora fuera de muestra sería un hallazgo válido. Se conservarán instrucciones, versiones, semillas, criterios de limpieza y registro de decisiones; se declarará el uso de IA de apoyo en la memoria final.')
h('Referencias iniciales')
refs=[
'[1] Dong, Z., Fan, X. y Peng, Z. (2024). FNSPID A Comprehensive Financial News Dataset in Time Series. https://arxiv.org/abs/2402.06698',
'[2] FNSPID. Datos y vista previa. https://huggingface.co/datasets/Zihan1004/FNSPID',
'[3] University of Notre Dame. Loughran McDonald Master Dictionary. https://sraf.nd.edu/loughranmcdonald-master-dictionary/',
'[4] Araci, D. (2019). FinBERT Financial Sentiment Analysis with Pre trained Language Models. https://arxiv.org/abs/1908.10063 · Implementación: https://github.com/ProsusAI/finBERT',
'[5] Sentence Transformers. Documentación de representaciones semánticas. https://www.sbert.net/docs/quickstart.html',
'[6] scikit learn. TimeSeriesSplit. https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html'
]
for x in refs:
 pa=d.add_paragraph(x); pa.paragraph_format.space_after=Pt(5)
 for run in pa.runs: run.font.size=Pt(9)
d.core_properties.title='Noticias financieras y rendimientos bursátiles'
d.core_properties.subject='Comparación de tecnologías y propuesta metodológica para un TFM'
d.save(OUT/'Borrador_modelos_noticias_y_bolsa.docx')
print(OUT/'Borrador_modelos_noticias_y_bolsa.docx')
