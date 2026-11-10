from pathlib import Path
base=Path('tmp/create_draft.py').read_text(encoding='utf-8')
exec(base.split("d.add_paragraph('Noticias financieras y rendimientos bursátiles'")[0])
d.add_paragraph('Negatividad de las noticias y respuesta bursátil','Title')
d.add_paragraph('Borrador de TFM sobre asimetría y comparación de sistemas de análisis de sentimiento','Subtitle')
p('9 de noviembre de 2026')
h('Planteamiento del trabajo')
p('El trabajo se organiza alrededor de dos preguntas: cuánto se relacionan las noticias con los rendimientos bursátiles y si las negativas presentan una relación mayor que las positivas; y qué sistema de análisis de sentimiento interpreta mejor las noticias y aporta mayor capacidad predictiva. La inteligencia artificial será una herramienta de medición y comparación al servicio de una pregunta vinculada con la psicología y las finanzas conductuales.')
p('Se propone utilizar titulares históricos de FNSPID, frecuencia diaria y varios valores de diferentes sectores. El documento define un estudio por realizar y no presenta resultados empíricos. El núcleo será la asimetría positiva y negativa y la comparación entre diccionario financiero, FinBERT y un LLM.')
h('Primera pregunta de investigación')
p('¿Qué relación existe entre el sentimiento de las noticias y los rendimientos posteriores, y es esa relación más intensa o persistente para noticias negativas que para noticias positivas?')
p('Se cuantificarán la magnitud y duración de la asociación y la información adicional aportada por las noticias respecto a precios previos, mercado y volumen. La hipótesis de asimetría plantea que señales negativas y positivas comparables se asocian con respuestas de diferente magnitud. La ausencia de asimetría será igualmente un resultado válido.')
h('Segunda pregunta de investigación')
p('¿Qué sistema de análisis de sentimiento interpreta con mayor acierto el tono de los titulares y cuál de sus señales mejora más la predicción de los rendimientos bursátiles posteriores?')
p('Se distinguirá el acierto lingüístico, contrastado con etiquetas humanas, del acierto predictivo, evaluado sobre cotizaciones futuras. Una noticia negativa puede ir seguida de una subida sin que su clasificación de sentimiento sea incorrecta. No se etiquetará el sentimiento utilizando el rendimiento posterior.')
h('Relación con la psicología')
p('La primera pregunta conecta con el sesgo de negatividad y con el estudio del peso diferencial de información favorable y desfavorable [7]. Sin embargo, noticias y precios no miden directamente miedo, emociones o decisiones individuales. Una asimetría sería compatible con explicaciones psicológicas, pero también con diferencias económicas entre acontecimientos. No se afirmará causalidad ni se presentará como prueba de aversión a las pérdidas.')

d.add_page_break(); h('Datos y medición del sentimiento')
p('FNSPID combina noticias y precios históricos [1]. Se auditará una muestra antes de fijar el periodo y los valores. Se propone comenzar con 20 a 30 empresas y varios años comunes, seleccionados por cobertura sin examinar previamente qué combinación produce mejores resultados. La vista previa incluye registros sin cuerpo y con hora 00:00:00 [2]; por ello se priorizarán titulares y no se asumirá precisión intradía.')
table(['Sistema','Papel en la comparación','Limitaciones principales'],[
('Loughran y McDonald [3]','Referencia interpretable mediante términos positivos y negativos del ámbito financiero.','Cobertura del vocabulario y pérdida de contexto. Fijar versión y reglas de negación; validar su adaptación a titulares.'),
('ProsusAI FinBERT [4]','Modelo contextual financiero con etiquetas positiva, negativa y neutra. Señal propuesta: probabilidad positiva menos negativa.','Sus probabilidades no equivalen a probabilidades de subida. Documentar versión, dominio y datos de entrenamiento conocidos.'),
('LLM generativo','Clasificación referida a la empresa objetivo con instrucción fija y evidencia textual.','Coste, variabilidad, respuestas inválidas y posible conocimiento posterior. Guardar versión, instrucciones y todas las salidas.')
],[1.35,2.6,2.8])
p('VADER y TF IDF con un clasificador lineal podrían añadirse como referencias secundarias. Los embeddings [5] permitirían representar temas y significado, pero quedarían como extensión para no dispersar las dos preguntas principales. No se entrenará un LLM desde cero.')
h('Cómo decidir qué sistema interpreta mejor')
p('Se etiquetará manualmente una muestra de aproximadamente 300 titulares, seleccionada para incluir varios valores, periodos y tipos de evento. Dos evaluadores, sin ver precios posteriores ni salidas de los modelos, clasificarán el sentimiento respecto a la empresa. Se medirán acuerdo entre evaluadores, macro F1, precisión y exhaustividad por clase. Los desacuerdos se resolverán con un criterio documentado.')
p('Las instrucciones distinguirán valoración favorable, desfavorable, neutralidad y casos ambiguos. Si la muestra se equilibra artificialmente por clases, se explicará que no representa la prevalencia natural. Se registrará también el porcentaje de salidas inválidas del LLM y el tiempo y coste de cada método. El modelo generativo recibirá solo el texto y la empresa objetivo, sin acceso a rendimientos ni búsqueda externa.')
h('Construcción de variables comparables')
p('Se eliminarán duplicados y se comprobará la asignación de noticias a empresas. Se agregarán señales por empresa y jornada, separando intensidad positiva e intensidad negativa, número de noticias y proporción neutral. La ausencia de noticias tendrá un indicador propio. Se aplicará una escala de intensidad común definida con entrenamiento, sin interpretar los valores brutos de sistemas distintos como equivalentes.')

d.add_page_break(); h('Análisis de la asimetría entre noticias positivas y negativas')
p('Primero se describirán correlaciones de Pearson y Spearman entre sentimiento y rendimientos anteriores, contemporáneos y posteriores. El contraste principal utilizará una regresión de panel con intensidad positiva y negativa separadas, efectos de empresa y controles de mercado, sector, volumen de noticias y movimientos previos. Se incorporará tipo de evento cuando pueda clasificarse con fiabilidad.')
p('La intensidad negativa se codificará como magnitud no negativa. Si los coeficientes positivo y negativo tienen los signos esperados, se contrastará si su suma difiere de cero: una suma negativa indicaría una asociación negativa mayor en valor absoluto, para cambios comparables en la escala. Se presentarán ambos coeficientes e intervalos de incertidumbre; no bastará con que uno sea significativo y el otro no.')
p('La magnitud económica se expresará en puntos porcentuales de rendimiento para un cambio predefinido de intensidad, además de estimaciones estandarizadas. El análisis se repetirá con los tres sistemas para comprobar si la conclusión depende de la medición del sentimiento. La medida del sistema con mejor acuerdo humano será la referencia interpretativa, elegida sin consultar el resultado bursátil.')
h('Comparación de la capacidad predictiva')
table(['Variante','Información de entrada','Comparación'],[
('A Referencia','Precios, rendimientos previos, volumen y mercado.','Qué se puede anticipar sin noticias.'),
('B Diccionario','Variables de A y señales del diccionario.','Aportación incremental del método léxico.'),
('C FinBERT','Variables de A y señales de FinBERT.','Aportación incremental del modelo contextual.'),
('D LLM','Variables de A y señales del LLM.','Aportación incremental del modelo generativo.')
],[1.25,3.2,2.3])
p('Se utilizará Ridge para rendimiento continuo y regresión logística para dirección. Como extensión se probará XGBoost o LightGBM. Cada comparación mantendrá iguales fechas, empresas, variables de control y presupuesto de ajuste. Los rasgos adicionales de eventos o incertidumbre del LLM se analizarían aparte para no confundir una mejor medición con más información de entrada.')
h('Resultados y criterio para comparar sistemas')
p('El horizonte principal será una sesión; tres y cinco sesiones serán secundarios. La mejora del MAE frente a la referencia será la medida predictiva principal, acompañada de R cuadrado fuera de muestra. Para dirección se informará exactitud equilibrada y AUC. Se estimarán intervalos de las diferencias mediante remuestreo por bloques de fechas, preservando juntas las empresas de cada fecha. No se declarará un ganador concluyente si las diferencias son inciertas o inestables entre periodos.')

d.add_page_break(); h('Alineación temporal y controles de validez')
p('Si solo conocemos el día de publicación, todas las noticias de t se considerarán disponibles al terminar esa jornada. La ventana posterior comenzará en la apertura de la siguiente sesión y finalizará al cierre de la sesión 1, 3 o 5 desde esa entrada. Esta definición evita utilizar noticias de un día para simular decisiones anteriores a su publicación, pero no mide la reacción inmediata ni el salto nocturno. Con horas fiables podría añadirse un análisis específico de esa reacción.')
p('Se separarán cronológicamente entrenamiento, validación y prueba final por fechas completas para todas las empresas. Se excluirán etiquetas cuyos intervalos futuros crucen la frontera entre conjuntos. La limpieza aprendida, normalización y ajuste de parámetros usarán solo los datos permitidos en cada etapa [6]. Se atenderá a la dependencia temporal, entre empresas y a horizontes solapados en la inferencia.')
p('Se comprobarán ajustes de precios, cambios de ticker, cobertura desigual, selección de empresas y artículos que describen movimientos ya ocurridos. Se repetirá el análisis sin estos últimos. Las pruebas principales se fijarán antes de consultar los resultados y las exploraciones adicionales se identificarán como tales. Correlación, capacidad predictiva y causalidad se mantendrán como conceptos distintos.')
p('Los modelos preentrenados y las versiones recientes de los diccionarios pueden incorporar información posterior al periodo estudiado. Se documentará su procedencia y se evaluará esta limitación. Si no puede descartarse contaminación, se presentará la comparación como retrospectiva y no como una estrategia históricamente ejecutable. Un modelo más complejo no se supondrá superior de antemano.')
h('Alcance y productos del trabajo')
p('El núcleo entregará una auditoría de FNSPID, una comparación lingüística, estimaciones de la asimetría y una evaluación predictiva fuera de muestra. Una simulación de inversión sería secundaria y necesitaría costes y reglas explícitas. La ausencia de predicción o asimetría constituirá un hallazgo válido si la precisión de las estimaciones permite valorar su alcance.')
p('Como planificación provisional: una semana para auditar y preparar datos; otra para etiquetado, diccionario y FinBERT; una tercera para LLM y modelos; y una cuarta para robustez y redacción. Se fijará el tamaño de la muestra común según recursos. Se conservarán versiones, instrucciones y decisiones y se declarará el uso de IA de apoyo en la memoria.')
h('Referencias iniciales')
refs=[
'[1] Dong, Z., Fan, X. y Peng, Z. (2024). FNSPID. https://arxiv.org/abs/2402.06698',
'[2] FNSPID. Datos y vista previa. https://huggingface.co/datasets/Zihan1004/FNSPID',
'[3] University of Notre Dame. Loughran McDonald Master Dictionary. https://sraf.nd.edu/loughranmcdonald-master-dictionary/',
'[4] Araci, D. (2019). FinBERT. https://arxiv.org/abs/1908.10063 · https://github.com/ProsusAI/finBERT',
'[5] Sentence Transformers. https://www.sbert.net/docs/quickstart.html',
'[6] scikit learn. TimeSeriesSplit. https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html',
'[7] Baumeister, R. F., Bratslavsky, E., Finkenauer, C. y Vohs, K. D. (2001). Bad is stronger than good. Review of General Psychology, 5(4), 323–370. https://doi.org/10.1037/1089-2680.5.4.323'
]
for x in refs:
 pa=d.add_paragraph(x); pa.paragraph_format.space_after=Pt(4)
 for run in pa.runs: run.font.size=Pt(8.5)
d.core_properties.title='Negatividad de las noticias y respuesta bursátil'
d.core_properties.subject='Asimetría de la respuesta y comparación de sistemas de sentimiento'
d.save(OUT/'Borrador_modelos_noticias_y_bolsa.docx')
print('Documento actualizado')
