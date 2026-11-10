from pathlib import Path
base=Path('tmp/create_draft.py').read_text(encoding='utf-8')
exec(base.split("d.add_paragraph('Noticias financieras y rendimientos bursátiles'")[0])
d.styles['Normal'].paragraph_format.space_after=Pt(6)
d.styles['Normal'].paragraph_format.line_spacing=1.08
d.styles['Subtitle'].font.size=Pt(11)
d.add_paragraph('El peso de las noticias negativas en los mercados financieros','Title')
d.add_paragraph('Borrador de TFM sobre asimetría persistencia y reversión mediante análisis de sentimiento','Subtitle')
p('9 de noviembre de 2026')
h('Enfoque y aportación del trabajo')
p('El trabajo estudiará si el tono negativo de las noticias financieras presenta una relación más intensa y duradera con los rendimientos posteriores que el tono positivo. Su centro será una cuestión de ciencias sociales y finanzas conductuales: el peso diferencial de la información favorable y desfavorable y la evolución temporal de la respuesta del mercado. La inteligencia artificial se utilizará para medir el sentimiento y comprobar la sensibilidad de los resultados al método de medición.')
p('Se analizarán titulares históricos de FNSPID y cotizaciones de varias empresas con frecuencia diaria. Se distinguirán asociación inicial, continuación y reversión posterior. No se presupone que las noticias permitan obtener rentabilidades ni que exista una asimetría. El documento plantea una investigación por realizar y no presenta resultados empíricos.')
h('Pregunta principal')
p('¿El sentimiento negativo de las noticias financieras presenta una relación más intensa y persistente con los rendimientos bursátiles posteriores que el sentimiento positivo?')
h('Preguntas secundarias')
p('Primera: ¿la asociación se concentra en la siguiente sesión, continúa durante las sesiones posteriores o cambia de signo en un horizonte de aproximadamente un mes? Segunda: ¿el sentimiento aporta capacidad predictiva adicional frente a precios, volumen y contexto de mercado? Tercera: ¿las conclusiones sobre asimetría y evolución temporal se mantienen al utilizar un diccionario financiero, FinBERT y un LLM?')
h('Marco psicológico e hipótesis')
p('La hipótesis de asimetría se vincula con el sesgo de negatividad, entendido como el posible mayor peso de la información desfavorable [7]. La continuidad de la asociación podría ser compatible con un ajuste gradual o atención limitada; una asociación inicial seguida de otra de signo contrario podría ser compatible con sobrerreacción y corrección. Estos mecanismos serán interpretaciones a contrastar con explicaciones alternativas, no conclusiones automáticas.')
p('Se contrastará una hipótesis principal de mayor magnitud de la asociación negativa frente a la positiva. La persistencia y la reversión se tratarán como patrones alternativos que deben distinguirse empíricamente. Una relación pequeña, simétrica o inestable será también un resultado relevante.')
p('Noticias y cotizaciones no miden directamente miedo, emociones ni decisiones individuales. El sentimiento del texto no equivale al sentimiento de los inversores. No se afirmará que los precios demuestran miedo, causalidad, irracionalidad o aversión a las pérdidas. Una respuesta mayor puede reflejar diferencias reales en la gravedad de los acontecimientos económicos.')

d.add_page_break(); h('Problema que se quiere resolver')
p('El problema es determinar si los sistemas que resumen la información mediante una única puntuación de sentimiento pierden una diferencia relevante: que mensajes negativos y positivos puedan asociarse con respuestas de distinta intensidad y duración. Además, clasificar bien el tono de un mensaje no implica anticipar bien una respuesta social. Confundir ambas capacidades puede llevar a escoger herramientas sofisticadas que no aportan información útil para decidir.')
p('La investigación abordará este problema comparando polaridades, horizontes y métodos sobre un mismo conjunto de datos. La bolsa ofrece un entorno con resultados observables y fechados, pero se utilizará como caso de estudio de la relación entre información pública y comportamiento agregado, sin tratar los precios como una medida directa de emoción. El resultado esperado es establecer qué aporta la negatividad, durante cuánto tiempo y con qué grado de dependencia del instrumento de medición.')
h('Utilidad y posibles aplicaciones fuera de la bolsa')
table(['Ámbito','Aplicación potencial','Validación adicional necesaria'],[
('Comunicación de salud','Estudiar si mensajes de amenaza y mensajes de beneficio se relacionan con respuestas de diferente duración.','Medir comprensión, percepción de riesgo y conductas concretas con un diseño propio; no trasladar efectos bursátiles a decisiones clínicas.'),
('Comunicación pública y de crisis','Evaluar la duración de respuestas a noticias adversas y planificar el seguimiento informativo.','Recoger exposición, confianza y conducta, separando el efecto del mensaje del acontecimiento real.'),
('Reputación y experiencia de usuario','Analizar si reseñas o incidencias negativas se relacionan con abandono o pérdida de confianza de forma asimétrica.','Usar datos de usuarios y eventos de producto; comprobar vocabulario y validez de la medida en ese contexto.'),
('Información política y social','Examinar negatividad, atención y persistencia en la respuesta a mensajes públicos.','Medir actitudes o participación y controlar selección de exposición, fuente y contexto; no inferirlas a partir de precios.')
],[1.35,2.6,2.8])
p('Lo transferible sería el procedimiento: separar información positiva y negativa, distinguir tono de respuesta, evaluar varios horizontes y validar la herramienta antes de utilizarla para decidir. No se extrapolarán automáticamente coeficientes, plazos, umbrales ni el modelo ganador. Cada ámbito requiere datos, lenguaje, variables de resultado y evaluación ética propios.')
p('Como paso posterior podría realizarse un experimento con personas, asignando al azar versiones favorables y desfavorables de información comparable y midiendo percepción de riesgo, confianza y decisiones. Ese estudio permitiría examinar mecanismos psicológicos de forma más directa. Quedará como línea futura y no forma parte del alcance empírico de este TFM.')

d.add_page_break(); h('Datos y alcance de la investigación')
p('FNSPID integra noticias y precios históricos [1]. Se auditará su cobertura antes de elegir el periodo definitivo. Como alcance provisional se plantean entre 20 y 30 empresas de varios sectores y al menos varios años comunes, si la calidad lo permite. Los criterios de inclusión se fijarán por disponibilidad, continuidad y calidad de datos antes de examinar los resultados financieros. Las conclusiones se limitarán a las empresas y periodos observados.')
p('Se comenzará con titulares en inglés. La vista previa contiene registros sin cuerpo de noticia y con hora 00:00:00 [2], por lo que no se asumirá precisión intradía. Se comprobarán duplicados, fechas, cambios de ticker, vinculación entre noticia y empresa, precios ajustados y noticias que describen movimientos ya ocurridos. Se verificará también la compatibilidad de las condiciones de uso con el trabajo académico.')
h('Medición del sentimiento')
table(['Método','Función en el estudio','Limitación a controlar'],[
('Diccionario financiero de Loughran y McDonald [3]','Referencia interpretable mediante términos favorables y desfavorables.','Vocabulario, negaciones y pérdida de contexto. Validar su adaptación a titulares.'),
('ProsusAI FinBERT [4]','Clasificación contextual financiera en positivo, negativo y neutro.','Sus probabilidades de clase no son probabilidades de subida del precio. Fijar versión y revisar procedencia.'),
('LLM generativo','Clasificación del tono respecto a la empresa objetivo con instrucciones fijas.','Conocimiento posterior, variabilidad, coste y salidas inválidas. Guardar instrucciones, versión y respuestas.')
],[1.65,2.45,2.65])
p('Se emplearán las mismas noticias y empresas para comparar los métodos. Se construirán intensidades positiva y negativa por separado, proporción neutral, dispersión y número de noticias por empresa y jornada. Se distinguirá ausencia de noticias de neutralidad. La escala comparable entre métodos se definirá sin utilizar rendimientos futuros. No se compararán directamente valores brutos con significados distintos.')
h('Validación de la medida')
p('Una muestra de aproximadamente 300 titulares se etiquetará por dos evaluadores, sin mostrar cotizaciones futuras ni resultados de los sistemas. Se documentará el acuerdo y se resolverán discrepancias mediante criterios explícitos. Se utilizarán macro F1 y resultados por clase para distinguir calidad lingüística de utilidad predictiva. Si se fuerza equilibrio de clases, se advertirá que la muestra no refleja la prevalencia natural.')
p('El método con mejor acuerdo humano será la medida de referencia para la interpretación principal, elegido sin consultar el resultado bursátil. Los otros dos permitirán comprobar robustez. Se revisará una selección de errores para valorar si el modelo identifica el sentimiento sobre la empresa correcta. La extracción adicional de eventos por el LLM requerirá su propia validación.')

d.add_page_break(); h('Diseño temporal y resultados observables')
p('Si solo se dispone del día, las noticias de t se considerarán disponibles al finalizar esa jornada. El intervalo posterior comenzará en la apertura de la siguiente sesión. Se analizarán horizontes acumulados de 1, 5 y 20 sesiones, hasta el cierre de la sesión correspondiente. Esto estudia la evolución posterior a una información ya difundida, no la reacción inmediata ni el salto nocturno. La medición inmediata quedará fuera del núcleo salvo que la auditoría confirme horas fiables.')
p('Para distinguir persistencia de un movimiento inicial que simplemente permanece en el acumulado, se separarán intervalos sin solapamiento dentro de cada evento: apertura de la sesión 1 a su cierre; cierre de la sesión 1 al cierre de la 5; y cierre de la 5 al cierre de la 20. Se comparará el rendimiento del mercado durante los mismos intervalos. Los horizontes se contarán en sesiones bursátiles, no en días naturales.')
table(['Patrón','Evidencia que buscaríamos','Límite interpretativo'],[
('Concentración inicial','Asociación en la primera sesión y poca relación incremental después.','No permite observar cuánto ajuste ocurrió antes de la apertura.'),
('Continuación','Relación del mismo signo en intervalos posteriores, además del inicial.','Puede reflejar noticias nuevas u otros factores omitidos.'),
('Reversión','Relación inicial y posterior de signo contrario, considerando su magnitud.','No demuestra por sí sola sobrerreacción psicológica.')
],[1.25,2.75,2.75])
h('Análisis de asimetría y controles')
p('Se estimarán regresiones de panel para cada intervalo con intensidades positiva y negativa separadas, efectos de empresa y controles de mercado o fecha adecuadamente especificados, movimientos previos, volatilidad y volumen de noticias. Se controlará tipo de evento cuando sea viable. Se repetirá el análisis excluyendo titulares que narran subidas o caídas ya ocurridas y se examinará la influencia de valores y episodios extremos.')
p('La intensidad negativa será una magnitud no negativa. Si los coeficientes muestran los signos esperados, se contrastará su simetría mediante la suma de ambos: una suma negativa indicaría mayor asociación negativa en valor absoluto para cambios comparables de intensidad. Se mostrarán estimaciones e intervalos, sin deducir asimetría porque un coeficiente sea significativo y el otro no. La asimetría a una sesión será el contraste principal; los posteriores evaluarán su evolución.')
h('Papel de la predicción')
p('Se comparará una referencia basada en precios, volumen y mercado con versiones que añadan cada medida de sentimiento, manteniendo el mismo modelo y muestra. Ridge será la referencia para rendimientos; una regresión logística de dirección podrá servir como análisis secundario. Se comparará mejora del MAE y R cuadrado fuera de muestra dentro de cada horizonte. Una escala mayor de rentabilidad a 20 sesiones no se interpretará como mayor capacidad predictiva.')

d.add_page_break(); h('Validez y límites de las conclusiones')
p('La evaluación predictiva será cronológica por fechas completas para todas las empresas, con entrenamiento, validación y prueba final. Se excluirán etiquetas que crucen sus fronteras y las transformaciones se ajustarán únicamente con datos permitidos [6]. La inferencia considerará dependencia entre empresas, temporal y por ventanas de rendimiento solapadas. Se fijarán los contrastes principales y se atenderá a la multiplicidad de horizontes y métodos.')
p('Los nuevos acontecimientos durante las 20 sesiones pueden explicar parte del resultado. Se documentará esta limitación y se estudiará la sensibilidad al flujo posterior de noticias sin utilizarlo como predictor disponible en el origen. La correlación no establecerá causalidad: las noticias pueden reflejar información ya conocida, fundamentales o cambios generales del mercado.')
p('Se documentarán versiones y datos de entrenamiento conocidos de los modelos y diccionarios. La posible exposición a información posterior impide asumir una simulación históricamente ejecutable. Si no puede descartarse contaminación, el resultado se presentará como comparación retrospectiva. No se declarará un sistema superior si sus diferencias son inciertas o inestables.')
h('Estructura propuesta para una memoria de 30 páginas')
table(['Apartado','Páginas'],[
('Portada índice y resumen ejecutivo de hasta 150 palabras','2'),
('Contexto problema relevancia social y marco psicológico','5'),
('Preguntas objetivos e hipótesis','2'),
('Datos medición y metodología','8'),
('Resultados de asimetría evolución temporal y robustez','6'),
('Discusión transferencia a otros ámbitos y conclusiones','3'),
('Referencias','2'),
('Anexo breve con declaración del uso de IA y detalles esenciales','2'),
('Total incluyendo todos los apartados','30')
],[5.75,1])
p('El núcleo excluye un bot de trading, optimización de carteras y una comparación extensa de redes predictivas. La memoria priorizará resultados conductuales y sus límites. Los detalles técnicos reproducibles se conservarán en archivos de trabajo; cualquier material adicional se entregará conforme a lo permitido por la titulación. Las páginas asignadas son orientativas y se ajustarán tras la auditoría.')
h('Referencias iniciales')
refs=[
'[1] Dong, Z., Fan, X. y Peng, Z. (2024). FNSPID. https://arxiv.org/abs/2402.06698',
'[2] FNSPID. Datos y vista previa. https://huggingface.co/datasets/Zihan1004/FNSPID',
'[3] University of Notre Dame. Loughran McDonald Master Dictionary. https://sraf.nd.edu/loughranmcdonald-master-dictionary/',
'[4] Araci, D. (2019). FinBERT. https://arxiv.org/abs/1908.10063 · https://github.com/ProsusAI/finBERT',
'[6] scikit learn. TimeSeriesSplit. https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html',
'[7] Baumeister, R. F., Bratslavsky, E., Finkenauer, C. y Vohs, K. D. (2001). Bad is stronger than good. Review of General Psychology, 5(4), 323–370. https://doi.org/10.1037/1089-2680.5.4.323'
]
for x in refs:
 pa=d.add_paragraph(x); pa.paragraph_format.space_after=Pt(3)
 for run in pa.runs: run.font.size=Pt(8)
d.core_properties.title='El peso de las noticias negativas en los mercados financieros'
d.core_properties.subject='Borrador de TFM sobre asimetría persistencia y reversión'
for pa in d.paragraphs:
 if '[6]' in pa.text or '[7]' in pa.text:
  for run in pa.runs: run.text=run.text.replace('[6]','[5]').replace('[7]','[6]')
d.save(OUT/'Borrador_modelos_noticias_y_bolsa.docx')
print('Borrador actualizado')
