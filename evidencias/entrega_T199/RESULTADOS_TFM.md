# Conclusiones y resultados del TFM

Sentimiento de titulares financieros y asimetría de los rendimientos posteriores a 1 y 20 sesiones bursátiles.

Informe consolidado de la ejecución T185 y su recuperación T198. Fecha: 1 de diciembre de 2026. Documento de trabajo para revisión académica; no sustituye la memoria ni la revisión humana independiente.

## 1. Conclusiones principales

El análisis no aporta evidencia estadística suficiente de asimetría en el contraste preespecificado entre sentimiento positivo y negativo. Los seis contrastes principales tienen valores p ajustados superiores a 0,05, y las tres sensibilidades mantienen la ausencia de rechazo. No se demuestra equivalencia ni ausencia de asociación; tampoco se identifica un mecanismo psicológico causal. Fuentes: [S12](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/finbert-principal/analisis_asociaciones.json), [S22](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/lm-principal/analisis_asociaciones.json).

En predicción fuera de muestra, FinBERT reduce el error absoluto medio de Ridge un 0,269 % relativo frente a la referencia basada en número de noticias, y aumenta el acierto direccional de 51,21 % a 54,05 %. LM aporta una mejora del MAE del 0,054 %. Son mejoras descriptivas pequeñas: no se ha contrastado la significación de su diferencia ni se ha probado rentabilidad con costes. Fuentes: [S30](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/ridge/ridge.json).

El cierre computacional es complete y no hay etapas bloqueadas. Esta finalización técnica debe distinguirse de las limitaciones científicas: cobertura de noticias desconocida, ausencia de referencia humana de sentimiento, señales de idioma no validadas y 726.109 titulares sin puntuación LM que la evaluación marca como no explicados. Fuentes: [S01](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/resultado.json), [S31](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/evaluar-mediciones/evaluacion_mediciones.json).

| Resultado | FinBERT | LM |
| --- | --- | --- |
| p ajustada, 1 sesión | 0,875055 | 0,473241 |
| p ajustada, 20 sesiones | 1,000000 | 0,448461 |
| p ajustada, continuidad 1–20 | 0,817591 | 0,610049 |
| Mejora relativa de MAE Ridge | 0,269 % | 0,054 % |

La formulación defendible es: en esta muestra observacional, bajo este calendario y esta ventana de entrada, no se detecta una diferencia robusta entre polaridades; el sentimiento FinBERT ofrece una mejora predictiva modesta. Los resultados no autorizan afirmar que las noticias no importan, que el mercado es eficiente o que FinBERT constituye una estrategia de inversión.

## 2. Datos, población y calendario

La auditoría histórica T088 registró 13.057.514 filas del original FNSPID. La revisión usada por el estudio contiene 13.042.040 noticias y 3.752.275 vínculos empresariales. Son unidades diferentes: una noticia, un texto único, un vínculo y una observación empresa–sesión no son intercambiables. No se atribuye aquí la diferencia entre el original y la revisión a una única causa sin reconciliación fila a fila.

| Unidad | Recuento |
| --- | --- |
| Noticias de la revisión | 13.042.040 |
| Noticias con vínculo aceptado | 3.752.275 |
| Noticias sin vínculo aceptado | 9.289.765 |
| Empresas congeladas | 50 |
| Filas de cada panel | 125.800 |
| Muestra común de asociaciones | 88.404 |
| Filas de Ridge, entrenamiento/validación/prueba | 57.004 / 15.201 / 16.199 |

El periodo preespecificado es 2010–2019. El cierre T177 seleccionó 50 empresas tras revisar 60 candidatas y excluir diez, con corte en LLY. Hay 2.578 sesiones por serie y por SPY y 131.478 precios congelados entre las 51 series. La selección usa evidencia histórica y cobertura de precios; requiere revisión humana independiente. BKR incorpora la reconciliación BHI/BHGE/BKR. Fuentes: [S03](C:/Users/hugoo/Desktop/TFM/pruebas/T177/cierre-validado/poblacion_congelada.json), [S04](C:/Users/hugoo/Desktop/TFM/pruebas/T177/cierre-validado/revision_poblacion.json), [S05](C:/Users/hugoo/Desktop/TFM/pruebas/T177/cierre-validado/precios_congelados.csv).

Se utiliza XNYS, versión 4.11.3, y precios con ajuste de rentabilidad total, aplicando el mismo factor a apertura, máximo, mínimo y cierre. SPY es referencia descriptiva, no control de mercado del contraste principal, cuya configuración declara benchmark=none. No se calcula aquí una comparación adicional frente a SPY.

D05 asigna cada noticia a una sesión de entrada según disponibilidad temporal. Una fecha sin hora se trata como disponible al final del día; las marcas a medianoche siguen la regla documentada de fin de la jornada anterior. La ventana comienza en la apertura asignada: no mide el movimiento previo a esa apertura ni la reacción total a la publicación. r_1 llega al cierre de la primera sesión; r_20 al cierre de la vigésima; r_1_20 va del cierre de la primera al cierre de la vigésima.

Los dos paneles tienen 125.800 filas y cero faltas de precio de entrada. La cobertura de noticias consta como unknown en las 125.800 filas de cada panel. La política observed_news_only permite estudiar las noticias observadas, pero no certificar cobertura exhaustiva ni interpretar automáticamente la falta de noticia como sentimiento neutral. Fuentes: [S11](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/panel-finbert/panel_manifest.json), [S21](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/panel-lm/panel_manifest.json).

## 3. Medición del sentimiento y cobertura

FinBERT es el método principal y Loughran–McDonald (LM) la comprobación de robustez. FinBERT usa probabilidades de clase; LM usa frecuencias léxicas. No se combinan sus escalas ni se comparan directamente los tamaños de sus coeficientes como si fueran la misma medida. La agregación por sesión es la media de titulares (title_mean). Fuentes: [S10](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/finbert/sentimiento_manifest.json), [S20](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/lm/diccionario_manifest.json).

| Medida | FinBERT | LM |
| --- | --- | --- |
| Titulares puntuados | 13.042.035 | 12.315.931 |
| Positivos | 2.647.865 | 1.121.003 |
| Negativos | 1.956.371 | 1.584.994 |
| Neutrales | 8.437.799 | 9.609.934 |
| Elegibles sin puntuación | 5 | 726.109 |
| Filas de puntuación inválidas | 0 | 0 |
| Errores de proyección a empresa | 0 | 0 |

FinBERT procesó 13.042.040 noticias, de las que cinco carecen de contenido puntuable; se usaron 9.525.950 textos únicos y CUDA. Modelo ProsusAI/finbert, revisión 0bc2ac10dda6929bcb1f77ccc43c7ec5c424f031, longitud máxima 512, cero titulares registrados como truncados. El diccionario LM es la edición 1993–2025, con 347 palabras positivas y 2.345 negativas; la negación no se aplica.

La cobertura LM exige una salvedad explícita. Frente a 13.042.040 noticias elegibles, la evaluación encuentra 12.315.931 titulares puntuados y 726.109 sin puntuación, un 5,57 %. Esos 726.109 figuran también como unexplained_eligible_titles; no se deben convertir en neutros ni dar por explicado su motivo. El manifiesto de LM registra 3.752.270 asignaciones puntuadas y cinco no puntuables: esos cinco vínculos no explican el déficit global de titulares. Debe reconciliarse esta diferencia antes de presentar la medición LM como exhaustivamente validada. Fuentes: [S31](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/evaluar-mediciones/evaluacion_mediciones.json).

Sobre 12.315.931 titulares comunes, los métodos discrepan en 3.865.751 etiquetas (31,39 %). La concordancia es acuerdo entre métodos, no precisión. No se dispone de referencia humana para estimar macro-F1 o exactitud.

| FinBERT / LM | Negativo | Neutral | Positivo |
| --- | --- | --- | --- |
| Negativo | 919.221 | 981.787 | 55.363 |
| Neutral | 508.298 | 6.896.633 | 431.314 |
| Positivo | 157.475 | 1.731.514 | 634.326 |

Las señales de idioma no son un detector validado. FinBERT registra 799.344 titulares con escritura no latina y 11.565.469 indeterminados; no certifican una población exclusivamente inglesa ni prueban por sí solas un idioma concreto. El sentimiento de un titular se proyecta a sus empresas vinculadas y no equivale a sentimiento específico sobre cada empresa.

## 4. Diseño de asociación e interpretación del contraste

El contraste principal usa OLS, efectos de empresa absorbidos, control news_count y covarianza agrupada por empresa y fecha, sin recorte de autovalores. Utiliza las mismas 88.404 claves empresa–sesión en ambos métodos y los tres horizontes. La muestra común representa 70,27 % de las filas de cada panel; no se atribuyen las exclusiones a un solo filtro sin un desglose adicional.

La hipótesis principal es H0: β_positivo + β_negativo = 0. El contraste publicado es 0,01 × (β_positivo + β_negativo): compara incrementos de un punto porcentual en cada indicador, manteniendo el control y los efectos fijos. Se usa una prueba bilateral, referencia normal y Bonferroni sobre tres horizontes dentro de cada análisis; no es una corrección conjunta sobre los 24 contrastes.

La interpretación como igualdad de magnitudes entre polaridades requiere atender a los signos esperados: β_positivo > 0 y β_negativo < 0. Solo se cumplen a una sesión en los dos métodos. En los horizontes largos, la ausencia de rechazo de la suma no debe describirse como una demostración de respuestas de signo opuesto y magnitud igual.

| Método | h | β positivo | β negativo | Contraste (pb) | EE (pb) | p ajustada |
| --- | --- | --- | --- | --- | --- | --- |
| FB | 1 | 0,00169121 | -0,0021421 | -0,045089 | 0,0427614 | 0,875055 |
| FB | 20 | 0,000458737 | 0,0018891 | 0,234784 | 0,261497 | 1 |
| FB | 1–20 | -0,00127864 | 0,00407355 | 0,279491 | 0,254719 | 0,817591 |
| LM | 1 | 0,00844329 | -0,00500595 | 0,343734 | 0,243319 | 0,473241 |
| LM | 20 | 0,0151974 | 0,00672643 | 2,19238 | 1,52107 | 0,448461 |
| LM | 1–20 | 0,00636506 | 0,0121731 | 1,85381 | 1,45732 | 0,610049 |

FB = FinBERT; h = horizonte en sesiones.

Un punto básico (pb) equivale a 0,0001 unidades de rendimiento. Los contrastes y sus errores estándar se convierten multiplicando por 10.000. Las cifras de las tablas se redondean para lectura; los JSON y CSV asociados conservan la precisión original.

A una sesión, el contraste FinBERT es −0,0451 pb, con p ajustada 0,8751; el contraste LM es 0,3437 pb, con p ajustada 0,4732. La dirección del contraste difiere entre métodos y ninguno rechaza la nulidad. En las ventanas largas tampoco hay rechazo, pero faltan los signos esperados para interpretar el contraste como una comparación simple de intensidades positiva y negativa.

## 5. Los 24 contrastes y las sensibilidades

Cada método tiene cuatro especificaciones: principal; efectos de empresa con dummies y recorte PSD; agrupación por empresa con HAC temporal; y referencia t con min(G_empresa, G_fecha) − 1 grados de libertad. HAC utiliza cinco rezagos a una sesión y veinte en r_20 y r_1_20. Las sensibilidades califican la robustez y no sustituyen la regla principal preespecificada.

### 5.1 FinBERT

| Ajuste | h | Contraste (pb) | EE (pb) | p nominal | p ajustada |
| --- | --- | --- | --- | --- | --- |
| Principal | 1 | -0,045089 | 0,0427614 | 0,291685 | 0,875055 |
| Principal | 20 | 0,234784 | 0,261497 | 0,369267 | 1 |
| Principal | 1–20 | 0,279491 | 0,254719 | 0,27253 | 0,817591 |
| Recorte PSD | 1 | -0,045089 | 0,0435884 | 0,300937 | 0,90281 |
| Recorte PSD | 20 | 0,234784 | 0,264033 | 0,373883 | 1 |
| Recorte PSD | 1–20 | 0,279491 | 0,256916 | 0,276653 | 0,82996 |
| HAC | 1 | -0,045089 | 0,0470863 | 0,338273 | 1 |
| HAC | 20 | 0,234784 | 0,464665 | 0,613365 | 1 |
| HAC | 1–20 | 0,279491 | 0,447862 | 0,53259 | 1 |
| Referencia t | 1 | -0,045089 | 0,0427614 | 0,296857 | 0,89057 |
| Referencia t | 20 | 0,234784 | 0,261497 | 0,373657 | 1 |
| Referencia t | 1–20 | 0,279491 | 0,254719 | 0,277893 | 0,83368 |

### 5.2 Loughran–McDonald

| Ajuste | h | Contraste (pb) | EE (pb) | p nominal | p ajustada |
| --- | --- | --- | --- | --- | --- |
| Principal | 1 | 0,343734 | 0,243319 | 0,157747 | 0,473241 |
| Principal | 20 | 2,19238 | 1,52107 | 0,149487 | 0,448461 |
| Principal | 1–20 | 1,85381 | 1,45732 | 0,20335 | 0,610049 |
| Recorte PSD | 1 | 0,343734 | 0,243378 | 0,157848 | 0,473543 |
| Recorte PSD | 20 | 2,19238 | 1,52112 | 0,1495 | 0,448501 |
| Recorte PSD | 1–20 | 1,85381 | 1,45735 | 0,203358 | 0,610074 |
| HAC | 1 | 0,343734 | 0,244261 | 0,159356 | 0,478067 |
| HAC | 20 | 2,19238 | 2,11143 | 0,299111 | 0,897334 |
| HAC | 1–20 | 1,85381 | 2,05958 | 0,368072 | 1 |
| Referencia t | 1 | 0,343734 | 0,243319 | 0,164067 | 0,492202 |
| Referencia t | 20 | 2,19238 | 1,52107 | 0,155848 | 0,467543 |
| Referencia t | 1–20 | 1,85381 | 1,45732 | 0,209354 | 0,628061 |

Los 24 contrastes están complete y ninguno rechaza al nivel del 5 %. La falta de rechazo permanece con HAC, con la distribución t y con el recorte PSD. Esta consistencia de no rechazo no transforma el resultado en una prueba de equivalencia ni elimina las limitaciones de datos.

## 6. Diagnósticos numéricos y soporte

Se conserva la covarianza original y la efectiva de cada ajuste, sus autovalores, tolerancias, rangos y diagnósticos PSD. En la tabla, λ mín. es el menor autovalor de la matriz original, n− cuenta autovalores negativos y recorte indica si se aplicó ajuste. La columna de soporte cuenta filas cuyo incremento simultáneo de indicadores supera la suma uno; no es un recuento de datos originales inválidos.

| Método | Ajuste | h | λ mín. | n− | Recorte | Fuera de suma 1 |
| --- | --- | --- | --- | --- | --- | --- |
| FINBERT | P | 1 | 8,649e-11 | 0 | No | 411 |
| FINBERT | P | 20 | 9,814e-09 | 0 | No | 411 |
| FINBERT | P | 1–20 | 1,014e-08 | 0 | No | 411 |
| FINBERT | R | 1 | -1,763e-06 | 43 | Sí | 411 |
| FINBERT | R | 20 | -3,389e-05 | 38 | Sí | 411 |
| FINBERT | R | 1–20 | -3,276e-05 | 39 | Sí | 411 |
| FINBERT | H | 1 | 8,615e-11 | 0 | No | 411 |
| FINBERT | H | 20 | 2,053e-08 | 0 | No | 411 |
| FINBERT | H | 1–20 | 1,949e-08 | 0 | No | 411 |
| FINBERT | T | 1 | 8,649e-11 | 0 | No | 411 |
| FINBERT | T | 20 | 9,814e-09 | 0 | No | 411 |
| FINBERT | T | 1–20 | 1,014e-08 | 0 | No | 411 |
| LM | P | 1 | 8,838e-11 | 0 | No | 0 |
| LM | P | 20 | 9,869e-09 | 0 | No | 0 |
| LM | P | 1–20 | 1,009e-08 | 0 | No | 0 |
| LM | R | 1 | -1,779e-06 | 43 | Sí | 0 |
| LM | R | 20 | -3,403e-05 | 38 | Sí | 0 |
| LM | R | 1–20 | -3,289e-05 | 39 | Sí | 0 |
| LM | H | 1 | 8,637e-11 | 0 | No | 0 |
| LM | H | 20 | 2,004e-08 | 0 | No | 0 |
| LM | H | 1–20 | 1,892e-08 | 0 | No | 0 |
| LM | T | 1 | 8,838e-11 | 0 | No | 0 |
| LM | T | 20 | 9,869e-09 | 0 | No | 0 |
| LM | T | 1–20 | 1,009e-08 | 0 | No | 0 |

P = principal; R = dummies y recorte; H = HAC; T = referencia t. La política report_extrapolation conserva el diagnóstico de incrementos fuera del soporte en lugar de suprimirlo. En FinBERT, que usa probabilidades, la restricción de suma de polaridades es relevante; en LM los indicadores representan frecuencias léxicas. Los diagnósticos completos, pesos del contraste, matrices originales/efectivas y huellas del diseño se mantienen en los informes JSON de cada ajuste.

## 7. Capacidad predictiva con Ridge

El objetivo preespecificado es r_1. La referencia usa news_count; se añaden los indicadores positivo y negativo de LM o FinBERT por separado. Se mantienen intercepto, escalado y reajuste final, con purga temporal purge_equal. La parrilla es 0,01; 0,1; 1; 10; 100 y el desempate selecciona la penalización menor. Las tres variantes eligieron 100, el extremo superior de la parrilla: no se ha ampliado tras observar los resultados. Fuentes: [S30](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/ridge/ridge.json).

| Partición | Primera sesión | Última sesión | Filas |
| --- | --- | --- | --- |
| Entrenamiento | 2010-01-04 | 2015-12-31 | 57.004 |
| Validación | 2016-01-04 | 2017-12-29 | 15.201 |
| Prueba | 2018-01-02 | 2019-12-31 | 16.199 |

Los cortes son 31/12/2015 y 31/12/2017. La disponibilidad de predictores se fija en la apertura de entrada y la de la etiqueta al cierre del objetivo. El registro de fechas purgadas en ambas fronteras es vacío: la regla estuvo activa pero no eliminó fechas en esta ejecución. La prueba contiene 16.199 observaciones y no se utiliza para elegir la penalización.

| Variante | MAE | Acierto de signo | Aciertos | Mejora MAE |
| --- | --- | --- | --- | --- |
| Referencia | 0,010961394 | 51,21 % | 8296 | — |
| Referencia + LM | 0,010955523 | 51,53 % | 8348 | 0,054 % |
| Referencia + FinBERT | 0,010931888 | 54,05 % | 8756 | 0,269 % |

El MAE está expresado en unidades de rendimiento: 0,0109614 equivale a un error absoluto medio de 1,09614 puntos porcentuales. La reducción absoluta del MAE de FinBERT es 0,0000295057, unos 0,2951 pb de error; la de LM es 0,00000587089, unos 0,0587 pb. La mejora relativa es 0,269 % y 0,054 %, respectivamente.

El acierto de signo compara exactamente signo(predicción) y signo(real); cero cuenta como signo propio. FinBERT añade 460 aciertos y 2,84 puntos porcentuales frente a la referencia. LM añade 52 aciertos y 0,32 puntos porcentuales. No se han calculado aquí intervalos, contraste de diferencia predictiva, backtest, costes, riesgo ni rendimiento de una estrategia.

## 8. Limitaciones y conclusiones académicas

Ausencia de identificación causal. El diseño observacional mide asociaciones posteriores a una apertura asignada. No aísla el efecto causal de publicar una noticia ni mide directamente aversión a las pérdidas u otros mecanismos psicológicos individuales.

Resultado no significativo. No rechazar H0 no prueba simetría, equivalencia ni ausencia de efecto. Una conclusión de equivalencia requeriría márgenes preespecificados y su propio contraste.

Cobertura y selección. La cobertura de noticias es desconocida y la política usa lo observado. La población de 50 empresas se basa en ranking, disponibilidad y expedientes; no es una muestra aleatoria del mercado ni una certificación histórica externa independiente.

Validez de sentimiento. Sin referencia humana no se estima precisión ni macro-F1. El desacuerdo de 31,39 % entre métodos no identifica cuál es correcto. Las señales de idioma y la proyección del titular a cada empresa restringen la interpretación.

Cobertura LM pendiente de reconciliación. Los 726.109 titulares que la evaluación marca como no puntuados/no explicados deben investigarse. La finalización complete no cancela esta observación ni acredita validez semántica exhaustiva de LM.

Ventana y signos. Los resultados excluyen los movimientos previos a la apertura de entrada. En las ventanas largas no se cumple el patrón de signos necesario para una interpretación directa de mayor intensidad negativa frente a positiva.

Predicción y generalización. La mejora Ridge es modesta, la penalización elegida está en el borde de la parrilla y no se ha contrastado su significación. La prueba termina en 2019; no acredita desempeño actual ni rentabilidad económica.

Conclusión para la memoria: los resultados no respaldan una asimetría robusta del contraste preespecificado en esta muestra. A una sesión aparecen los signos esperados, pero la diferencia no es estadísticamente concluyente; a horizontes largos tampoco se obtiene rechazo y los signos dificultan la lectura como asimetría de intensidades. FinBERT mejora ligeramente la predicción de una sesión frente a una referencia sencilla. Estas afirmaciones deben presentarse junto con la cobertura desconocida, la falta de referencia humana y la reconciliación LM pendiente.

Revisión humana pendiente: comprobar selección y evidencia histórica, resolver la cobertura LM, contrastar las tablas y la adecuación metodológica, revisar las fuentes bibliográficas y asumir la autoría de la interpretación y las conclusiones académicas. Este informe reúne resultados existentes; no sustituye esas decisiones ni presenta nuevos contrastes como preespecificados.

## 9. Flujo reproducible y cronología técnica

El flujo seguido es: conservar original y procedencia; auditar el FNSPID; fijar tratamientos y vínculos empresariales; normalizar y cargar DuckDB; clasificar y congelar la población con originales históricos y precios; asignar calendario XNYS; medir FinBERT y LM; evaluar mediciones; construir ambos paneles; ejecutar D10 y sus sensibilidades sobre muestra común; entrenar Ridge con cortes temporales; verificar huellas y escribir el cierre. Los insumos, configuraciones y resultados originales se conservan.

| Intervención | Hecho y recuperación |
| --- | --- |
| T088–T119 | Auditoría del original, tratamientos y política de vínculo por ticker de origen o catálogo/Qwen. |
| T154–T177 | Protocolo aprobado, LM y precios, preparación completa y cierre histórico de 50 empresas. |
| T178–T181 | Pruebas técnicas, CUDA y conservación de cinco titulares no puntuables. |
| T182–T189 | Fallos de memoria/transacción y desarrollo de persistencia recuperable por bloques. |
| T191–T193 | Ejecución T185, recuperación SQLite/WAL y traslado autorizado al SSD. |
| T194–T196 | Encargo de informe, seguimiento y LM transaccional por bloques; FinBERT completo reutilizado. |
| T197 | Diagnóstico de apagado Windows a las 03:22:54 del 1/12, durante lm-t. |
| T198 | Reanudación 08:34:14; solo lm-t, Ridge y cierre. Final complete a las 09:12:01. |

La reanudación conservó los 5.704.870 titulares LM heredados de la recuperación T196, el ID científico original y el código productor; la implementación de almacenamiento se identificó aparte. No se interpreta el cambio de almacenamiento como un modelo nuevo. El apagado posterior de T197 dejó intactos siete análisis, que T198 verificó y reutilizó; el cierre final comprobó la base y los catorce archivos de esos siete análisis.

Para reproducir desde insumos congelados: verificar población y referencias; usar Python 3.14.7 y las dependencias inline del lanzador, incluidos DuckDB 2.0.0, PyTorch 2.11.0+cu128, Transformers 4.57.6, exchange-calendars 4.11.3 y NumPy 2.5.5; comprobar CUDA para inferencia FinBERT; ejecutar el pipeline en una carpeta nueva conservando las configuraciones. Las rutas históricas D: se resuelven a la copia activa del SSD mediante traslado_runtime_T193.py.

Comandos de verificación del entorno e insumos: uv run --offline --script pruebas/T185/ejecutar_estudio.py --verificar-entorno y uv run --offline --script pruebas/T185/ejecutar_estudio.py --verificar-traslado. La validación usada para la recuperación fue uv run --offline --script pruebas/T185/reanudar_T198.py --validar. Los lanzadores históricos rechazan algunos productos ya existentes: no deben ejecutarse de nuevo sobre la carpeta final como si fueran comandos idempotentes. Una reproducción íntegra necesita una carpeta de salida nueva y referencias equivalentes, no borrar los resultados actuales.

Las huellas de fases anteriores pueden corresponder a estados previos o al ámbito panel_inputs; deben distinguirse de la huella de la base final del apéndice B.

## Apéndice A. Las 50 empresas congeladas

Orden según rango de selección T177; cada serie seleccionada alcanza la cobertura de precios indicada. Esta cobertura de precios no debe confundirse con cobertura de noticias. Fuentes: [S03](C:/Users/hugoo/Desktop/TFM/pruebas/T177/cierre-validado/poblacion_congelada.json).

| Rango | Ticker | Identificador | Cobertura | Sesiones |
| --- | --- | --- | --- | --- |
| 1 | JPM | sec:19617 | 100,00 % | 2.578 |
| 2 | AAPL | sec:320193 | 100,00 % | 2.578 |
| 3 | MS | sec:895421 | 100,00 % | 2.578 |
| 4 | MCO | sec:1059556 | 100,00 % | 2.578 |
| 5 | GS | sec:886982 | 100,00 % | 2.578 |
| 6 | BLK | sec:2012383 | 100,00 % | 2.578 |
| 7 | NOV | sec:1021860 | 100,00 % | 2.578 |
| 8 | C | sec:831001 | 100,00 % | 2.578 |
| 9 | BAC | sec:70858 | 100,00 % | 2.578 |
| 11 | MSFT | sec:789019 | 100,00 % | 2.578 |
| 12 | BK | sec:1390777 | 100,00 % | 2.578 |
| 13 | AMZN | sec:1018724 | 100,00 % | 2.578 |
| 14 | WFC | sec:72971 | 100,00 % | 2.578 |
| 15 | BA | sec:12927 | 100,00 % | 2.578 |
| 16 | VZ | sec:732712 | 100,00 % | 2.578 |
| 18 | T | sec:732717 | 100,00 % | 2.578 |
| 19 | GPS | sec:39911 | 100,00 % | 2.578 |
| 20 | MMM | sec:66740 | 100,00 % | 2.578 |
| 21 | ORCL | sec:1341439 | 100,00 % | 2.578 |
| 22 | IBM | sec:51143 | 100,00 % | 2.578 |
| 23 | INTC | sec:50863 | 100,00 % | 2.578 |
| 24 | WMT | sec:104169 | 100,00 % | 2.578 |
| 25 | PFE | sec:78003 | 100,00 % | 2.578 |
| 26 | CSCO | sec:858877 | 100,00 % | 2.578 |
| 28 | NFLX | sec:1065280 | 100,00 % | 2.578 |

## Apéndice A. Empresas, continuación

| Rango | Ticker | Identificador | Cobertura | Sesiones |
| --- | --- | --- | --- | --- |
| 29 | KO | sec:21344 | 100,00 % | 2.578 |
| 30 | MCD | sec:63908 | 100,00 % | 2.578 |
| 31 | KR | sec:56873 | 100,00 % | 2.578 |
| 32 | FDX | sec:1048911 | 100,00 % | 2.578 |
| 33 | CMCSA | sec:1166691 | 100,00 % | 2.578 |
| 34 | QCOM | sec:804328 | 100,00 % | 2.578 |
| 35 | HD | sec:354950 | 100,00 % | 2.578 |
| 36 | M | sec:794367 | 100,00 % | 2.578 |
| 37 | HAL | sec:45012 | 100,00 % | 2.578 |
| 38 | NVDA | sec:1045810 | 100,00 % | 2.578 |
| 39 | CI | sec:1739940 | 100,00 % | 2.578 |
| 42 | LMT | sec:936468 | 100,00 % | 2.578 |
| 44 | GILD | sec:882095 | 100,00 % | 2.578 |
| 45 | MA | sec:1141391 | 100,00 % | 2.578 |
| 46 | WDC | sec:106040 | 100,00 % | 2.578 |
| 47 | AXP | sec:4962 | 100,00 % | 2.578 |
| 50 | MET | sec:1099219 | 100,00 % | 2.578 |
| 51 | BLL | sec:9389 | 100,00 % | 2.578 |
| 52 | BSX | sec:885725 | 100,00 % | 2.578 |
| 53 | TXN | sec:97476 | 100,00 % | 2.578 |
| 54 | CRM | sec:1108524 | 100,00 % | 2.578 |
| 55 | BKR | sec:1701605 | 100,00 % | 2.578 |
| 57 | LEN | sec:920760 | 100,00 % | 2.578 |
| 59 | BIIB | sec:875045 | 100,00 % | 2.578 |
| 60 | LLY | sec:59478 | 100,00 % | 2.578 |

## Apéndice B. Fuentes, ficheros y huellas

Todos los ficheros de este índice se comprobaron por existencia y SHA256 al consolidar la entrega, incluidos la base final y las ocho matrices. Las rutas corresponden al SSD activo. El CSV RESULTADOS_TFM_FUENTES.csv contiene las rutas absolutas, tamaños y huellas completas; RESULTADOS_TFM_DATOS.json conserva la extracción agregada, configuraciones y diagnósticos. No contiene millones de titulares ni sustituye los originales. Las matrices detalladas y las predicciones por observación siguen en sus JSON de origen.

El original FNSPID registra la huella 5d4c018036bd82ca821da71b7a9c0c7db3289642e0fc6f897ea69f4a0c5135c3 en datos/procedencia.json. Es una huella histórica declarada; no se recalculó aquí el original completo.

**S01. [pruebas/T185/estudio/resultado.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/resultado.json)**
SHA256: `05c0a3bffd5032e0b2a1fb759ab1704cba5e6b7a5c2e52a352a573427651e3c0`

**S02. [pruebas/T185/ejecucion.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/ejecucion.json)**
SHA256: `1206a4262fc88052d473f8a76e1294c89fcdb60440480db17b514f51df2ef77c`

**S03. [pruebas/T177/cierre-validado/poblacion_congelada.json](C:/Users/hugoo/Desktop/TFM/pruebas/T177/cierre-validado/poblacion_congelada.json)**
SHA256: `ce10d486e004fc2a8ee89c34450292ccc4f0a3c47758df0b556d6aef9167f7b6`

**S04. [pruebas/T177/cierre-validado/revision_poblacion.json](C:/Users/hugoo/Desktop/TFM/pruebas/T177/cierre-validado/revision_poblacion.json)**
SHA256: `2f2adb2fe9678dee47fbb2b07b701a36a8aee6a845c60b50d5a1c3212a2301ab`

**S05. [pruebas/T177/cierre-validado/precios_congelados.csv](C:/Users/hugoo/Desktop/TFM/pruebas/T177/cierre-validado/precios_congelados.csv)**
SHA256: `2995b6f87e13ba868ce06db0f76b428cee21e5ea470a85191ee8d78d0aeb1b25`

**S06. [pruebas/T185/reanudar_T198.py](C:/Users/hugoo/Desktop/TFM/pruebas/T185/reanudar_T198.py)**
SHA256: `4e45124b272edf4c11241914ed700b547a9cd4114354d7a31a1e5412bd35c26e`

**S07. [pruebas/T185/ejecutar_estudio.py](C:/Users/hugoo/Desktop/TFM/pruebas/T185/ejecutar_estudio.py)**
SHA256: `60019610460169d968f269c4aaf9dcf015267dc0d342376ffdd7daa6cdda44db`

**S08. [software/backend.py](C:/Users/hugoo/Desktop/TFM/software/backend.py)**
SHA256: `955f4647af74e554b4c5bd4b6f43f0bb519d473f27a188953d278fde94e4a49d`

**S09. [pruebas/T198/verificacion_previa.json](C:/Users/hugoo/Desktop/TFM/pruebas/T198/verificacion_previa.json)**
SHA256: `f62ee5d67f0b2b3c62e474e0cbc65599238927365dbf02797fef3d11524f846c`

**S10. [pruebas/T185/estudio/finbert/sentimiento_manifest.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/finbert/sentimiento_manifest.json)**
SHA256: `c1cb9245176ac09ddfa5702c7bb6fcc9217acb29e06f9a3d8cfd59adf691664a`

**S11. [pruebas/T185/estudio/panel-finbert/panel_manifest.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/panel-finbert/panel_manifest.json)**
SHA256: `e5155f9687afc849b5d8af2a00c9c2fc893bba7ed8ea977a5107a8b346425128`

**S12. [pruebas/T185/estudio/finbert-principal/analisis_asociaciones.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/finbert-principal/analisis_asociaciones.json)**
SHA256: `27f5052b1a259d455b66d95baf52d6ee683dac5719255ecdab5b365d6fd58c57`

**S13. [pruebas/T185/estudio/finbert-principal/matriz_analisis.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/finbert-principal/matriz_analisis.json)**
SHA256: `4c56d3f2de2d884d1df35c9854bc25abe3fc6cb1ae9d8db4f84338092af7a88a`

**S14. [pruebas/T185/estudio/finbert-recorte/analisis_asociaciones.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/finbert-recorte/analisis_asociaciones.json)**
SHA256: `0057e59d05d875171ddc7cbdfd49e4c0dd7832aac5ac9539ae8f77cf0c3ad19d`

**S15. [pruebas/T185/estudio/finbert-recorte/matriz_analisis.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/finbert-recorte/matriz_analisis.json)**
SHA256: `d129f150ea5f342b1576f5f0fa9ae998e1270d24d88213bd5a30c8fc0d70b97d`

**S16. [pruebas/T185/estudio/finbert-hac/analisis_asociaciones.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/finbert-hac/analisis_asociaciones.json)**
SHA256: `5f460941a4dfd995136a2a8668214c1539eccfe7a4c69bc0b0f415baa80270bf`

**S17. [pruebas/T185/estudio/finbert-hac/matriz_analisis.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/finbert-hac/matriz_analisis.json)**
SHA256: `4c56d3f2de2d884d1df35c9854bc25abe3fc6cb1ae9d8db4f84338092af7a88a`

**S18. [pruebas/T185/estudio/finbert-t/analisis_asociaciones.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/finbert-t/analisis_asociaciones.json)**
SHA256: `74be9255bae7a5632bd006a675c64bdc5bcd3459f77e3f70532b9dd100200189`

**S19. [pruebas/T185/estudio/finbert-t/matriz_analisis.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/finbert-t/matriz_analisis.json)**
SHA256: `4c56d3f2de2d884d1df35c9854bc25abe3fc6cb1ae9d8db4f84338092af7a88a`

**S20. [pruebas/T185/estudio/lm/diccionario_manifest.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/lm/diccionario_manifest.json)**
SHA256: `a5db8c153079ebf1856ae045ff6769bc468df14e37e6ab480b87236610f203f3`

**S21. [pruebas/T185/estudio/panel-lm/panel_manifest.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/panel-lm/panel_manifest.json)**
SHA256: `1a45b89c7ca2bef9ae450a5aae7a3a82a8ac15384bde0a1267123343466e177e`

**S22. [pruebas/T185/estudio/lm-principal/analisis_asociaciones.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/lm-principal/analisis_asociaciones.json)**
SHA256: `68cc823a08736bde41d14d13ac6e6b0d0124d9fb1f64b4d58e23efa89a363ad4`

**S23. [pruebas/T185/estudio/lm-principal/matriz_analisis.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/lm-principal/matriz_analisis.json)**
SHA256: `32096360d3f1a38570bc7ae368f83088e2c97a7c83c3a0b10e225053a7032c53`

**S24. [pruebas/T185/estudio/lm-recorte/analisis_asociaciones.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/lm-recorte/analisis_asociaciones.json)**
SHA256: `57469eab2c26b220ab263df05d4947ee3fdc08cc6dada448c6fa1153e4dffe13`

**S25. [pruebas/T185/estudio/lm-recorte/matriz_analisis.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/lm-recorte/matriz_analisis.json)**
SHA256: `bafe70656dc611ec45ee71d70009d6c0e6655841ee6de81d961bc1e17ce666ce`

**S26. [pruebas/T185/estudio/lm-hac/analisis_asociaciones.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/lm-hac/analisis_asociaciones.json)**
SHA256: `aee26a3a94920acbe378f7d88ebccfe8fdd85a0219810386de7ead523d02e6cf`

**S27. [pruebas/T185/estudio/lm-hac/matriz_analisis.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/lm-hac/matriz_analisis.json)**
SHA256: `32096360d3f1a38570bc7ae368f83088e2c97a7c83c3a0b10e225053a7032c53`

**S28. [pruebas/T185/estudio/lm-t/analisis_asociaciones.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/lm-t/analisis_asociaciones.json)**
SHA256: `64451409db5ac74bb880b9744fd473012671a67ad3b928414623de7466c4de79`

**S29. [pruebas/T185/estudio/lm-t/matriz_analisis.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/lm-t/matriz_analisis.json)**
SHA256: `32096360d3f1a38570bc7ae368f83088e2c97a7c83c3a0b10e225053a7032c53`

**S30. [pruebas/T185/estudio/ridge/ridge.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/ridge/ridge.json)**
SHA256: `5aaf1fb302aa8fd4b8752ecfd11562157f495d66df88dc3628368cb9bfad71d8`

**S31. [pruebas/T185/estudio/evaluar-mediciones/evaluacion_mediciones.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/evaluar-mediciones/evaluacion_mediciones.json)**
SHA256: `484561e3440749f7bad22b7a1c2931f05e2b116637c42e5e2bcf916b40a138db`

**S32. [pruebas/T185/estudio/configuraciones/asociaciones-hac.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/configuraciones/asociaciones-hac.json)**
SHA256: `6da86c9f08bb177b94593bef87eb2147f98391d006905529c6d080d910948150`

**S33. [pruebas/T185/estudio/configuraciones/asociaciones-principal.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/configuraciones/asociaciones-principal.json)**
SHA256: `dd9a2e227d4bcf33714fa62da9bbdf938c22637ff400c24328be3fc2942d73cd`

**S34. [pruebas/T185/estudio/configuraciones/asociaciones-recorte.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/configuraciones/asociaciones-recorte.json)**
SHA256: `f397c42ae0c9b08a3bfd590119a344df95bc97ffb8d634ae053f30398d5a2afc`

**S35. [pruebas/T185/estudio/configuraciones/asociaciones-t.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/configuraciones/asociaciones-t.json)**
SHA256: `16755820faea59b9e2296df1361f17a67e3aff04c63a5b842dafa8bd08c10a65`

**S36. [pruebas/T185/estudio/configuraciones/panel.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/configuraciones/panel.json)**
SHA256: `57339af81e75d46175e8c690fdfeaff87ebdd7e652a15c12c0abbb1c2132ea6d`

**S37. [pruebas/T185/estudio/configuraciones/ridge.json](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/configuraciones/ridge.json)**
SHA256: `59cd1f13a9fbdc29fa1927d88f68672c96c38765f6bb3883d82816315efcd41b`

**S38. [pruebas/T185/estudio/lm/diccionario.duckdb](C:/Users/hugoo/Desktop/TFM/pruebas/T185/estudio/lm/diccionario.duckdb)**
SHA256: `25b62e4547bef1e7f141250551b9a9c75e830673bf410d9908aa462eb785ca13`

Nota de alcance: se reúnen aquí todas las cifras agregadas de los resultados producidos, sus configuraciones y los diagnósticos relevantes. La evidencia de nivel fila se preserva enlazada en lugar de volcar millones de registros al documento. No se añaden nuevos modelos, datos, contrastes, inferencias causales ni atribuciones de validación humana.

