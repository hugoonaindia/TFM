from pathlib import Path
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

# Síntesis originales de lectura, no traducciones integrales de los artículos.
papers = [
('Heston y Sinha 2017', 'Noticias frente a sentimiento y predicción de rendimientos bursátiles',
'Heston, S. L., y Sinha, N. R. (2017). News vs. Sentiment: Predicting Stock Returns from News Stories. Financial Analysts Journal, 73(3), 67–83.',
'https://doi.org/10.2469/faj.v73.n3.3',
'Texto local: documento de trabajo FEDS 2016-048, de junio de 2016. La publicación definitiva es de 2017.',
'Pregunta y método. Examina si el tono de más de 900 000 noticias sobre empresas permite anticipar rendimientos y durante cuánto tiempo. Utiliza un sistema neuronal de Thomson Reuters y compara señales construidas con noticias diarias y semanales.',
'Hallazgo principal. Las señales diarias anticipan rendimientos durante uno o dos días; la agregación semanal mantiene capacidad predictiva durante más tiempo, hasta un trimestre en el manuscrito. Las noticias positivas se incorporan con rapidez y las negativas muestran una respuesta más retrasada, parte de ella alrededor del anuncio posterior de resultados.',
'Utilidad para el TFM. Es el antecedente más próximo a la hipótesis de distinta duración entre polaridades. Justifica estudiar por separado intensidad y horizonte. No demuestra que cualquier titular negativo tenga una asociación mayor ni que veinte sesiones sea el plazo óptimo. Sus ventanas, agregación y medida propietaria difieren de las previstas en nuestro proyecto.'),
('Tetlock 2007', 'Dar contenido al sentimiento inversor y el papel de los medios en la bolsa',
'Tetlock, P. C. (2007). Giving Content to Investor Sentiment: The Role of Media in the Stock Market. The Journal of Finance, 62(3), 1139–1168.',
'https://doi.org/10.1111/j.1540-6261.2007.01232.x',
'Texto local: copia del artículo publicado.',
'Pregunta y método. Estudia la relación entre el pesimismo de una columna diaria del Wall Street Journal y el comportamiento agregado del mercado. Convierte el lenguaje en indicadores cuantitativos y analiza su relación temporal con precios y volumen.',
'Hallazgo principal. Un mayor pesimismo anticipa presión bajista seguida de reversión. Los niveles inusualmente altos o bajos de pesimismo se relacionan con mayor volumen. El resultado es compatible con presión transitoria vinculada al sentimiento y a las necesidades de liquidez, según la interpretación del autor.',
'Utilidad para el TFM. Introduce una alternativa a la persistencia: una asociación inicial puede deshacerse después. Conviene distinguir el rendimiento acumulado a veinte sesiones del movimiento entre los cierres de las sesiones 1 y 20. La evidencia agregada de una columna no se traslada automáticamente a titulares de empresas; tampoco identifica por sí sola un mecanismo psicológico causal.'),
('Tetlock y colaboradores 2008', 'Más que palabras para medir los fundamentos de las empresas',
'Tetlock, P. C., Saar-Tsechansky, M., y Macskassy, S. (2008). More Than Words: Quantifying Language to Measure Firms’ Fundamentals. The Journal of Finance, 63(3), 1437–1467.',
'https://doi.org/10.1111/j.1540-6261.2008.01362.x',
'Texto local: manuscrito de agosto de 2006, anterior a la publicación.',
'Pregunta y método. Relaciona la proporción de palabras negativas de noticias empresariales con beneficios contables y rendimientos posteriores. El texto financiero se trata como una posible fuente de información sobre la situación económica de la empresa.',
'Hallazgo principal. El lenguaje negativo anticipa menores beneficios y los precios incorporan brevemente de forma incompleta la información que contiene. La capacidad predictiva es mayor cuando las noticias se centran en los fundamentos empresariales.',
'Utilidad para el TFM. Es esencial para evitar interpretar toda negatividad como miedo o irracionalidad. Una caída posterior puede reflejar información económica real. El análisis debe separar tono y rendimiento, mantener controles previos y reconocer factores omitidos. Una relación entre lenguaje negativo y cotización no demuestra que el lenguaje produzca la caída. El manuscrito local permite estudiar el argumento, pero las tablas que se citen deberán cotejarse con la versión final.'),
('García 2013', 'El sentimiento durante las recesiones',
'García, D. (2013). Sentiment during Recessions. The Journal of Finance, 68(3), 1267–1300.',
'https://doi.org/10.1111/jofi.12027',
'Texto local: documento de trabajo fechado el 23 de mayo de 2011.',
'Pregunta y método. Analiza noticias financieras del New York Times entre 1905 y 2005. Mide palabras positivas y negativas y estudia la relación con rendimientos del Dow Jones, diferenciando recesiones y expansiones.',
'Hallazgo principal. La capacidad de anticipar rendimientos a partir del contenido periodístico se concentra en las recesiones. El contexto económico condiciona la relación entre tono y precios; una misma señal textual no tiene por qué funcionar igual a lo largo del tiempo.',
'Utilidad para el TFM. Ayuda a explicar por qué los resultados pueden variar entre periodos y por qué la muestra temporal importa. No obliga a añadir una comparación por regímenes al alcance acordado. Sí exige describir qué episodios contiene la muestra y moderar la generalización. El estudio es agregado y utiliza textos completos históricos; no valida directamente nuestro diseño de titulares empresariales ni demuestra que la causa sea una mayor sensibilidad emocional.'),
('Tetlock 2011', 'Noticias repetidas y reacción de los inversores a información antigua',
'Tetlock, P. C. (2011). All the News That’s Fit to Reprint: Do Investors React to Stale Information? The Review of Financial Studies, 24(5), 1481–1512.',
'https://doi.org/10.1093/rfs/hhq141',
'Texto local: manuscrito de febrero de 2008. No es la versión definitiva de 2011.',
'Pregunta y método. Estudia si el mercado responde a noticias que contienen información ya conocida. El manuscrito usa noticias de empresas del S&P 500 e indicadores de información antigua relacionados con noticias previas, cobertura y liquidez.',
'Hallazgo principal. Las reacciones a noticias antiguas revierten parcialmente durante la semana posterior. La reversión es menor, o aparece continuación, cuando la información es más nueva. Los resultados son compatibles con una sobrerreacción a contenido redundante, especialmente vinculada a la actividad de pequeños operadores.',
'Utilidad para el TFM. La repetición de noticias puede confundirse con persistencia del sentimiento o con múltiples acontecimientos independientes. Conviene revisar duplicados y conservar su procedencia. Eliminar copias idénticas no detecta todas las reformulaciones del mismo hecho. Tampoco toda repetición es un error: puede representar nueva difusión. No debe atribuirse al artículo final una técnica concreta del manuscrito sin cotejar ambas versiones.'),
('Bask y colaboradores 2024', 'Sentimiento de los medios y rendimientos bursátiles',
'Bask, M., Forsberg, L., y Östling, A. (2024). Media sentiment and stock returns. The Quarterly Review of Economics and Finance, 94, 303–311.',
'https://doi.org/10.1016/j.qref.2024.02.008',
'Texto local: artículo publicado de acceso abierto, nueve páginas.',
'Pregunta y método. Utiliza 35 344 noticias del Financial Times sobre 40 empresas que han pertenecido al Dow Jones, durante 2005–2018. Construye un factor de sentimiento negativo y examina su contribución a distintos modelos de valoración de activos y subperiodos.',
'Hallazgo principal. El factor presenta una prima estadísticamente identificada en cinco de las nueve especificaciones de modelos y muestras consideradas. La evidencia cambia con el modelo y el subperiodo; no constituye una regularidad uniforme.',
'Utilidad para el TFM. Aporta evidencia reciente de que el tono negativo puede contener información relevante para rendimientos. Su objetivo es explicar diferencias entre rendimientos medios de activos, no contrastar nuestra asimetría a 1 y 20 sesiones. Un factor valorado no equivale a una caída inmediata tras una noticia negativa. Debe utilizarse la publicación de 2024: el documento de trabajo de 2020 empleaba otra muestra y ofrecía conclusiones distintas.'),
('Baumeister y colaboradores 2001', 'Lo malo tiene más fuerza que lo bueno',
'Baumeister, R. F., Bratslavsky, E., Finkenauer, C., y Vohs, K. D. (2001). Bad Is Stronger Than Good. Review of General Psychology, 5(4), 323–370.',
'https://doi.org/10.1037/1089-2680.5.4.323',
'Texto local: copia del artículo publicado. Revisión psicológica, no estudio bursátil.',
'Pregunta y método. Reúne evidencia de diferentes ámbitos sobre si los acontecimientos y la información negativos pesan más que sus equivalentes positivos. Considera, entre otros, impresiones, aprendizaje, relaciones y procesamiento de información.',
'Hallazgo principal. La revisión describe una tendencia amplia a que lo negativo reciba mayor procesamiento o tenga consecuencias más fuertes que lo positivo. La comparación depende del dominio, de cómo se equiparan los estímulos y del resultado medido.',
'Utilidad para el TFM. Proporciona la motivación psicológica general para plantear una hipótesis de asimetría. No ofrece un coeficiente trasladable a bolsa ni determina cuánto debe durar la asociación. No debe confundirse sesgo de negatividad con aversión a las pérdidas: son conceptos relacionados, pero distintos. Un resultado bursátil asimétrico sería compatible con esta literatura, aunque no probaría que los inversores experimentaron una emoción concreta.'),
('Soroka y colaboradores 2019', 'Evidencia internacional del sesgo de negatividad en las reacciones a las noticias',
'Soroka, S., Fournier, P., y Nir, L. (2019). Cross-national evidence of a negativity bias in psychophysiological reactions to news. PNAS, 116(38), 18888–18892.',
'https://doi.org/10.1073/pnas.1908369116',
'Texto local: artículo publicado de cinco páginas.',
'Pregunta y método. Examina respuestas psicofisiológicas a vídeos de noticias reales con más de mil participantes en 17 países y seis continentes. Evalúa la respuesta a noticias de distinto tono, ampliando la evidencia más allá de muestras angloamericanas pequeñas.',
'Hallazgo principal. En promedio aparece mayor reactividad ante contenido negativo, pero existe una variación individual considerable. La tendencia media no describe por igual a todas las personas ni implica una preferencia universal por las noticias negativas.',
'Utilidad para el TFM. Es el puente más directo entre el marco psicológico y el consumo de noticias. Permite motivar una posible respuesta asimétrica sin afirmar que sea universal. Sin embargo, mide respuestas fisiológicas a vídeos, no decisiones de inversión, titulares ni rendimientos durante veinte sesiones. El TFM no observa esas respuestas individuales y, por tanto, no puede presentar sus precios como una reproducción de este experimento.'),
('Loughran y McDonald 2011', 'Cuándo un pasivo no es algo negativo y cómo analizar el lenguaje financiero',
'Loughran, T., y McDonald, B. (2011). When Is a Liability Not a Liability? Textual Analysis, Dictionaries, and 10-Ks. The Journal of Finance, 66(1), 35–65.',
'https://doi.org/10.1111/j.1540-6261.2010.01625.x',
'Texto local: copia del artículo publicado.',
'Pregunta y método. Comprueba si un diccionario general clasifica adecuadamente el lenguaje de informes financieros 10-K. Analiza una amplia muestra de documentos de 1994–2008 y desarrolla listas adaptadas al contexto financiero.',
'Hallazgo principal. Casi tres cuartas partes de los términos que el diccionario de Harvard identifica como negativos en esos documentos no suelen expresar negatividad en finanzas. El significado depende del dominio: términos contables habituales pueden producir falsos negativos.',
'Utilidad para el TFM. Fundamenta elegir un diccionario financiero como referencia interpretable. No garantiza que funcione igual en titulares breves, que usemos la misma versión o que resuelva negaciones y referencias a varias empresas. La validación manual sigue siendo necesaria. Una puntuación léxica mide lenguaje según unas reglas; no mide directamente expectativas, emociones ni probabilidades de caída.'),
('Araci 2019', 'FinBERT y el análisis del sentimiento financiero con modelos preentrenados',
'Araci, D. (2019). FinBERT: Financial Sentiment Analysis with Pre-trained Language Models. arXiv:1908.10063.',
'https://arxiv.org/abs/1908.10063',
'Texto local: preprint, versión v1 de agosto de 2019. Contrastado con la ficha de ProsusAI/finbert.',
'Pregunta y método. Adapta BERT al lenguaje financiero y evalúa la clasificación del sentimiento en Financial PhraseBank y FiQA. Estudia el aprovechamiento del preentrenamiento y el ajuste con cantidades limitadas de ejemplos etiquetados.',
'Hallazgo principal. El trabajo informa mejoras respecto a los métodos de comparación de su momento en las métricas y conjuntos evaluados. Apoya el uso de representaciones contextuales para interpretar expresiones que un simple recuento puede perder.',
'Utilidad para el TFM. Sustenta la segunda herramienta de medición, ProsusAI FinBERT. Sus resultados de clasificación no demuestran capacidad para predecir cotizaciones. Hay diferentes modelos llamados FinBERT: hay que identificar exactamente el checkpoint utilizado. Las salidas positiva, negativa y neutra son probabilidades de clase textual, no de subida o bajada bursátil. La superioridad en nuestros titulares debe comprobarse con etiquetas humanas sin consultar precios posteriores.'),
('Loughran y McDonald 2020', 'Análisis textual en finanzas',
'Loughran, T., y McDonald, B. (2020). Textual Analysis in Finance. Annual Review of Financial Economics, 12, 357–375.',
'https://doi.org/10.1146/annurev-financial-012820-032249',
'Acceso: resumen editorial y metadatos. Texto íntegro no consultado; síntesis limitada a lo verificable.',
'Pregunta y enfoque. Revisa el desarrollo del análisis textual financiero, con atención a la construcción y uso de léxicos y a aplicaciones en redes sociales, sesgo político y detección de fraude. También discute qué capturan las medidas habituales de legibilidad.',
'Aportación principal. La revisión plantea que conviene interrogar la validez de los indicadores: una medida fácil de calcular no representa automáticamente el concepto que pretende medir. Propone prestar atención a la complejidad en lugar de identificar sin más legibilidad con dificultad.',
'Utilidad para el TFM. Sirve para situar diccionarios y modelos dentro de una literatura metodológica más amplia. Refuerza la necesidad de justificar qué significa nuestro sentimiento textual. No aporta, en el material consultado, una prueba directa de la asimetría a veinte sesiones. Esta ficha no debe utilizarse para atribuir al texto completo resultados o recomendaciones específicas que no se han podido comprobar.'),
('Dong y colaboradores 2024', 'FNSPID y la integración de noticias financieras y precios en series temporales',
'Dong, Z., Fan, X., y Peng, Z. (2024). FNSPID: A Comprehensive Financial News Dataset in Time Series. arXiv:2402.06698.',
'https://arxiv.org/abs/2402.06698',
'Acceso: resumen original y metadatos de arXiv. No se ha auditado el dataset para este informe.',
'Pregunta y enfoque. Presenta un conjunto de datos que combina noticias financieras y precios históricos para facilitar investigación predictiva con información numérica y textual. Los autores describen aproximadamente 15,7 millones de noticias y 29,7 millones de registros de precios entre 1999 y 2023.',
'Hallazgo comunicado. Los autores indican que el tamaño y la calidad de datos favorecen el desempeño en sus experimentos, y que incorporar sentimiento mejora modestamente un modelo basado en transformers. Son resultados del artículo, no comprobaciones realizadas en nuestro proyecto.',
'Utilidad para el TFM. Es la referencia de procedencia de la fuente inicial prevista. La escala declarada no garantiza cobertura suficiente para nuestras empresas, fechas o campos. Deben comprobarse duplicados, timestamps, asignación a empresa, precios y derechos de uso. La descripción de 4775 compañías vinculadas al S&P 500 requiere aclarar el universo histórico real; no debe interpretarse como 4775 integrantes simultáneos del índice.'),
('Engelberg y Parsons 2011', 'El impacto causal de los medios en los mercados financieros',
'Engelberg, J. E., y Parsons, C. A. (2011). The Causal Impact of Media in Financial Markets. The Journal of Finance, 66(1), 67–97.',
'https://doi.org/10.1111/j.1540-6261.2010.01626.x',
'Acceso: resumen de los autores en SSRN y referencia editorial. Texto completo no consultado.',
'Pregunta y enfoque. Intenta separar la difusión periodística del acontecimiento económico subyacente. Relaciona la cobertura local de anuncios empresariales con la negociación de inversores locales y examina interrupciones de la transmisión informativa asociadas a fenómenos meteorológicos extremos.',
'Hallazgo comunicado. La relación entre cobertura y negociación depende del momento concreto de publicación y desaparece cuando se interrumpe la transmisión. Este diseño proporciona evidencia sobre el papel de la difusión de información más allá de observar simplemente noticias y actividad bursátil.',
'Utilidad para el TFM. Muestra por qué una afirmación causal necesita una estrategia de identificación. Nuestro panel observacional de tono y rendimientos no reproduce ese diseño y debe hablar de asociación y predicción. Además, negociar más no equivale a que el precio baje más. La ficha se limita a los argumentos verificables en el resumen de los autores.'),
('Aksoy Yurdagul y colaboradores 2026', 'La persistencia del sentimiento de las noticias y la predicción de rendimientos',
'Aksoy-Yurdagul, D., Buchner, A., y Zareei, A. (2026). The persistence of news sentiment: Implications for return predictability. Economics Letters, 260, 112803.',
'https://doi.org/10.1016/j.econlet.2025.112803',
'Acceso: resumen editorial indexado. Texto completo bloqueado. Año del volumen: 2026; el DOI contiene 2025.',
'Pregunta y enfoque. Introduce el momentum del sentimiento, entendido como su persistencia acumulada, y analiza su relación con rendimientos. El resumen describe datos empresariales de RavenPack para acciones estadounidenses durante 2000–2023.',
'Hallazgo comunicado. Informa un patrón no lineal: la persistencia a corto plazo se relaciona con continuación de rendimientos, mientras que la persistencia prolongada anticipa reversión. La interpretación de corrección de precios pertenece a los autores y no equivale a observar directamente un sesgo psicológico.',
'Utilidad para el TFM. Actualiza el debate sobre duración y reversión. Refuerza la distinción entre una noticia aislada y una secuencia persistente de noticias. No obliga a incorporar una nueva variable o ampliar horizontes: el alcance permanece en 1 y 20 sesiones. Sin texto completo no se verifican construcción de señales, controles, magnitudes ni robustez; se considera una referencia reciente de seguimiento.'),
('Rocha 2026', 'Sentimiento estable y dinámica persistente de las noticias económicas estadounidenses',
'Rocha, L. E. C. (2026). Stable sentiment and persistent dynamics in US economic news over 45 years. PNAS Nexus, 5(10), pgag318.',
'https://doi.org/10.1093/pnasnexus/pgag318',
'Acceso: texto de acceso abierto en PMC. Consultados resumen, introducción y descripción del índice y del método.',
'Pregunta y método. Analiza un índice diario de sentimiento de noticias económicas de 24 periódicos estadounidenses entre 1980 y 2025. Estudia memoria temporal y duración de estados de tono positivo y negativo mediante análisis de fluctuaciones y otras estadísticas temporales.',
'Hallazgo principal. El balance medio del tono cambia poco, pero aumenta su persistencia: los episodios se prolongan y hay menos reversiones. Las ráfagas negativas tienden a durar más que las positivas. El resultado se refiere al comportamiento del índice textual.',
'Utilidad para el TFM. Es una actualización especialmente pertinente para la idea de duración, aunque no estudia nuestra respuesta bursátil. La persistencia del mensaje y la persistencia del rendimiento son objetos distintos. Advierte también que el tono de los medios no observa directamente la emoción colectiva. Los cambios históricos de persistencia no prueban que las plataformas o los algoritmos los causaran.'),
]

d=Document(); s=d.sections[0]
s.page_width=Cm(21); s.page_height=Cm(29.7)
s.top_margin=s.bottom_margin=Cm(1.8); s.left_margin=s.right_margin=Cm(2)
for n in ['Normal','Title','Subtitle','Heading 1','Heading 2']:
 d.styles[n].font.name='Calibri'; d.styles[n].font.color.rgb=RGBColor(0,0,0)
normal=d.styles['Normal']; normal.font.size=Pt(11)
normal.paragraph_format.line_spacing=1.08; normal.paragraph_format.space_after=Pt(6)
d.styles['Title'].font.size=Pt(25); d.styles['Subtitle'].font.size=Pt(12)
d.styles['Heading 1'].font.size=Pt(15); d.styles['Heading 2'].font.size=Pt(12)
for n in ['Heading 1','Heading 2']:
 d.styles[n].paragraph_format.space_before=Pt(10); d.styles[n].paragraph_format.space_after=Pt(5)
for style in d.styles:
 for border in list(style.element.iter(qn('w:pBdr'))): border.getparent().remove(border)
header=s.header.paragraphs[0]; header.text='TFM   ·   Noticias negativas y rendimientos bursátiles'
header.style='Caption'
footer=s.footer.paragraphs[0]; footer.alignment=2
footer.add_run('Revisión de literatura   ·   ')
field=OxmlElement('w:fldSimple'); field.set(qn('w:instr'),'PAGE'); footer._p.append(field)
def p(t): return d.add_paragraph(t)
def h(t): return d.add_heading(t,1)
def link(url,label='Referencia y acceso'):
 pa=d.add_paragraph(); hyp=OxmlElement('w:hyperlink')
 hyp.set(qn('r:id'),pa.part.relate_to(url,'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True))
 r=OxmlElement('w:r'); prop=OxmlElement('w:rPr'); color=OxmlElement('w:color'); color.set(qn('w:val'),'235789'); prop.append(color); r.append(prop)
 t=OxmlElement('w:t'); t.text=label+'  '+url; r.append(t); hyp.append(r); pa._p.append(hyp)
 for run in pa.runs: run.font.size=Pt(9)

d.add_paragraph('Noticias negativas y rendimientos bursátiles','Title')
d.add_paragraph('Quince lecturas clave resumidas en español para el TFM','Subtitle')
p('Fecha de consulta   10 de noviembre de 2026')
h('Qué aporta esta selección')
p('La literatura permite plantear que las noticias negativas y positivas se relacionen de forma distinta con los precios y que esa diferencia cambie con el tiempo. No establece una regla universal según la cual lo negativo siempre produzca una caída mayor o más duradera. Hay evidencia de continuación, de reversión y de dependencia del contexto.')
p('La pregunta del TFM es si las noticias negativas presentan una asociación más intensa y duradera que las positivas a 1 y 20 sesiones bursátiles. Se mantiene el diseño vigente: titulares en inglés, diccionario financiero y ProsusAI FinBERT, análisis observacional y predicción secundaria. Esta revisión no incorpora nuevos métodos ni resultados empíricos al proyecto.')
h('Cómo se han elegido los artículos')
p('Selección narrativa dirigida por relevancia para la pregunta, función fundacional, utilidad para medir sentimiento y actualidad. Se ha contrastado la biblioteca local con búsquedas por título y por noticias, asimetría, persistencia y rendimientos en fuentes editoriales, repositorios académicos, arXiv y páginas de autores. No es una revisión sistemática ni una clasificación bibliométrica por citas.')
p('Se incluyen diez trabajos con PDF local, tres referencias consultadas mediante resumen original o editorial y dos incorporaciones recientes de 2026, una de ellas con texto abierto. En cada ficha se declara el acceso efectivo y la versión. Los hallazgos se sintetizan sin atribuir una lectura integral cuando solo se ha consultado el resumen.')
h('Traducción y uso')
p('Los títulos se ofrecen traducidos de forma orientativa y el contenido se explica con resúmenes originales en español. No son traducciones íntegras ni traducciones literales de los resúmenes de los autores. Las referencias conservan el título original para localizar y citar las fuentes. Se diferencia el resultado publicado de su posible utilidad para nuestro TFM.')
p('Lectura prioritaria: Heston y Sinha; Tetlock 2007 y 2008; Soroka y colaboradores; Loughran y McDonald 2011; Araci. Las restantes lecturas amplían los límites, la procedencia de datos y el estado reciente del debate.')

for i,a in enumerate(papers):
 if i%2==0: d.add_page_break()
 who,title,cite,url,access,*body=a
 h(f'{i+1:02d}   {who}')
 d.add_paragraph(title,'Heading 2')
 pp=p(cite); pp.paragraph_format.space_after=Pt(3)
 for r in pp.runs: r.italic=True; r.font.size=Pt(9)
 pp=p(access)
 for r in pp.runs: r.font.size=Pt(9); r.font.color.rgb=RGBColor.from_string('555555')
 for txt in body:
  pa=d.add_paragraph(); lead,rest=txt.split('. ',1); pa.add_run(lead+'. ').bold=True; pa.add_run(rest)
 link(url)

d.add_page_break(); h('Qué sabemos y qué queda por comprobar')
p('1. La hipótesis tiene antecedentes, pero sigue abierta. Heston y Sinha es la referencia más cercana a una incorporación más lenta de noticias negativas. Tetlock 2007 y el trabajo reciente sobre persistencia muestran que también puede haber reversión. El TFM debe contrastar la asimetría, no darla por cierta desde la introducción.')
p('2. El fundamento psicológico y la evidencia bursátil cumplen funciones distintas. Baumeister y Soroka motivan el posible mayor peso de lo negativo. Los estudios de precios no observan por sí mismos atención, miedo o aversión a las pérdidas. Una diferencia entre rendimientos admite explicaciones económicas y psicológicas alternativas.')
p('3. Hay tres duraciones distintas. Puede persistir el tono de una secuencia de noticias, mantenerse una diferencia de precio ya formada o seguir acumulándose una asociación con rendimientos posteriores. Rocha estudia principalmente la primera. Nuestro análisis necesita distinguir las otras dos mediante el tramo entre cierres 1 y 20, además de los acumulados.')
p('4. Medir mejor el tono no equivale a predecir mejor el precio. Loughran y McDonald justifica adaptar el léxico al dominio y Araci justifica probar un modelo contextual. La elección principal debe basarse en validación lingüística independiente. La aportación predictiva se evaluará después frente a una referencia sin texto.')
p('5. El contexto y la novedad importan. García muestra dependencia del ciclo económico; Tetlock 2011 advierte sobre noticias antiguas. Las nuevas noticias dentro de veinte sesiones y la repetición pueden contribuir a la asociación observada. Los controles reducen ambigüedad, pero no convierten un diseño observacional en causal.')
h('Cómo utilizar las referencias en la memoria')
for t in [
'Marco psicológico: Baumeister 2001 y Soroka 2019. Usarlos para motivar la hipótesis, sin extrapolar tamaños ni plazos a la bolsa.',
'Antecedentes financieros: Heston y Sinha 2017, Tetlock 2007 y 2008, García 2013 y Bask 2024. Contrastar continuación, reversión, fundamentos y variación entre muestras.',
'Medición y datos: Loughran y McDonald 2011 y 2020, Araci 2019 y Dong y colaboradores 2024. Justificar instrumentos y procedencia, sin suponer validez automática.',
'Discusión y límites: Tetlock 2011, Engelberg y Parsons 2011 y las dos referencias de 2026. Distinguir redundancia, difusión causal, persistencia textual y respuesta bursátil.'
]: p(t)
h('Comprobaciones de lectura pendientes')
p('Antes de cerrar la bibliografía académica, cotejar las versiones finales de los manuscritos locales de Heston y Sinha, Tetlock 2008 y 2011, y García. Obtener el texto completo de Loughran y McDonald 2020, Engelberg y Parsons 2011 y Aksoy-Yurdagul y colaboradores 2026 antes de citar detalles no presentes en sus resúmenes. La autoría e interpretación final corresponden al estudiante o grupo.')
p('Accesos complementarios: los diez PDF previos se encuentran en la carpeta Bibliografia del proyecto. El texto abierto de Rocha se consultó en PMC; la ficha del modelo ProsusAI sirvió para comprobar qué FinBERT corresponde al método previsto.')
link('https://pmc.ncbi.nlm.nih.gov/articles/PMC13644823/','Texto abierto de Rocha')
link('https://huggingface.co/ProsusAI/finbert','Modelo ProsusAI FinBERT')
link('https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1462416','Resumen de Engelberg y Parsons')

out=Path('output/documentos/Revision_articulos_noticias_negativas_y_bolsa_ES.docx')
d.core_properties.title='Noticias negativas y rendimientos bursátiles'
d.core_properties.subject='Revisión de quince lecturas clave resumidas en español'
d.core_properties.author=''
d.save(out)
print(out.resolve())
print('Fichas:',len(papers))
