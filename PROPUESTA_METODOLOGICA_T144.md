# Propuesta metodológica y de adquisición · T144

**Estado vigente desde el 22 de noviembre de 2026.** El usuario aprobó esta propuesta y el piloto gratuito en T154. El maestro 15.26.23 recoge la decisión y los resultados del piloto. El resto conserva el texto de la propuesta inicial.

19 de noviembre de 2026. **Pendiente de aprobación del usuario.** Este documento responde a la petición de preparar una propuesta; no registra sus opciones como decisiones aceptadas ni autoriza compras. El maestro sigue siendo la fuente principal. Las configuraciones de ejemplo mantienen `confirmed: false`.

## Qué se propone estudiar

Una asociación retrospectiva entre sentimiento de titulares financieros y rendimientos posteriores. FinBERT será el método principal, elegido antes de observar resultados; Loughran–McDonald será una comprobación de robustez con su escala propia. No se interpretarán asociaciones como causalidad ni el ejercicio Ridge como una estrategia históricamente ejecutable: las versiones actuales de ambos recursos pueden contener información lingüística posterior al periodo estudiado.

La muestra de 20.000 noticias existente sirve para verificar ingeniería. Sus fechas observadas abarcan abril de 2009 a junio de 2020; son registros iniciales del archivo, no una muestra representativa. No se usarán sus resultados para escoger la metodología.

## D04/D06: población, precios y calendario

- Periodo propuesto: **2010–2019**, diez años naturales completos. El estudio definitivo se extraería del FNSPID completo auditado, no de las 20.000 noticias iniciales.
- Seleccionar **50 empresas** con identidad e instrumento histórico verificables, acciones ordinarias estadounidenses y al menos un 95 % de sesiones con precios utilizables. Entre las que cumplan, ordenar por número de noticias canónicas del periodo, con desempate por identificador estable. Congelar la lista y registrar pérdidas antes de examinar rendimientos o resultados de sentimiento. Esta selección por disponibilidad limita la generalización al mercado y debe declararse.
- No convertir un ticker actual en identidad histórica. Los identificadores `orig:*` y los cambios de símbolo sin evidencia independiente no entrarán automáticamente en el panel del estudio. Las noticias originales se conservan.
- Mantener D05 aprobado: calendario regular XNYS, primera apertura **estrictamente posterior** a disponibilidad. Una hora o zona sin resolver no se inventa.
- Descargar OHLC diarios, cierre ajustado, dividendos y splits; conservar la respuesta original. Aplicar a apertura y cierre de cada fecha el **mismo factor `Adj Close / Close`**, documentando la semántica del proveedor. No mezclar aperturas sin ajustar y cierres ajustados.
- Adquirir también **SPY** con idéntica política, como referencia descriptiva de mercado. El modelo principal propuesto abajo no lo incluye como predictor ni control contemporáneo; no se denominarán sus coeficientes rendimientos anormales ajustados por mercado. Si se quiere ese análisis, requiere acordar y añadir su especificación antes de ejecutar.
- Incluir margen de precios desde diciembre de 2009 hasta febrero de 2020, para disponer de extremos de las ventanas. No interpolar ni desplazar una ventana porque falte una cotización.

Objetivos simples, con `s` como primera sesión:

`r1 = C_s / O_s − 1`

`r20 = C_(s+19) / O_s − 1`

`r1_20 = C_(s+19) / C_s − 1`

## D07/D08: medición, agregación y cobertura

- FinBERT: checkpoint `ProsusAI/finbert`, revisión local identificada `0bc2ac10dda6929bcb1f77ccc43c7ec5c424f031`, comprobando pesos y tokenizador antes de su ejecución. Titulares, máximo 512 tokens, truncamiento registrado y una puntuación por texto realmente procesado; proyección posterior a vínculos aceptados. Esa proyección no equivale a sentimiento específico de cada empresa cuando un titular menciona varias.
- Loughran–McDonald: versión oficial **1993–2025**, publicada en marzo de 2026, con archivo y SHA256 congelados. Baseline léxico sin negación, stemming ni selección de palabras mediante precios. Los años negativos de las columnas de categoría significan que el término fue retirado: solo valores **mayores que cero** activan una categoría.
- Agregación principal: **media por titular**, con el mismo conjunto de noticias y denominador para positiva y negativa. Una noticia canónica contribuye una sola vez por empresa–sesión. Conservar el mapa de pertenencia y el número de noticias. La razón agrupada de términos queda disponible como sensibilidad declarada, sin escogerla por significación.
- Población analítica principal: **sesiones con noticias observadas y puntuables**, no una afirmación de cobertura de todas las noticias existentes. Conservar `coverage_status=unknown` cuando no exista evidencia independiente de completitud, y admitir esas observaciones solo bajo la política explícita `observed_news_only`.
- Las sesiones vacías de cobertura desconocida quedan con indicadores `NULL`, no sentimiento cero. `no_news` y ceros de exposición solo se permiten con evidencia de cobertura completa. Los fallos de puntuación y la asignación temporal pendiente se distinguen de ausencia de noticias.
- Sin etiquetas independientes, macro F1 y precisión predictiva permanecerán **no medidas**. El acuerdo entre métodos no las sustituye. La referencia humana sigue siendo opcional conforme a T136/T143.

## D10: asociación y contraste

Modelo propuesto por horizonte:

`retorno = efecto de empresa + beta_pos·P + beta_neg·N + gamma·n_noticias + error`

Se proponen efectos de empresa, control explícito por número de noticias y covarianza **agrupada en empresa y sesión de entrada**, con corrección de muestras finitas. Es una asociación condicionada a esas variables: la covarianza modifica la incertidumbre, no elimina factores omitidos de mercado, sector u otros.

- Exigir al menos **30 empresas y 30 fechas** efectivas para la aproximación normal agrupada. Es un umbral operativo propuesto, no garantía de validez o potencia. Si no se cumple, publicar descriptivos y mantener bloqueada la inferencia principal.
- Usar las mismas claves entre los tres horizontes al compararlos. Informar cobertura y exclusiones; no comparar coeficientes de muestras diferentes sin indicarlo.
- Incrementos propuestos: **un punto porcentual** en cada indicador nativo, `delta_pos = delta_neg = 0,01`. El contraste es `A = 0,01·beta_pos + 0,01·beta_neg`, con varianza **`c'Vc` completa**, incluida la covarianza cruzada. Informar soporte observado y extrapolación; no afirmar que toda combinación simultánea de incrementos sea factible dentro del simplex.
- Contraste bilateral de `A=0`, nivel familiar 5 %, con **Bonferroni sobre los tres horizontes del método principal**. Signo negativo con los signos de coeficientes esperados puede apoyar predominio negativo; no cambiar a una prueba unilateral después de ver resultados. El método léxico se informa como robustez, sin seleccionar el ganador por p-valor.
- No comparar directamente magnitudes entre probabilidades FinBERT y frecuencias léxicas. Diseños sin rango, covarianzas no válidas, muestras insuficientes, panel manipulado o decisiones sin confirmar quedan bloqueados.
- Para veinte sesiones persiste la posibilidad de dependencia entre empresas y ventanas vecinas que la agrupación estándar no describa completamente. Los contrastes de ese horizonte se presentarán con esa limitación; no se certifica de antemano una inferencia válida por elegir una biblioteca o superar un umbral de grupos.

## D11: Ridge opcional

Activarlo únicamente si no retrasa el análisis principal y hay panel válido; no decidir su inclusión según su resultado.

| Elemento | Propuesta |
|---|---|
| Objetivo | `r1` |
| Entrenamiento | 2010–2015 |
| Validación | 2016–2017 |
| Prueba final | 2018–2019 |
| Variantes | Referencia sin polaridad; referencia + LM; referencia + FinBERT |
| Referencia | Intercepto y número de noticias disponibles antes de apertura |
| Lambda | `0,01; 0,1; 1; 10; 100`, seleccionado por MAE de validación en cada variante |
| Desempate | Menor lambda |
| Transformación | Escalado ajustado solo en entrenamiento; intercepto sin penalizar |
| Reajuste | Entrenamiento + validación supervivientes a la purga, antes de evaluar prueba |
| Purga | Fechas completas si cualquier etiqueta termina en o después de la apertura del siguiente conjunto |
| Comparación | Mismas claves; MAE, mejora absoluta y relativa; mejora relativa `NULL` si la referencia tiene MAE cero |

El conjunto de prueba no modifica lambdas, escalado de selección, variantes ni reglas. Los modelos lingüísticos posteriores al periodo impiden presentar este ejercicio como un backtest estrictamente disponible en aquellas fechas.

## Adquisición propuesta

| Recurso | Fuente propuesta y comprobación | Alternativa / límite |
|---|---|---|
| LM 1993–2025 | [Notre Dame SRAF, fuente oficial](https://sraf.nd.edu/loughranmcdonald-master-dictionary/). Declara uso académico gratuito; enlaza CSV y documentación. Descargar original, guardar versión, tamaño, SHA256 y procedencia. | Se consultó la página; el CSV **no se ha descargado** en T144. Un intento de abrir su enlace mediante el servicio de búsqueda devolvió 503. |
| OHLC, cierre ajustado, splits/dividendos | [Documentación de yfinance](https://ranaroussi.github.io/yfinance/reference/yfinance.price_history.html) y [ajustes de precios](https://ranaroussi.github.io/yfinance/advanced/price_adjustment.html). Proponer Yahoo mediante una versión fijada de yfinance, conservando bruto y transformación explícita. Probar primero tres símbolos históricamente identificados y SPY. | Acceso, disponibilidad histórica, símbolos retirados y condiciones de uso deben verificarse en ese piloto; no se garantiza cobertura ni se ha descargado nada. [El proyecto explica las condiciones de uso de los datos](https://github.com/ranaroussi/yfinance). |
| Alternativa de precios | [API oficial Alpha Vantage](https://www.alphavantage.co/documentation/), `TIME_SERIES_DAILY_ADJUSTED`, con cierre ajustado y eventos corporativos. | El endpoint figura como **Premium**. No contratar ni pagar sin petición expresa; no se propone como descarga gratuita garantizada. |
| Benchmark | SPY, del mismo proveedor/revisión de los precios de acciones, con ventanas y ajustes idénticos. | Su uso inicial es descriptivo; no se añade silenciosamente a la matriz de predicción. |

No recomiendo mezclar proveedores para cubrir huecos sin una política previa de reconciliación. Cada original y cada derivado tendrá manifiesto; una descarga no acredita por sí sola exactitud ni compatibilidad histórica.

## Qué significa aprobar esta propuesta

Autorizar estas reglas y el piloto gratuito de adquisición, sin compras. Después se materializarán la población y los identificadores reales, se auditarán cobertura/precios y se congelarán configuraciones antes de resultados. Si el piloto no cumple los criterios, se informará del bloqueo y se propondrá una alternativa; no se rebajarán umbrales ni se cambiará la metodología para obtener significación.

P12 no se considerará terminado hasta que la matriz V01–V58 esté acreditada o sus conflictos de contrato se resuelvan expresamente, y exista un recorrido real completo reproducible. La propuesta no convierte sus pendientes actuales en pruebas superadas.
