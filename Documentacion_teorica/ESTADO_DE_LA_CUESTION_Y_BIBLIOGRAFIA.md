# Estado de la cuestión y bibliografía ampliada

Documento de trabajo académico, no software ni dato empírico. Elaborado el 29 de noviembre de 2026 mediante búsqueda web de fuentes primarias (editoriales, registros DOI, arXiv, SSRN y repositorios institucionales). Complementa —y no sustituye— `DOCUMENTO_MAESTRO.md` y la carpeta `Bibliografia/`.

**Niveles de evidencia utilizados en este documento:**

- **A** — Metadatos y resumen verificados en la página de la fuente primaria o del registro DOI; se ha consultado además texto completo accesible en el repositorio.
- **B** — Metadatos y resumen verificados en la fuente primaria; el texto completo íntegro queda pendiente de lectura.
- **C** — Referencia incorporada desde el catálogo previo (`Bibliografia/Heston_Sinha_Related_Research_Data.md`); sin comprobación individual en esta intervención.

La búsqueda se realizó el 29 de noviembre de 2026; en esa misma fecha se descargaron doce PDF de las referencias localizables (ver sección 6). **No se ha realizado una lectura académica completa** de los artículos citados. Las afirmaciones siguientes reproducen lo que declaran los resúmenes y páginas consultados y deben cotejarse con el texto completo antes de usarse en la memoria.

---

## 1. Preguntas de investigación

Esta investigación se organiza alrededor de cuatro preguntas, derivadas del alcance vigente del maestro (secciones 1–9):

- **P1.** ¿Qué evidencia empírica existe sobre la distinta magnitud de la respuesta de los rendimientos a noticias positivas y negativas, y a qué horizontes?
- **P2.** ¿Cómo se mide el sentimiento en textos financieros y qué limitaciones tienen los diccionarios frente a modelos transformer/LLM?
- **P3.** ¿Qué prácticas de inferencia son canónicas para paneles de rendimientos con ventanas solapadas, dependencia entre empresas y pruebas múltiples?
- **P4.** ¿Qué literatura reciente (2023–2026) conecta modelos de lenguaje con predecibilidad de rendimientos y qué precauciones metodológicas impone?

La decisión que depende de esta investigación es la fundamentación teórica y metodológica de la memoria, no la de cambiar reglas ya preespecificadas tras observar resultados.

---

## 2. Método de búsqueda

Se realizaron búsquedas por tema con términos en inglés y español, priorizando páginas de editorial, registros Crossref/DOI, arXiv y repositorios universitarios. Se consultaron, entre otros: el `Financial Analysts Journal` (Heston y Sinha), `Journal of Financial Economics` (Sias y colaboradores; Lopez-Lira y Tang), `PNAS` (Soroka y colaboradores), `Econometrica` (Newey y West; White; Romano y Wolf), `Journal of Business & Economic Statistics` (Hansen), `Review of Economics and Statistics` (Driscoll y Kraay), `Stata Journal` (Hoechle), `Journal of the Royal Statistical Society B` (Benjamini y Hochberg), ACL Anthology (Kirtac y Germano) y arXiv/SSRN para trabajos recientes.

Se conservó el catálogo previo de 31 enlaces de *Related Research Data* de Heston y Sinha, que seguía sin comprobación individual salvo cinco copias locales.

---

## 3. Hallazgos por eje

### 3.1 Sesgo de negatividad: de la psicología a las creencias de mercado

La hipótesis de partida del trabajo (maestro, sección 3) se apoya en una cadena de evidencia con tres eslabones distinguibles:

1. **Negatividad como fenómeno psicológico general.** Baumeister y colaboradores (2001) revisan evidencia de que los eventos negativos tienen mayor poder que los positivos sobre atención, aprendizaje y decisiones [A/B]. Soroka, Fournier y Nir (2019) extienden esa conclusión a un experimento en 17 países y seis continentes con respuestas psicofisiológicas a noticias reales; encuentran una negatividad media robusta pero con **variación individual considerable** [A]. Esta variación es importante: el trabajo no mide mecanismos individuales y no debe presentar la asimetría agregada como prueba de un mecanismo psicológico.

2. **Creencias de los inversores.** Sias, Starks y Turtle (2023, *JFE*) muestran, usando creencias previas a la pandemia y percepción de mortalidad por gripe porcina, que el sesgo de negatividad explica creencias bajistas heterogéneas sobre distribuciones de rendimientos y la menor participación bursátil [A/B]. Es el eslabón más cercano al mercado, pero sigue siendo sobre **creencias**, no sobre precios.

3. **Texto y precios.** Tetlock (2007) encuentra que el pesimismo mediático predice presión bajista seguida de reversión, y volumen atípico [B; copia local]. Garcia (2013) documenta que la predictibilidad del sentimiento se concentra en recesiones [B; copia local]. Tetlock, Saar-Tsechansky y Macskassy (2008) encuentran que la fracción de palabras negativas anticipa resultados contables y que los precios subreaccionan brevemente [B; copia local].

**Implicación para H1/H2:** la literatura apoya la plausibilidad de una asimetría, pero **no fija su signo ni su duración**. Por tanto, las hipótesis del maestro deben seguir formulándose como comparación de magnitudes y contrastes de suma, no como confirmación de un mecanismo.

### 3.2 Asimetría, horizonte y duración de la reacción

El hallazgo más relevante para el diseño del trabajo es que la dirección de la asimetría depende del horizonte y de la agregación de noticias:

- **Heston y Sinha (2017, *Financial Analysts Journal*)**, con más de 900.000 noticias y una red neuronal propietaria de Thomson Reuters, encuentran que las noticias diarias predicen rendimientos solo 1–2 días, mientras que las noticias agregadas semanalmente predicen hasta un trimestre. Además: **las noticias positivas se incorporan rápido y las negativas muestran una reacción muy retardada**, buena parte de ella alrededor del siguiente anuncio de resultados [A/B; hay copia de la versión de trabajo 2016 en `Bibliografia/`].
- **Lopez-Lira y Tang (2023, arXiv; publicado en *JFE* 2026)** encuentran que GPT-4 captura la reacción inicial (no negociable) con aciertos elevados y predice el derivado posterior, **especialmente en acciones pequeñas y noticias negativas**; interpretan el patrón como subreacción y límites al arbitraje [A/B].
- **Gambarelli y Muzzioli (2025)**, con el índice Bloomberg de sentimiento en Europa, informan de que los inversores reaccionan **más rápido y con más fuerza a las noticias negativas** [B].
- **Chen, Chen, Kumar y Zhang (2025/2026, SSRN)** estudian noticias conflictivas —titular y cuerpo con signos opuestos— y encuentran que los inversores reaccionan fuertemente a la información negativa aunque sea menos saliente [B; preprint, sin revisión por pares confirmada].
- **Bask, Forsberg y Östling (2024, *Quarterly Review of Economics and Finance*)**, ya incorporado en `LEEME.md`, relaciona sentimiento mediático y rentabilidad [B].

**Tensión documentada (brecha de investigación):** un conjunto de trabajos describe reacción negativa más rápida (sesgo de negatividad), mientras que Heston y Sinha y Lopez-Lira y Tang describen una incorporación **más lenta** de las malas noticias. No son necesariamente contradictorios: difieren en agregación temporal (diaria vs semanal), tipo de noticia, muestra, y en si se mide reacción inicial o derivado. Esta tensión es precisamente el tipo de resultado que el trabajo puede discutir sin presentarlo como causalidad: separar polaridades y comparar horizontes de 1 y 20 sesiones contribuye a matizarla [análisis propio, pendiente de contraste con el tutor].

### 3.3 Medición: diccionarios, FinBERT y modelos de lenguaje

- **Loughran y McDonald (2011, *Journal of Finance*)** demuestran que las listas de palabras de otras disciplinas clasifican mal términos comunes en textos financieros y proponen listas propias [B; copia local]. Es la justificación canónica del diccionario financiero usado como método en el trabajo.
- **Loughran y McDonald (2020, *Annual Review of Financial Economics*)** ofrecen una revisión del análisis textual en finanzas [B; referencia en `LEEME.md`, PDF pendiente por bloqueo HTTP 403].
- **Araci (2019, arXiv:1908.10063)** introduce FinBERT y reporta mejoras sobre métodos previos en tareas de sentimiento financiero [B; copia local].
- **Hu, Liang y Yang (2023, SSRN)** comparan GPT-3, FinBERT y diccionario en MD&A: GPT-3 supera al diccionario pero queda ligeramente por debajo de FinBERT, y el sentimiento de FinBERT tiene mayor poder explicativo sobre rendimientos futuros [B; preprint].
- **Kirtac y Germano (2024, ACL WASSA)** y el preprint **"Sentiment trading with large language models" (arXiv:2412.19245)** comparan OPT, BERT, FinBERT, LLaMA 3, RoBERTa y el diccionario de Loughran–McDonald sobre 965.375 artículos (2010–2023): los modelos superan al diccionario, con OPT por delante de BERT y FinBERT [A/B].

**Precaución crítica.** En Kirtac y Germano y en arXiv:2412.19245 las etiquetas de sentimiento se construyen con el **signo del rendimiento excedente agregado a tres días** ("un rendimiento agregado positivo implica etiqueta 1"). Eso es exactamente el uso de la cotización posterior para etiquetar el sentimiento que el maestro prohíbe (sección 7 y reglas de integridad). Sus cifras de exactitud y ratios de Sharpe **no pueden citarse como validación de la medición** del trabajo; solo como descripción de una línea de investigación con una limitación de diseño. La decisión del trabajo de fijar método principal y robustez antes de ver rendimientos y de reserved la anotación humana para errores y límites queda reforzada por esta revisión [análisis propio, no cambio de regla].
- **FNSPID (Zhang et al., 2024, arXiv:2402.06698 / KDD 2024)** describe 29,7 millones de precios y 15,7 millones de noticias de 4.775 empresas (1999–2023), con puntuaciones generadas por ChatGPT sobre resúmenes y una escala 1–5 [A]. Los propios autores señalan inestabilidad en las salidas del modelo y comunican que **excluyeron las puntuaciones de sentimiento del análisis final** por coste y fiabilidad; además, solo un 20 % de las fechas de precio tenían noticia alineada. Esto concuerda con la auditoría de cobertura y con la decisión del trabajo de no rellenar ausencias con cero (maestro, sección 6).

### 3.4 Inferencia con panel, ventanas solapadas y pruebas múltiples

Esta literatura respalda las decisiones técnicas ya registradas en el maestro (sección 15.26 y D10), sin introducir cambios:

- **Newey y West (1987, *Econometrica*)** proponen el estimador HAC definido positivo por construcción; resuelven el problema de varianzas negativas en muestras finitas que motivó los diagnósticos PSD del trabajo [A].
- **Driscoll y Kraay (1998, *Review of Economics and Statistics*)** extienden el enfoque HAC a paneles con dependencia transversal, heteroscedasticidad y autocorrelación; exigen dimensión temporal suficiente [A/B].
- **Hoechle (2007, *Stata Journal*)** evalúa por simulación las propiedades en muestras finitas de los errores Driscoll–Kraay y advierte del sesgo grave de ignorar la correlación transversal [A/B].
- **Bauer, Pavlov y Schotman (2005, LIFE Working Paper 008)** tratan explícitamente rendimientos acumulados solapados en panel de empresas: el número de rezagos HAC debe ser **al menos igual al horizonte de acumulación** y la inferencia se basa en la dimensión temporal [A]. Es el respaldo directo de la regla fijada (20 rezagos para los horizontes de 20 sesiones, 5 para `r_1`).
- **White (2000, *Econometrica*)** formaliza el *Reality Check* para data snooping; **Hansen (2005, *JBES*)** propone el test SPA, más potente; **Romano y Wolf (2005, *Econometrica*)** desarrollan corrección paso a paso que controla FWER respetando dependencia [A]. **Benjamini y Hochberg (1995, *JRSS B*)** introducen el control de la tasa de descubrimiento falsa [A]. **Clarke, Romano y Wolf (2020)** documentan la implementación de Romano–Wolf [B].
- **Anghel (2021, *Journal of Banking & Finance*)** cuantifica el sesgo de *data snooping*: reducir el universo de modelos evaluados incrementa los descubrimientos falsos entre 0,72 y 2,50 puntos porcentuales, y estima que una proporción elevada de resultados positivos sobre reglas de negociación puede ser falsa [B].

**Implicación:** la elección de un contraste principal, un número reducido de sensibilidades predefinidas, corrección de multiplicidad y diagnósticos PSD es coherente con esta literatura. Cualquier ampliación posterior del número de contrastes debería tratarse como nueva decisión preespecificada, no como excavación posterior de resultados.

---

## 4. Bibliografía verificada y candidata

Las referencias ya descargadas en `Bibliografia/` se conservan allí. La tabla siguiente recoge **referencias nuevas localizadas en esta investigación**; el estado "PDF pendiente" significa que solo se verificaron metadatos y resumen.

Estado de las copias locales a 29 de noviembre de 2026: **12 PDF descargados y verificados** (Lopez-Lira y Tang, Kirtac y Germano, *Sentiment trading with LLMs*, arXiv 2410.01987, Newey y West, Hoechle, Bauer y otros, Hansen, Benjamini y Hochberg, White, Romano y Wolf, FNSPID) y **7 referencias pendientes por HTTP 403** (ver sección 6). Los metadatos, tamaños y huellas están en `Bibliografia/manifest.json`.

| Referencia | Tipo | Identificador | Nivel | Uso sugerido en la memoria |
|---|---|---|---|---|
| Baumeister, R. F., Bratslavsky, E., Finkenauer, C. y Vohs, K. D. (2001). *Bad Is Stronger Than Good*. Review of General Psychology, 5(4), 323–370. | Artículo revisado | [doi:10.1037/1089-2680.5.4.323](https://doi.org/10.1037/1089-2680.5.4.323) | B | Marco psicológico (ya en maestro §13); copia local 05 |
| Soroka, S., Fournier, P. y Nir, L. (2019). *Cross-national evidence of a negativity bias in psychophysiological reactions to news*. PNAS, 116(38), 18888–18892. | Artículo revisado, acceso abierto | [doi:10.1073/pnas.1908369116](https://doi.org/10.1073/pnas.1908369116) | A | Marco psicológico con variación individual; copia local 04 |
| Sias, R., Starks, L. T. y Turtle, H. J. (2023). *The negativity bias and perceived return distributions: Evidence from a pandemic*. JFE, 147(3), 627–657. | Artículo revisado | [doi:10.1016/j.jfineco.2023.01.003](https://doi.org/10.1016/j.jfineco.2023.01.003) | A/B | Creencias de inversores; PDF pendiente |
| Heston, S. L. y Sinha, N. R. (2017). *News vs. Sentiment: Predicting Stock Returns from News Stories*. Financial Analysts Journal, 73(3), 67–83. | Artículo revisado | [doi:10.2469/faj.v73.n3.3](https://doi.org/10.2469/faj.v73.n3.3) | A/B | Asimetría por horizonte; copia local 01 (versión 2016) |
| Tetlock, P. C. (2007). *Giving Content to Investor Sentiment*. Journal of Finance, 62(3). | Artículo revisado | [doi:10.1111/j.1540-6261.2007.01232.x](https://doi.org/10.1111/j.1540-6261.2007.01232.x) | B | Copia local 02 |
| Tetlock, P. C., Saar-Tsechansky, M. y Macskassy, S. (2008). *More Than Words*. Journal of Finance, 63(3). | Artículo revisado | [doi:10.1111/j.1540-6261.2008.01362.x](https://doi.org/10.1111/j.1540-6261.2008.01362.x) | B | Copia local 03 |
| Garcia, D. (2013). *Sentiment during Recessions*. Journal of Finance, 68(3). | Artículo revisado | [doi:10.1111/jofi.12027](https://doi.org/10.1111/jofi.12027) | B | Copia local 06 |
| Loughran, T. y McDonald, B. (2011). *When Is a Liability Not a Liability?* Journal of Finance, 66(1). | Artículo revisado | [doi:10.1111/j.1540-6261.2010.01625.x](https://doi.org/10.1111/j.1540-6261.2010.01625.x) | B | Copia local 07 |
| Loughran, T. y McDonald, B. (2020). *Textual Analysis in Finance*. Annual Review of Financial Economics, 12, 357–375. | Revisión | [doi:10.1146/annurev-financial-012820-032249](https://doi.org/10.1146/annurev-financial-012820-032249) | B | Ya en `LEEME.md`; PDF bloqueado |
| Araci, D. (2019). *FinBERT: Financial Sentiment Analysis with Pre-trained Language Models*. | Preprint | [arXiv:1908.10063](https://arxiv.org/abs/1908.10063) | B | Copia local 08 |
| Bask, M., Forsberg, L. y Östling, A. (2024). *Media sentiment and stock returns*. Quarterly Review of Economics and Finance. | Artículo revisado | [doi:10.1016/j.qref.2024.02.008](https://doi.org/10.1016/j.qref.2024.02.008) | B | Ya en `LEEME.md`; copia local 10 |
| Lopez-Lira, A. y Tang, Y. (2026). *Can ChatGPT forecast stock price movements?* Journal of Financial Economics, 184, 104335. | Artículo revisado | [doi:10.1016/j.jfineco.2026.104335](https://doi.org/10.1016/j.jfineco.2026.104335); [arXiv:2304.07619](https://arxiv.org/abs/2304.07619) | A/B | Derivado posterior, noticias negativas; PDF pendiente |
| Hu, N., Liang, P. y Yang, X. (2023). *Whetting All Your Appetites... GPT, FinBERT y diccionarios*. | Preprint SSRN | [doi:10.2139/ssrn.4426455](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4426455) | B | Comparación de métodos; PDF pendiente |
| Kirtac, K. y Germano, G. (2024). *Enhanced Financial Sentiment Analysis and Trading Strategy Development Using LLMs*. WASSA 2024, 1–10. | Actas de taller | [ACL Anthology 2024.wassa-1.1](https://aclanthology.org/2024.wassa-1.1/) | A | Comparación de modelos, con la salvedad del etiquetado por retorno futuro |
| *Sentiment trading with large language models* (2024). Finance Research Letters. | Artículo | [arXiv:2412.19245](https://arxiv.org/abs/2412.19245) | A/B | Misma salvedad metodológica |
| *Financial Sentiment Analysis on News and Reports Using LLMs and FinBERT* (2024). | Preprint | [arXiv:2410.01987](https://arxiv.org/abs/2410.01987) | B | GPT-4o few-shot frente a FinBERT; PDF pendiente |
| Zhang, Z. et al. (2024). *FNSPID: A Comprehensive Financial News Dataset in Time Series*. KDD 2024. | Artículo + dataset | [doi:10.1145/3637528.3671629](https://doi.org/10.1145/3637528.3671629); [arXiv:2402.06698](https://arxiv.org/abs/2402.06698) | A | Fuente de datos y límites de cobertura/sentimiento |
| Chen, L., Chen, Y., Kumar, A. y Zhang, C. (2025/2026). *Conflicting News, Negativity Bias, and Short-Term Return Predictability*. | Preprint SSRN | [ssrn 5425854](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5425854) | B | Noticias conflictivas; PDF pendiente |
| Gambarelli, L. y Muzzioli, S. (2025). *News sentiment indicators and the cross-section of stock returns*. | Preprint institucional | [PDF Universidad de Módena](https://iris.unimore.it/retrieve/handle/11380/1386248/918698/2025.%20Gambarelli%20and%20Muzzioli%20News%20sentiment%20indicators.pdf) | B | Asimetría en Europa; PDF pendiente de lectura |
| Newey, W. K. y West, K. D. (1987). *A Simple, Positive Semi-Definite, HAC Covariance Matrix*. Econometrica, 55(3), 703–708. | Artículo | [doi:10.2307/1913610](https://doi.org/10.2307/1913610) | A | Justificación de PSD y HAC |
| Driscoll, J. C. y Kraay, A. C. (1998). *Consistent Covariance Matrix Estimation with Spatially Dependent Panel Data*. REStat, 80(4), 549–560. | Artículo | [doi:10.1162/003465398557825](https://doi.org/10.1162/003465398557825) | A/B | Base del estimador D10 |
| Hoechle, D. (2007). *Robust standard errors for panel regressions with cross-sectional dependence*. Stata Journal, 7(3), 281–312. | Artículo | [PDF Stata Journal](https://www.stata-journal.com/abstracts/st0128.pdf) | A | Propiedades en muestras finitas |
| Bauer, R. M. M. J., Pavlov, B. B. y Schotman, P. C. (2005). *Firm characteristics, industry and time effects...*. LIFE WP 008. | Working paper | [PDF Maastricht](https://cris.maastrichtuniversity.nl/ws/portalfiles/portal/1036218/guid-5172091a-8f0d-469b-b2b4-665fa6c1da98-ASSET1.0.pdf) | A | Rezagos HAC ≥ horizonte; ventanas solapadas |
| White, H. (2000). *A Reality Check for Data Snooping*. Econometrica, 68(5), 1097–1126. | Artículo | [doi:10.1111/1468-0262.00152](https://doi.org/10.1111/1468-0262.00152) | A | Pruebas múltiples y data snooping |
| Hansen, P. R. (2005). *A Test for Superior Predictive Ability*. JBES, 23(4), 365–380. | Artículo | [doi:10.1198/073500105000000063](https://doi.org/10.1198/073500105000000063) | A | Alternativa más potente al Reality Check |
| Romano, J. P. y Wolf, M. (2005). *Stepwise Multiple Testing as Formalized Data Snooping*. Econometrica, 73(4). | Artículo | [doi:10.1111/j.1468-0262.2005.00615.x](https://doi.org/10.1111/j.1468-0262.2005.00615.x) | A | Control FWER con dependencia |
| Benjamini, Y. y Hochberg, Y. (1995). *Controlling the False Discovery Rate*. JRSS B, 57(1), 289–300. | Artículo | [doi:10.1111/j.2517-6161.1995.tb02031.x](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x) | A | Alternativa FDR a Bonferroni |
| Clarke, D., Romano, J. P. y Wolf, M. (2020). *The Romano–Wolf multiple-hypothesis correction in Stata*. | Artículo | [doi:10.1177/1536867X20976314](https://journals.sagepub.com/doi/10.1177/1536867X20976314) | B | Implementación |
| Anghel, D. G. (2021). *Data Snooping Bias in Tests of the Relative Performance of Multiple Forecasting Models*. JBF, 126, 106113. | Artículo | [doi:10.1016/j.jbankfin.2021.106113](https://doi.org/10.1016/j.jbankfin.2021.106113) | A/B | Coste de reducir el universo de modelos |
| *The asymmetric effect of media sentiment on aggregate market and firm-level activity* (2026). | Artículo | [doi:10.1080/23322039.2026.2725312](https://www.tandfonline.com/doi/full/10.1080/23322039.2026.2725312) | B | Evidencia en mercado emergente; PDF pendiente |

---

## 5. Implicaciones para el trabajo (propuestas, no decisiones nuevas)

1. **Marco teórico:** conviene presentar tres niveles separados —psicología de la negatividad, creencias de los inversores y reacción de precios— y declarar explícitamente que el trabajo solo observa el tercero. Soroka y Sias aportan los dos primeros; Tetlock, Garcia y Heston y Sinha, el tercero.
2. **Discusión de H2:** la tensión entre reacción negativa rápida y retardada debe discutirse como dependiente de agregación temporal, tipo de noticia y muestra. El diseño de 1 y 20 sesiones del trabajo puede contribuir a esa discusión, sin presentar associations como causalidad.
3. **Justificación de métodos:** Loughran y McDonald (2011) y Araci (2019) respaldan los dos sistemas fijados. La literatura con LLM no justifica sustituirlos: las decisiones ya están preespecificadas y varios estudios recientes usan etiquetas con rendimientos futuros, inadmisibles aquí.
4. **Inferencia:** Newey–West, Driscoll–Kraay, Hoechle y Bauer respaldan los rezagos y los diagnósticos ya implementados. White, Hansen, Romano–Wolf y Benjamini–Hochberg ofrecen alternativas de multiplicidad que deben citarse como tales, no aplicarse retroactivamente.
5. **Datos:** FNSPID documenta cobertura incompleta de noticias y dificultad de puntuación automática, coherente con la política de no rellenar ausencias y con la auditoría de cobertura.

---

## 6. Brechas y pendientes

- **Descargas completadas (12):** los archivos `12_`, `13_`, `14_`, `15_`, `18_`, `19_`, `20_`, `21_`, `22_`, `23_`, `25_` y `27_` están en `Bibliografia/`, con firma PDF, tamaño, SHA256, número de páginas y lectura de la primera página registrados en `manifest.json`. El caso de Hoechle se corrigió: la primera URL solo devolvía el resumen (1 página) y se sustituyó por el artículo completo de 33 páginas.
- **Pendientes por HTTP 403 (7):** Sias y otros (2023), Chen y otros (SSRN 5425854), Gambarelli y Muzzioli (2025), Driscoll y Kraay (1998), *The asymmetric effect of media sentiment* (2026), Clarke y otros (2020) y Anghel (2021). Loughran y McDonald (2020) ya constaba como pendiente por bloqueo del editor. Requieren acceso institucional o descarga manual. Se han registrado como `pendiente_descarga` en el manifiesto.
- **Lectura académica:** la descarga no equivale a lectura. Solo se ha verificado la integridad y la primera página de los doce PDF; el texto completo de todos ellos sigue pendiente de revisión, en particular para citas directas.
- Los preprints (SSRN, arXiv) no deben equivalerse a literatura revisada por pares en la memoria.
- La aparente contradicción sobre el signo y la duración de la asimetría requiere lectura completa y contraste con el tutor antes de redactar conclusiones.
- El catálogo de 31 enlaces de Heston y Sinha sigue sin comprobación individual; no debe presentarse como bibliografía leída.

---

## 7. Fuentes consultadas en esta intervención

- Páginas de editorial y registro DOI: Wiley (*Econometrica*, *JRSS B*), Taylor & Francis (*Financial Analysts Journal*, *JBES*), Elsevier (*JFE*, *JBF*, *QREF*), PNAS/PubMed, JSTOR, NBER, ACL Anthology.
- Repositorios y preprint: arXiv (2402.06698, 2304.07619, 2412.19245, 2410.01987, 1908.10063), SSRN (4426455, 5425854), repositorios institucionales de Maastricht, Uppsala, Módena y Arizona.
- Documentación local: `DOCUMENTO_MAESTRO.md` (secciones 1–9 y 13), `Documentacion_teorica/Bibliografia/LEEME.md`, `manifest.json` y `Heston_Sinha_Related_Research_Data.md`.

Este documento es una ayuda de investigación, no una declaración de lectura académica completa ni una sustitución del criterio del estudiante o del tutor.
