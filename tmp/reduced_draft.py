from pathlib import Path
base=Path('tmp/create_draft.py').read_text(encoding='utf-8')
exec(base.split("d.add_paragraph('Noticias financieras y rendimientos bursátiles'")[0])
d.styles['Normal'].paragraph_format.space_after=Pt(6)
d.styles['Normal'].paragraph_format.line_spacing=1.08
d.styles['Subtitle'].font.size=Pt(11)
for name in ['Heading 1','Heading 2']:
 d.styles[name].paragraph_format.space_before=Pt(10)
 d.styles[name].paragraph_format.space_after=Pt(5)
d.add_paragraph('El peso de las noticias negativas a corto y medio plazo','Title')
d.add_paragraph('Borrador de TFM sobre respuesta bursátil y análisis de sentimiento','Subtitle')
p('9 de noviembre de 2026')
h('Pregunta principal y propósito')
p('¿Las noticias negativas tienen un efecto más potente y duradero que las positivas sobre la cotización a corto y medio plazo, medidos a 1 y 20 sesiones bursátiles?')
p('El trabajo abordará esta pregunta desde la psicología y las finanzas conductuales mediante titulares históricos y rendimientos bursátiles. En términos empíricos, se estimará si el sentimiento negativo presenta una asociación de mayor magnitud y persistencia que el positivo. La palabra efecto expresa la pregunta sustantiva; el diseño observacional no permite demostrar una relación causal.')
p('Se compararán únicamente un diccionario financiero y FinBERT como herramientas de medición. La comparación tecnológica será secundaria y servirá para comprobar si la conclusión principal depende de cómo se mide el tono de las noticias. El borrador propone una investigación por realizar y no contiene resultados.')
h('Problema que se quiere resolver')
p('Resumir las noticias mediante un sentimiento medio puede ocultar que la información negativa y positiva tengan distinta relación con las respuestas sociales. También puede ocultar si la relación se concentra al principio, continúa o se revierte. El problema consiste en determinar si esa asimetría aparece en un entorno con resultados observables y fechados y si persiste al pasar del corto al medio plazo.')
p('La utilidad del estudio será aportar evidencia sobre cuándo resulta insuficiente tratar simétricamente la información favorable y desfavorable. Se distinguirán tres cuestiones: el tono del mensaje, su relación con una respuesta posterior y su capacidad para mejorar una predicción. Ninguna se supondrá equivalente a las otras.')
h('Marco psicológico e hipótesis')
p('El sesgo de negatividad ofrece un marco para examinar el posible mayor peso de la información desfavorable [1]. Se contrastarán dos hipótesis relacionadas: las noticias negativas se asocian con una respuesta de mayor magnitud a una sesión; y esa asimetría continúa siendo observable a veinte sesiones. No se presupone que ambas se cumplan.')
p('La permanencia de la diferencia en el rendimiento acumulado no demuestra que la respuesta siga desarrollándose. Se examinará además el tramo entre el cierre de la sesión 1 y el de la 20 para distinguir continuidad, estabilización y reversión. Este desglose utiliza los mismos dos puntos temporales y no añade otro horizonte.')
p('Los datos no miden miedo ni emociones individuales. Una asimetría sería compatible con mecanismos psicológicos, pero también con diferencias en gravedad de los acontecimientos o información económica. No se afirmará que los precios prueban irracionalidad o aversión a las pérdidas. Un resultado simétrico o una relación débil serán hallazgos válidos.')

d.add_heading('Alcance y datos',1).paragraph_format.page_break_before=True
p('Se utilizará FNSPID como fuente inicial de noticias y precios [2]. La muestra provisional será de unas diez empresas con cobertura suficiente durante varios años comunes, sujeto a auditoría. Los criterios de selección se fijarán antes de examinar qué empresas ofrecen mejores resultados. No se realizarán comparaciones específicas por sectores ni se generalizará a todo el mercado.')
p('Se analizarán titulares en inglés con frecuencia diaria. La vista previa contiene noticias sin cuerpo y registros con hora 00:00:00 [3]; por ello no se asumirá precisión intradía. La auditoría revisará fechas, duplicados, relación entre empresa y noticia, cambios de ticker, cobertura y consistencia de precios y ajustes. Se comprobarán las condiciones de uso académico.')
h('Dos herramientas para medir sentimiento')
table(['Sistema','Función','Control necesario'],[
('Loughran y McDonald [4]','Referencia interpretable que identifica términos favorables y desfavorables del ámbito financiero.','Fijar versión y reglas de tratamiento de negaciones. Comprobar su adecuación a titulares.'),
('ProsusAI FinBERT [5]','Modelo contextual financiero que clasifica el texto como positivo negativo o neutro.','Fijar versión y documentar entrenamiento conocido. Sus probabilidades no representan probabilidades de subida bursátil.')
],[1.5,2.6,2.65])
p('No se utilizará un LLM generativo ni se compararán embeddings o redes predictivas. Ambos sistemas procesarán exactamente las mismas noticias. Se construirán intensidades positiva y negativa separadas por empresa y jornada y se registrará el número de noticias. La ausencia de noticias tendrá un indicador propio y no se confundirá con neutralidad. Los resultados de escalas distintas no se tratarán como directamente equivalentes.')
h('Comprobación lingüística acotada')
p('Se revisará manualmente una muestra común de unos 150 titulares de varias empresas y periodos. Dos evaluadores clasificarán el tono respecto a la empresa sin consultar rendimientos posteriores ni salidas de los sistemas. Se documentará el acuerdo y se resolverán discrepancias. Macro F1 y la matriz de errores resumirán el desempeño de los dos métodos.')
p('Esta muestra tendrá una función de validación y diagnóstico, no constituirá otro estudio independiente. El sistema con mejor acuerdo humano se empleará como medida principal, decidido sin observar los resultados bursátiles. El segundo se utilizará para comprobar si la conclusión sobre asimetría se mantiene. Una noticia negativa seguida de una subida no se considerará automáticamente mal clasificada.')
h('Definición de corto y medio plazo')
p('Los plazos serán 1 y 20 sesiones bursátiles, no días naturales. Si solo se conoce la fecha de publicación, las noticias de t se considerarán disponibles al terminar esa jornada. La ventana comenzará en la apertura de la siguiente sesión y terminará al cierre de la sesión 1 o 20. Se usarán rendimientos, no niveles de precios, para comparar empresas.')
p('Esta elección excluye la reacción durante la publicación y el salto hasta la apertura siguiente. El estudio responderá sobre la evolución posterior a una información ya difundida. Si los datos no permiten observar la reacción inmediata, no se afirmará que una ausencia de asociación posterior significa ausencia de reacción total a la noticia.')

d.add_heading('Análisis principal de potencia y duración',1).paragraph_format.page_break_before=True
table(['Dimensión','Medición','Interpretación'],[
('Potencia a corto plazo','Comparación de la magnitud asociada a intensidad positiva y negativa a una sesión.','Si la asociación negativa es mayor para cambios comparables de intensidad.'),
('Resultado a medio plazo','La misma comparación sobre el rendimiento acumulado hasta la sesión 20.','Si la diferencia inicial permanece o cambia en el acumulado.'),
('Duración de la respuesta','Rendimiento del cierre de la sesión 1 al cierre de la 20.','Si después del primer tramo hay continuación estabilización o reversión.')
],[1.35,2.7,2.7])
p('Se empleará una única especificación de regresión de panel aplicada a los intervalos definidos. Incluirá intensidades positiva y negativa, efectos de empresa, rendimiento del mercado durante la ventana y controles previos de rendimiento, volatilidad y volumen de noticias. Los controles previos deberán estar disponibles al inicio de la ventana. Para la evaluación predictiva no se utilizará el rendimiento futuro del mercado como entrada.')
p('La intensidad negativa se expresará como magnitud no negativa. Bajo los signos esperados, se contrastará la igualdad de magnitudes mediante la suma de los coeficientes positivo y negativo. Se informarán ambos coeficientes, sus intervalos y el contraste directo; no bastará con que uno sea significativo y el otro no. Los cambios de intensidad utilizados para interpretar magnitud se definirán de forma comparable y sin mirar los rendimientos.')
p('Los resultados se expresarán en puntos porcentuales de rendimiento y con intervalos de incertidumbre. Se considerará la dependencia temporal, entre empresas y entre ventanas de veinte sesiones solapadas. Se limitarán los contrastes a los necesarios para las dos hipótesis y su desglose temporal, teniendo en cuenta su multiplicidad.')
h('Comprobación predictiva secundaria')
p('Se utilizará un solo modelo sencillo, Ridge, con una referencia de precios previos, volumen y contexto conocido, y dos versiones que añadan el sentimiento del diccionario o de FinBERT. Las tres usarán las mismas empresas y fechas. Se comparará la mejora del error absoluto medio respecto a la referencia dentro de cada horizonte. No se comparará directamente el error bruto de un día con el de veinte, porque tienen distinta escala y dificultad.')
p('La separación de entrenamiento, validación y prueba será cronológica por fechas completas para todas las empresas. Se evitarán etiquetas que crucen fronteras entre conjuntos y las transformaciones se ajustarán únicamente con entrenamiento [6]. Este análisis indicará si el sentimiento añade información predictiva; no habrá optimización de estrategias, bot ni simulación de inversión.')
h('Una comprobación esencial de robustez')
p('Se repetirá el análisis principal excluyendo titulares que ya describen movimientos del precio. El criterio de exclusión se fijará antes de contrastar los resultados. Así se examinará cuánto depende la asociación de noticias que narran lo que acaba de ocurrir. Se mantendrán las comprobaciones de integridad y alineación temporal, sin abrir una batería adicional de modelos.')

d.add_heading('Utilidad social y transferencia a otros ámbitos',1).paragraph_format.page_break_before=True
p('La bolsa se utilizará como caso de estudio de la relación entre información pública y respuesta agregada. La aportación transferible será un procedimiento para evaluar por separado mensajes favorables y desfavorables, distinguir intensidad y duración y verificar si una herramienta de sentimiento ayuda a comprender respuestas reales.')
table(['Ámbito','Uso potencial','Qué habría que validar'],[
('Salud y comunicación de riesgos','Examinar diferencias entre mensajes de amenaza y beneficio y su duración.','Comprensión percepción de riesgo y conducta; no trasladar coeficientes bursátiles a decisiones de salud.'),
('Comunicación pública y crisis','Planificar seguimiento de información adversa y evolución de la confianza.','Exposición confianza y conducta con datos propios y control del acontecimiento real.'),
('Reputación y experiencia de usuario','Estudiar si incidencias y reseñas negativas se relacionan de forma asimétrica con abandono o confianza.','Lenguaje del dominio datos de usuarios y validez de las medidas en ese contexto.')
],[1.35,2.65,2.75])
p('No se extrapolarán automáticamente tamaños de asociación, horizontes temporales ni el modelo ganador. Cada aplicación necesita datos y validación propios. Un futuro experimento con personas permitiría estudiar de forma más directa el encuadre del mensaje, la percepción de riesgo y la confianza; no se incluye en el alcance de este TFM.')
h('Límites y estructura de la memoria')
p('La observación no permite separar por completo el lenguaje de la gravedad económica de los hechos. Nuevas noticias durante veinte sesiones pueden explicar parte del resultado. También se documentará la posible exposición de modelos o diccionarios a información posterior: si no puede descartarse, el análisis se presentará como retrospectivo y no como una estrategia históricamente ejecutable. La validez se limitará a la muestra observada.')
p('Distribución orientativa de 30 páginas: portada índice y resumen de hasta 150 palabras, 2; contexto problema y marco psicológico, 5; objetivos e hipótesis, 2; datos y metodología, 7; resultados, 6; discusión transferencia y conclusiones, 4; referencias, 2; anexo breve y declaración del uso de IA, 2. Total, 30 páginas incluyendo todos los apartados.')
h('Referencias iniciales')
refs=[
'[1] Baumeister, R. F., Bratslavsky, E., Finkenauer, C. y Vohs, K. D. (2001). Bad is stronger than good. Review of General Psychology, 5(4), 323–370. https://doi.org/10.1037/1089-2680.5.4.323',
'[2] Dong, Z., Fan, X. y Peng, Z. (2024). FNSPID. https://arxiv.org/abs/2402.06698',
'[3] FNSPID. Datos y vista previa. https://huggingface.co/datasets/Zihan1004/FNSPID',
'[4] University of Notre Dame. Loughran McDonald Master Dictionary. https://sraf.nd.edu/loughranmcdonald-master-dictionary/',
'[5] Araci, D. (2019). FinBERT. https://arxiv.org/abs/1908.10063 · https://github.com/ProsusAI/finBERT',
'[6] scikit learn. TimeSeriesSplit. https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html'
]
for x in refs:
 pa=d.add_paragraph(x); pa.paragraph_format.space_after=Pt(3)
 for run in pa.runs: run.font.size=Pt(8)
d.core_properties.title='El peso de las noticias negativas a corto y medio plazo'
d.core_properties.subject='Borrador de TFM con dos métodos y horizontes de 1 y 20 sesiones'
d.save(OUT/'Borrador_modelos_noticias_y_bolsa.docx')
print('Borrador reducido guardado')
