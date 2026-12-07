# Documento maestro del TFM

Fecha de apertura: 9 de noviembre de 2026. Registro asociado: `DIARIO_IA.md`.

### Estado vigente de entrega (T203, 7 de diciembre de 2026)

T198 finalizó el estudio computacional y T199 consolidó ocho análisis, 24 contrastes y Ridge. T200 publicó el diario, el maestro, el software, los resultados y las evidencias en el repositorio privado `hugoonaindia/TFM` (`fe748d1`). El manifiesto permite verificar 37 fuentes publicadas e identifica la base local S38. Persisten 726.109 titulares LM sin puntuación y sin causa establecida, cobertura de noticias desconocida y revisión humana pendiente. Véanse 15.26.69–70, [README.md](README.md) y [evidencias/LEEME.md](evidencias/LEEME.md).

T201 consolidó la carpeta local en `D:\proyectos\TFM`, con una unión de compatibilidad desde el Escritorio para las rutas históricas. Verificó por SHA256 los archivos trasladados y preservó variantes en `pruebas/T201`. Véase 15.26.71.

T202 revisó el software y la documentación técnica frente a la guía de la UNIR. Se verificaron las suites `contratos`, `medicion`, `ciencia` y `ridge`, las 37 fuentes publicadas y las 24 filas de contrastes. Se conserva el código de la ejecución definitiva y su procedencia. La memoria académica quedó pendiente de corrección por el estudiante. Véanse §11.1 y [diario T202](DIARIO_IA.md#t202---revisión-del-software-y-de-la-trazabilidad-frente-a-la-rúbrica).

T203 limpió la publicación en GitHub: retiró `AGENTS.md` del repositorio, conservándolo como instrucción local e ignorada; eliminó seis logs vacíos y la rama remota `revisor-pro/work`; y sincronizó `main` en `d7a57ac` con las correcciones de autoría individual. Sin cambios científicos, de datos, código ni especificaciones. Véase [diario T203](DIARIO_IA.md#t203---limpieza-de-la-publicación-en-github).

### Antecedente de población (T168–T177, 26 de noviembre de 2026)

T177 resolvió las 53 pendientes documentales de T175 conforme a la opción A de T176. El prevalidador de las primeras 61 registra 52 documentaciones de inclusión, nueve descartes documentales y cero pendientes. El cierre completo revisó 60 candidatas, excluyó diez —incluida JWN por indisponibilidad de serie en Yahoo— y congeló 50 con corte en LLY. Se verificaron el manifiesto, las huellas y 131.478 precios con 2.578 sesiones comunes por cada acción y SPY. Entra BKR tras reconciliar BHI/BHGE/BKR; DUK sigue elegible fuera del corte. Los dictámenes de continuidad explicitan sus inferencias documentales y no constituyen certificación externa diaria ni revisión humana independiente. T173/T175 se conservan; el estudio científico definitivo sigue pendiente. Véanse 15.26.47 y `maestro §16.17`.

T176 preespecificó el criterio de cierre: resolver cada pendiente por orden de rango como elegible o descarte documentado, conservando 50 empresas y la política `archived_passages_v1`. Se añadió la guía de expedientes y el prevalidador `verificar-expedientes`, que no sustituye al cierre con cobertura XNYS. También se dejaron en verde las comprobaciones locales disponibles: 13 suites y matriz 49/58 con 9 parciales. La población definitiva sigue bloqueada y sin análisis. Véanse 15.26.45–46.

T175 implementa controles de originales históricos y corrige protección tras traslado, cobertura SPY y muestra común D10. El cierre documental real sigue bloqueado y su investigación/integración está incompleta; los originales y avances están guardados. No hay análisis definitivo. Véase 15.26.44.

T174 revisó código, matemáticas y evidencia archivada. El cierre T173 se conserva como artefacto de selección técnica, pero su acreditación histórica requiere completarse: varias fichas generadas por el preparador y snapshots SEC actuales no sustituyen los originales históricos citados. Se reprodujeron la pérdida de protección de inmutabilidad al trasladar la raíz, rutas congeladas no resolubles desde D:, la falta de muestra común entre métodos en D10 y un control insuficiente de cobertura SPY. Los 131.478 precios sí son reproducibles desde sus 51 originales. Sin cambios de producción ni análisis definitivo. Véanse 15.26.43 y `maestro §16.14`.

T168 y T170 completaron y verificaron la preparación del FNSPID completo hasta la clasificación 2010–2019. La revisión DuckDB aislada contiene 13.042.040 noticias y 3.752.275 vínculos empresariales. La clasificación incluye 7.037 identificadores de empresa. T169 verificó series de precios reutilizables. T171 y T172 implementaron el selector de población y la validación del cierre. T173 congeló 50 empresas tras revisar los primeros 61 puestos y guardó las 2.578 sesiones por acción más SPY. El análisis definitivo sigue pendiente. Véanse 15.26.37–42.

### Última validación del piloto (T167, 24 de noviembre de 2026)

T088 auditó el FNSPID completo. T154 aprobó el protocolo de T144 para 50 empresas en 2010–2019, con FinBERT como método principal, LM como robustez, SPY descriptivo y referencia humana opcional. T156 y T157 ejecutaron análisis exploratorios de la muestra de 20.000 registros. T163 fijó el contraste principal D10 con efectos de empresa absorbidos y las sensibilidades. T167 corrige los hallazgos de T166 sobre HAC, trazabilidad del bloqueo PSD, publicación, importación, panel, Ridge e interfaz. Los tres horizontes del piloto FinBERT siguen sin rechazar simetría con el HAC corregido y las predicciones Ridge a una sesión son idénticas a las archivadas. Siguen pendientes la población definitiva con insumos congelados y el recorrido a escala. Véanse 15.26.35–36 y `maestro §16.13`.

### Resumen histórico (T098, 16 de noviembre de 2026)

| Aspecto | Estado y referencia |
|---|---|
| Investigación | Sin resultados empíricos; hipótesis y decisiones pendientes no equivalen a hallazgos |
| Arquitectura decidida por el usuario | Dos archivos: `backend.py` y `frontend.py`; ejecución local y CustomTkinter (T011) |
| Flujo decidido por el usuario | Descargar y conservar original → auditar todos los registros → seleccionar tratamientos en el frontend → depurar → cargar datos validados en DuckDB (T012–T015) |
| Plazo y alcance | Plan relativo de 30 días; frontend acotado, Ridge condicionado al panel validado al día 14; dedicación y fecha de inicio pendientes (15.13) |
| Guía de implementación | Contratos y tareas P01–P12 en 15.14–15.25; decisiones científicas D01–D11 resueltas antes de su etapa, según avance el código (T018) |
| Implementación | Auditoría FNSPID completa T088 sobre 13.057.514 registros, con cero rechazos; el borrador de tratamientos tiene cuatro decisiones sin confirmar. Catálogo operativo, mitigación de empresa con Qwen, botón de normalización (T092–T096) y carga inicial a DuckDB (P06, T100) implementados; pipeline completo probado de extremo a extremo con una muestra técnica real de 20.000 registros (T107). La carga real espera el plan confirmado; pendientes la revisión de incidencias, el plan y los análisis del estudio |
| Ejecuciones de auditoría | T088 en `output/runs/T088-fnspid-completo/` (conservada). La reauditoría redundante `ff71642ad1af493c9cc7821301de684a` y la T075 incompleta se eliminaron el 16 de noviembre de 2026 con confirmación expresa del usuario; `output/runs/` pasa de ~107 GB a ~37 GB |
| Verificación interna | Suites `contratos`, `auditoria`, `fuente`, `tratamientos` y `duckdb` superadas (T100); `integracion` pendiente como tarea P12 |
| Manifiestos y entorno | Las ejecuciones consignan `git_commit` y `git_dirty` desde T098. T088 se ejecutó con Python 3.11.9; el entorno local tiene uv 0.11.32 (referencia decidida en T010: 0.13.7 y Python 3.14.7) |
| Fuente complementaria explorada | Yahoo Finance 2017–2023: siete CSV derivados en `datos/`, 70.974 filas y esquema común de 169 columnas; listas y objetos anidados serializados como JSON y 30.726 no finitos convertidos a NULL. Exploración preliminar, no auditoría; la ficha afirma 51.272, cifra que coincide con filas de un solo ticker, pendiente aclarar. Procedencia y huellas de los XZ en `datos/procedencia.json` (T074) |
| Organización de datos | Los ocho CSV actuales (FNSPID y Yahoo) están directamente en `datos/`; no quedan copias XZ ni carpetas de datos anidadas. `datos/procedencia.json` y el informe preliminar conservan la trazabilidad mínima. La carpeta `trabajo/` se eliminó; operaciones futuras usan `output/` (T074) |
| Selección de CSV | «Seleccionar CSV…» abre directamente el diálogo de archivos en `datos/`; la GUI se verificó con FNSPID y cancelar conserva la selección y configuración (T073–T074). Otros archivos quedan como muestra por defecto, con alcance ajustable |
| Identidad empresarial | Evaluar el papel del titular con o sin ticker original. Tras validar la identidad, traducirla con el catálogo histórico. La auditoría ofrece la incidencia global (T087) |
| Relación empresa–titular | Catálogo histórico para casos claros y Qwen3-1.7B local con llama.cpp para referencias dudosas. Mitigación global de auditoría con vista de impacto (T077) |
| Medición y análisis pendientes | Muestra y periodo, calendario, ajustes de precios, agregación de sentimiento, validación humana, inferencia y particiones (5–9 y 15.11–15.12) |

Lectura del documento: los apartados de estado vigente y las decisiones posteriores prevalecen sobre propuestas históricas expresamente sustituidas. Se conserva el historial para trazabilidad. Esta revisión corrige incoherencias documentales; no elige nuevas reglas científicas ni atribuye al usuario las propuestas de la IA.

## 1 Propósito y pregunta principal

Título provisional: **Sentimiento de titulares financieros y asimetría de los rendimientos posteriores a 1 y 20 sesiones**.

¿Presentan el sentimiento negativo y positivo de los titulares financieros asociaciones de distinta magnitud con los rendimientos posteriores a 1 y 20 sesiones bursátiles?

Se estudia asociación posterior, no causalidad ni reacción total a la publicación. La ventana comienza en la apertura de la sesión de entrada, determinada por la regla de disponibilidad de D05. Queda fuera cualquier movimiento de precios anterior a esa apertura. Una asociación pequeña puede ser compatible con información ya incorporada al precio antes de esa apertura.

El interés principal es psicológico y de finanzas conductuales: comprobar si resumir el sentimiento en una media oculta diferencias entre polaridades. No se mide directamente un mecanismo psicológico individual. La comparación tecnológica es secundaria. Ajuste aceptado el 12 de noviembre de 2026 (T017).

## 2 Alcance vigente aceptado

- Máster de inteligencia artificial aplicada a las ciencias sociales.
- Caso de estudio: titulares financieros en inglés y rendimientos bursátiles diarios.
- Horizontes: 1 y 20 sesiones bursátiles, no días naturales.
- Sistemas: diccionario financiero de Loughran y McDonald y ProsusAI FinBERT; método principal por fijar antes de observar asociaciones bursátiles, el otro como robustez (T017).
- Entrega de un mes: análisis principal y frontend acotado; Ridge condicionado al plazo y funciones avanzadas aplazadas según 15.13. El calendario depende de recursos y datos aún por verificar (T017).
- FNSPID como fuente inicial, pendiente de auditoría y validación de uso.
- Unas diez empresas y varios años comunes como muestra provisional, pendiente de comprobar cobertura. No es una selección final.
- Memoria final de hasta 30 páginas. El último borrador Word tenía cuatro páginas y fue eliminado en T011; no hay un borrador Word vigente.
- Sin LLM generativo como método empírico de sentimiento, sin bot, backtest, optimización de carteras, comparación por sectores ni catálogo extenso de algoritmos. Esto no implica ausencia de IA generativa de apoyo a la elaboración: el diario registra exclusivamente el trabajo técnico futuro y no constituye una relación completa del uso de IA.

Base de decisiones: alcance acordado con el usuario y consolidado en este maestro; el borrador eliminado se conserva únicamente como antecedente en Git. Las conversaciones previas no se incorporan al diario técnico.

## 3 Marco psicológico y límites

El sesgo de negatividad motiva examinar si la asociación negativa es mayor que la positiva. La continuación y reversión son patrones a distinguir, no prueba automática de atención limitada o sobrerreacción.

No se mide directamente miedo, emoción, exposición individual ni decisiones personales. No se inferirá aversión a las pérdidas a partir de rendimientos. Diferencias económicas entre acontecimientos, noticias nuevas y factores omitidos pueden explicar la asimetría.

## 4 Hipótesis y resultados a comunicar

H1: para incrementos comparables y definidos previamente de los indicadores positivo y negativo, la asociación negativa tiene mayor magnitud que la positiva a una sesión, bajo los signos esperados.

H2: existe asimetría entre polaridades en su asociación con el rendimiento acumulado a veinte sesiones. No implica que la asociación continúe activa durante veinte sesiones ni que su magnitud sea igual a la de la primera sesión.

El tramo entre cierres de las sesiones 1 y 20 es un análisis complementario de continuación o reversión. Un movimiento del primer día puede permanecer en el acumulado aunque no haya movimiento posterior. No se estima la duración exacta del efecto ni se atribuye toda la trayectoria a la noticia inicial: pueden aparecer nuevas noticias dentro de la ventana.

Se comunicarán estimaciones, intervalos y resultados nulos o inciertos. No rechazar la simetría no demuestra equivalencia entre polaridades. Las dos hipótesis principales, el análisis complementario y su tratamiento de multiplicidad se fijarán antes de resultados (T017).

## 5 Especificaciones de datos

Unidad de observación vigente (T017): empresa por sesión de entrada. Se agrupan las noticias que comparten la misma apertura según una regla de disponibilidad fijada previamente; se conservan sus fechas originales y vínculos. Cada sistema produce su versión de medición sobre las mismas unidades, sin tratar ambas versiones como observaciones independientes adicionales. Campos mínimos previstos:

| Grupo | Campos o requisitos |
|---|---|
| Noticias | Identificador o hash, titular, fuente si existe, fecha original, ticker, precisión temporal y procedencia |
| Precios | Ticker, sesión, apertura, cierre, volumen, tratamiento de ajustes y operaciones corporativas |
| Mercado | Referencia de mercado y rendimientos sobre las mismas ventanas |
| Sentimiento | Sistema y versión, polaridad, puntuaciones originales, intensidades positiva y negativa |
| Auditoría | Duplicados, texto ausente, asignación a empresa, huecos, reglas de exclusión |

Los nombres concretos de columnas se decidirán al inspeccionar los archivos. No se han descargado datasets completos ni realizado la auditoría sistemática. T010 registró inspección documental, vista previa web y muestras parciales por HTTP Range, con contenido ausente y horas 00:00:00. Sus productos locales se perdieron con el reinicio T011. No se conoce la frecuencia de estos problemas en el conjunto completo.

Criterios pendientes: diez valores concretos, periodo común, calendario, referencia de mercado, origen final de precios y política de ajustes de apertura y cierre. Seleccionar por disponibilidad antes de evaluar rentabilidad. Validar licencia y reglas de conservación y difusión.

## 6 Alineación temporal

Si solo se conoce el día, las noticias de t se consideran disponibles al terminar la jornada. Para fechas sin hora, la entrada de referencia es la primera apertura posterior al final del día calendario según la zona aprobada. Para instantes conocidos, D05 debe fijar la relación entre disponibilidad, corte y apertura antes de asignar sesiones. Finales de la ventana: cierre de la sesión 1 y cierre de la 20. El tramo de continuidad va del cierre de la 1 al de la 20.

Quedan fuera la reacción anterior a la apertura asignada y cualquier salto nocturno previo a esa apertura. No describir este resultado como reacción total o inmediata. Usar rendimientos y ventanas idénticas para la referencia del mercado. Definir tratamiento de festivos, fines de semana y jornadas sin noticias antes de ejecutar.

Ajuste T017: agregar las noticias de distintas fechas que correspondan a la misma apertura en una única observación empresa–sesión de entrada. Evitar duplicar el rendimiento del lunes por separar sábado y domingo. La regla exacta de disponibilidad, zona horaria y calendario debe cerrarse antes de asignar sesiones definitivas (T018 y T025). No se asignará una hora precisa a una fecha ambigua.

Aclaración matemática y temporal T019: aplicar las definiciones, signos y condiciones de 15.26, en particular la disponibilidad de fechas sin hora y la comparación de horizontes sobre claves comunes.

Decisión del usuario (T110, 16 de noviembre de 2026): una hora 00:00:00 con zona reconocida se interpreta como fin de la jornada del día anterior. La noticia con marca «D 00:00:00 UTC» pertenece al día civil anterior (D−1) y queda disponible al terminar esa jornada, sin reabrir esta interpretación. La opción de tratamiento que materializa esta regla es «Asignar tras el fin del día» (use_documented_day_end); su asignación a la primera apertura posterior exige el calendario de D05, por lo que mientras no exista calendario estas filas siguen pendientes de cruce temporal en la cadena actual. El índice conserva la marca literal del original y la reatribución del día civil se aplica en la resolución temporal, no en la auditoría.

Antes del panel definitivo se decidirá si la población analítica comprende solo sesiones con noticias o todas las sesiones elegibles. Mantener una rejilla de cobertura para distinguir ausencia de noticias, falta de cobertura y fallo de puntuación; nunca rellenar todos esos casos con cero. Esta elección sigue pendiente y no se resolverá observando rendimientos.

## 7 Medición del sentimiento

Ambos sistemas procesarán exactamente la misma muestra analítica. Se definirán dos indicadores agregados por empresa–sesión y método, positivo y negativo, conservando puntuaciones nativas, neutralidad y número de noticias. Las probabilidades de clase de FinBERT no son una escala de gravedad económica ni de intensidad emocional; los recuentos del diccionario tampoco son directamente equivalentes a esas probabilidades.

Decisión T017: fijar un método principal con justificación previa antes de observar asociaciones bursátiles y usar el otro como comprobación de robustez. La anotación humana evaluará errores y límites de ambos; no se usará para elegir un ganador y presentar su puntuación como una evaluación independiente. La identidad del método principal queda pendiente antes de agregación/análisis (T018); no se ha aprobado automáticamente FinBERT ni el diccionario. Una medición inadecuada exige revisar la viabilidad, no sustituir el método después de ver rendimientos para obtener significación.

Definir fórmulas, denominadores, tratamiento de neutralidad, negación, agregación y cambios comparables dentro de cada método antes del análisis. No comparar coeficientes brutos entre métodos. Estandarizar cada polaridad por separado cambia la interpretación del contraste; cualquier transformación debe justificarse y conservar el significado de los incrementos comparados. No se aprueban fórmulas o escalas por defecto.

Validación acotada prevista: unos 150 titulares, dos evaluadores sin acceso a precios posteriores ni predicciones, instrucciones referidas a la empresa, acuerdo y adjudicación separada. Confirmar disponibilidad del segundo evaluador al preparar la anotación; conviene hacerlo temprano por el plazo (T018). Usar una pequeña prueba de comprensión del protocolo separada de la evaluación final. Fijar muestreo y comprobar representación por clase, fuente y periodo, informando tamaños efectivos y límites de precisión; 150 titulares no garantizan precisión suficiente en cada subgrupo. Métricas: macro F1 y matriz de errores, junto al acuerdo entre evaluadores.

Fijar una regla para titulares con varias empresas y consecuencias distintas. Las anotaciones de evaluación no servirán para ajustar reglas y después atribuirles desempeño independiente. La dirección futura del precio nunca etiqueta el sentimiento.

Pendientes a resolver antes de la etapa consumidora (T018): versión de diccionario y checkpoint, método principal, fórmulas, reglas de negación y agregación, tratamiento de varias empresas, muestreo y disponibilidad de evaluadores. Si alguno impide una medición válida, se revisará el alcance antes de ejecutar resultados.

## 8 Análisis estadístico principal

Una especificación de regresión de panel, aplicada a las ventanas indicadas. Intensidades positiva y negativa separadas, efectos de empresa, control de mercado en la ventana y controles previos de rendimiento, volatilidad y volumen de noticias. Definir estimador e inferencia antes de examinar resultados.

La intensidad negativa se codificará no negativa. Bajo los signos esperados, la simetría se contrasta mediante la suma de los coeficientes positivo y negativo. No inferir diferencia porque uno sea significativo y el otro no. Examinar dependencia temporal, entre empresas y por ventanas solapadas. Fijar pruebas principales y tratamiento de multiplicidad.

Robustez acotada: repetir excluyendo titulares que narran subidas o caídas ya ocurridas, con criterio previo. Mantener verificaciones de integridad y tiempo sin convertirlas en nuevas hipótesis.

Ajuste T017: una especificación principal y un procedimiento de inferencia justificado, con pocas comprobaciones complementarias predefinidas. Elegir estimador, controles, inferencia y multiplicidad antes de su etapa consumidora a partir de la cobertura (T018), sin seleccionar por significación. Considerar dependencia temporal, acontecimientos comunes y solapamiento de ventanas; muchas filas no equivalen a observaciones independientes y unos diez grupos no garantizan errores agrupados fiables. Solicitar contraste del tutor si hace falta. No se fija un estimador definitivo sin conocer el panel.

Aclaración T019: 15.26.2 explicita signo, incrementos, covarianza y transformación de escalas; 15.26.3 previene colinealidad de probabilidades y conteos. Son condiciones de implementación, no elección automática de estimador.

El contraste de suma de coeficientes solo representa la simetría buscada cuando sus incrementos y escalas son comparables bajo la definición adoptada. Si se comparan incrementos distintos, formular explícitamente el contraste ponderado correspondiente. Informar efectos e incertidumbre; una ausencia de significación no prueba ausencia de asociación ni equivalencia.

## 9 Predicción secundaria

**Componente condicionado al plazo (T017).** Ridge se ejecutará únicamente si el panel validado está disponible al finalizar el día 14 y puede completarse sin perjudicar el análisis principal, la validación humana ni la memoria. Si falta ese panel, se aplaza fuera de la entrega de un mes; no se rebajan los controles científicos para conservarlo. No se decide incluirlo según sus resultados.

Un único tipo de modelo: Ridge. Tres variantes: referencia sin texto, referencia más diccionario y referencia más FinBERT. Mismas observaciones y controles conocidos al inicio de la ventana. Prohibido usar el rendimiento futuro del mercado como predictor.

Evaluación cronológica por fechas completas, entrenamiento, validación y prueba, sin etiquetas que crucen fronteras. Transformaciones ajustadas con entrenamiento. Medida principal: mejora del MAE respecto a la referencia dentro de cada horizonte; no comparar errores brutos entre 1 y 20 sesiones para declarar mejor plazo. Este componente es secundario y no incluye estrategia de inversión.

## 10 Transferencia social

Aplicaciones potenciales: mensajes de riesgo en salud, comunicación pública de crisis y reputación o experiencia de usuario. Lo transferible es separar polaridades y duración, validar la medida y evaluar respuestas observables. No trasladar tamaños de asociación, plazos o sistema ganador sin datos propios. Un experimento con personas queda como investigación futura.

## 11 Estructura prevista de la memoria

| Apartado | Páginas orientativas |
|---|---:|
| Portada índice resumen de hasta 150 palabras | 2 |
| Contexto problema marco psicológico | 5 |
| Objetivos hipótesis | 2 |
| Datos metodología | 7 |
| Resultados | 6 |
| Discusión transferencia conclusiones | 4 |
| Referencias | 2 |
| Anexo breve y declaración de IA | 2 |
| Total | 30 |

El 6 de diciembre de 2026, el estudiante confirmó que realiza este TFM de forma individual y que tomó las decisiones del trabajo. La guía local de la UNIR describe en la pág. 3 la modalidad grupal de 3–5 personas. La memoria debe cumplir los requisitos de originalidad, referencias APA o IEEE, letra de 12 puntos e interlineado 1,5. Su anexo debe declarar las herramientas de IA utilizadas, su finalidad y su alcance.

### 11.1 Criterios de la rúbrica y evidencia disponible

Fuente: Universidad Internacional de La Rioja, *Guía para la elaboración del Trabajo Fin de Estudios* (2026), copia local en `Documentacion_teorica/`, págs. 5 y 7–11.

| Criterio | Evidencia y comprobación |
| --- | --- |
| Estructura (20 %, págs. 7–8) | La versión para depósito requiere Word o PDF, un máximo de 30 páginas según el cómputo de la guía, cuerpo de 12 puntos e interlineado 1,5, resumen ejecutivo de hasta 150 palabras y referencias APA o IEEE. Estos controles se aplican al manuscrito definitivo. |
| Contenido (50 %, pág. 9) | Las secciones 1–10 y 15 documentan el problema, los objetivos y el desarrollo. La memoria debe justificar su relación con las competencias y asignaturas del máster. |
| Desarrollo y calidad global (30 %, pág. 10) | El maestro, el software y las configuraciones registran las decisiones y el recorrido empírico. El [informe técnico de resultados](RESULTADOS_TFM.md) y las [evidencias](evidencias/LEEME.md) sustentan las cifras y los límites. El estudiante debe explicar las decisiones que tomó, interpretar los resultados y justificar el valor aportado. |
| IA generativa (pág. 11) | La guía prevé 0 puntos de penalización para el uso ausente o correctamente declarado y limitado a apoyo. El anexo de la memoria debe indicar herramienta, finalidad y alcance concreto. El [diario técnico](DIARIO_IA.md) aporta los prompts disponibles, decisiones y verificaciones sobre el uso de Codex en software y trabajo técnico. Qwen se documenta como parte de la identificación empresarial y FinBERT como clasificador de sentimiento. La autoría, la interpretación y las conclusiones de la memoria corresponden al estudiante. |

El resultado del contraste de asimetría y las mejoras descriptivas de Ridge se presentan con las limitaciones de la ejecución. La cobertura de noticias sigue siendo desconocida, 726.109 titulares LM continúan sin puntuación y sin causa establecida y falta una referencia humana independiente. El anexo de IA y la originalidad de la memoria se comprobarán sobre la versión que valide el estudiante.

## 12 Estado técnico y archivos

El estado actual figura al inicio del maestro. Los siguientes registros describen etapas históricas del desarrollo.

Antecedente T100 (16 de noviembre de 2026): el pipeline previo a DuckDB está implementado y verificado con la auditoría completa T088: auditoría con mitigación de empresa (catálogo `datos/catalogo_empresas.json` 2026-11-16.2 y Qwen3-1.7B local), borrador de tratamientos con cuatro decisiones pendientes de confirmar, botón de normalización y **carga inicial a DuckDB (P06) implementada** con escritor único, revisión inmutable y esquema v1 de 15.20, verificada con base sintética en la suite `duckdb`; la carga real de T088 espera el plan confirmado. Las suites internas `contratos`, `auditoria`, `fuente`, `tratamientos` y `duckdb` pasan; `integracion` sigue pendiente (P12). Los manifiestos registran `git_commit` y `git_dirty` desde T098. El trabajo T041–T100 quedó versionado en Git; `output/runs/` conserva T088 y los pilotos, tras eliminar con confirmación expresa del usuario la reauditoría redundante `ff71642ad1af493c9cc7821301de684a` y la T075 incompleta (de ~107 GB a ~37 GB). Modelos de sentimiento, validación humana y análisis siguen pendientes.

Estado T042: la interfaz añade simulación de impacto del borrador de tratamientos sobre el índice auditado.

Estado T041: interfaz de auditoría operativa sobre CSV y ejecuciones locales. El recorrido completo de FNSPID sigue pendiente.

Antecedente T040 (13 de noviembre de 2026): existen backend.py y frontend.py. Se conserva localmente el original All_external.csv de FNSPID (5.731.397.037 bytes; revisión y SHA256 en 15.17). P03 se ha ampliado y probado con 100.000 registros reales iniciales, expresamente como muestra técnica no aleatoria. No se ha recorrido el CSV original completo; no hay depuración, base DuckDB ni resultados del estudio. Los estados anteriores de esta sección se conservan como historial.

| Elemento | Estado real |
|---|---|
| Definición y borrador Word | Definición vigente; el borrador Word se eliminó deliberadamente en el reinicio (T011) y queda en el historial de Git (`ad672f1`); nueva redacción pendiente de decisión |
| Datos FNSPID | Acceso verificado (público, sin gated). Sin auditoría completa: solo muestras parciales por HTTP Range (T010). Licencia: sin identificador formal en la tarjeta; el README de GitHub declara liberado el uso de investigación; confirmación pendiente. Ficheros: nasdaq_exteral_data.csv (23,23 GB), All_external.csv (5,73 GB), full_history.zip (589,5 MB). |
| Modelos de sentimiento | No ejecutados |
| Muestra manual | No etiquetada |
| Regresiones y predicción | No implementadas ni evaluadas |
| Resultados o rentabilidad | No existen resultados empíricos |
| Entorno empírico y dependencias | Versiones decididas en T010 (uv 0.13.7, Python 3.14.7, torch 2.11.0+cu128 con CUDA verificada en RTX 5070 Ti; pytest y ruff superados entonces). Tras el reinicio (T011) no hay instalación persistente: las dependencias se declararán inline (PEP 723) en los dos archivos y `uv` las resolverá al ejecutar; el soporte `pyproject.toml`/`uv.lock` queda sustituido. FinBERT y el diccionario siguen sin ejecutarse. |
| Estructura de software | Reiniciada desde cero por decisión del usuario (T011): el esqueleto T009 y su entorno se eliminaron deliberadamente (historial en `ad672f1`). Arquitectura decidida: solo dos archivos en `software/` — `backend.py` y `frontend.py` (CustomTkinter) — con la documentación aparte en la raíz y sin más archivos de código (sección 15). P01 y P02 en desarrollo (T027–T032). |

Archivos:

- `output/documentos/Borrador_modelos_noticias_y_bolsa.docx`: eliminado deliberadamente en T011; recuperable del historial de Git (`ad672f1`) si se pide. La definición del estudio permanece en este maestro; una nueva redacción del borrador queda pendiente de decisión.
- `AGENTS.md`: instrucciones de mantenimiento.
- `ESPECIFICACIONES_TECNICAS.json`: especificación técnica separada y estructurada, creada en T006. Contiene los requisitos confirmados, el stack propuesto y sus versiones pendientes, las veintiséis subsecciones de la sección 15 y las hipótesis y restricciones técnicas y metodológicas de las secciones 4–9. No es una configuración ejecutable ni un JSON Schema. El maestro conserva su función de fuente principal; mantener ambos archivos coherentes en cada cambio técnico y registrar discrepancias y correcciones en el diario. La versión vigente se registra en el propio JSON; no es una versión de software implementado.
- `DIARIO_IA.md`: registro de futuras peticiones de desarrollo de software y trabajo técnico, sin historial retrospectivo.
- `Documentacion_teorica/Revision_articulos_noticias_negativas_y_bolsa_ES.docx`: documento de apoyo bibliográfico.
- `tmp/`: eliminado deliberadamente en T011. Los scripts de autoría documental que contenía se conservan solo en el historial de Git (`ad672f1`); eran herramientas de redacción de documentos, no implementación del análisis empírico.
- `software/`: carpeta del software empírico, vacía tras el reinicio decidido en T011. Arquitectura vigente: solo dos archivos de código, `backend.py` y `frontend.py`, pendientes de crear; nada más (sin `scripts/`, `notebooks/`, `pyproject.toml`, `uv.lock` ni `README.md`). El esqueleto anterior (T009) y su entorno (T010) se eliminaron deliberadamente y quedan en el historial de Git (`ad672f1`).

Los scripts históricos de `tmp/` (ya eliminados; accesibles solo vía historial de Git) pueden generar enfoques ya superados; no ejecutarlos sin comprobar este maestro. `tmp/reduced_draft.py` generó el último borrador, usando formato de `tmp/create_draft.py`. La revisión visual se hizo exportando con Word y examinando páginas PNG; los PDF y PNG de `tmp/docx_qa/` eran intermediarios.

Tecnologías del entorno, decididas en T010: Python 3.14.7, pandas y PyArrow, Transformers 5.22.2 y PyTorch 2.11.0+cu128 (CUDA verificada en RTX 5070 Ti), scikit-learn para Ridge, linearmodels y statsmodels como candidatos de panel, Matplotlib/seaborn, pytest y Ruff, Git en la raíz, y CustomTkinter para el frontend (T011). Ejecución con `uv` (0.13.7) mediante dependencias inline (PEP 723) en los dos archivos; sin `pyproject.toml` ni `uv.lock` (T011). Los modelos de sentimiento y el análisis siguen sin ejecutarse. No confundir el entorno de autoría documental con el empírico.

Las entradas T001 y T002 siguientes conservan antecedentes; para ejecución prevalece T003 (todo local) y para diseño técnico, la sección 15 revisada. La arquitectura de dos archivos backend/frontend sin scripts ni notebooks (T011) sustituye el requisito de scripts y notebooks de T002.

### Propuesta histórica · T001 · 9 de noviembre de 2026

El usuario solicita elegir conjuntamente el stack y el procedimiento de desarrollo y registrarlos en el diario técnico. Propuesta de la IA, todavía no aceptada: Python y uv; pandas/PyArrow con Parquet; Transformers/PyTorch para FinBERT; scikit-learn para Ridge; linearmodels/statsmodels como candidatos para panel y contrastes; Matplotlib/seaborn; pytest y Git. Scripts reproducibles y notebooks exploratorios. La biblioteca estadística no determina por sí sola una inferencia válida: estimador y dependencia temporal y entre empresas siguen pendientes de diseño.

Se discutirán ejecución local, híbrida local/nube o principalmente en notebooks en la nube según recursos y preferencias. Secuencia propuesta: acordar entorno; auditar datos y licencia; fijar muestra y alineación temporal; preparar datos y sentimiento; validar lingüísticamente; cerrar inferencia y particiones; ejecutar y exportar resultados. Las versiones se fijarán al preparar el entorno. No se ha instalado ni implementado este stack; el alcance empírico permanece vigente. Seguimiento: T001 en `DIARIO_IA.md`.

### Antecedente histórico de preferencias · T002 · 9 de noviembre de 2026

El usuario confirma trabajo local, scripts para ejecutar y notebooks para explorar y explicar; solicita modularidad y especial atención a la explicabilidad. También plantea Colab como alternativa por valorar, sin decidir una migración. Recomendación de la IA pendiente de aceptación: VS Code y Jupyter localmente, con Colab opcional para FinBERT si las mediciones de rendimiento justifican usarlo. No se ha inspeccionado hardware ni probado rendimiento.

Estructura propuesta, aún no creada: `src/tfm/` para módulos de datos, validación, calendario, sentimiento, variables, análisis y gráficos; `scripts/` para etapas ejecutables; `notebooks/` para exploración y explicación; `configs/`, `tests/`, `data/` y `output/`. Scripts y notebooks compartirían la misma lógica importada. Cada módulo explicaría entradas, salidas, supuestos y ejemplos. Se conservarían motivos de exclusión, transformaciones y procedencia de resultados. Se distinguiría transparencia del diccionario de las limitaciones interpretativas de FinBERT: sus probabilidades no explican por sí solas su razonamiento interno. Se mantendría la distinción entre asociación y causalidad. Entorno, versiones y arquitectura final siguen pendientes de cierre; no hay implementación empírica.

### Decisión vigente de ejecución · T003 · 9 de noviembre de 2026

El usuario confirma ejecución íntegramente local y declara disponer de un PC potente. Esta decisión sustituye las alternativas local/nube y la recomendación de Colab opcional recogidas en T001 y T002: todo el procesamiento, incluido FinBERT, se realizará localmente. Se mantienen scripts para ejecutar, notebooks para explorar y explicar, modularidad y explicabilidad. VS Code y Jupyter siguen como herramientas propuestas. No se han inspeccionado componentes ni comprobado compatibilidad o rendimiento; las versiones, la aceleración por GPU y el diseño técnico final permanecen pendientes. No se ha instalado ni implementado el entorno empírico.

### Principios de arquitectura aceptados · T004 · 9 de noviembre de 2026

El usuario establece SOLID como requisito del diseño del software. Su aplicación propuesta es:

- Responsabilidad única: separar lectura, limpieza, alineación temporal, sentimiento, construcción de variables, análisis y presentación de resultados.
- Abierto/cerrado: permitir incorporar una implementación de sentimiento compatible sin modificar la lógica común de procesamiento. Esta capacidad arquitectónica no amplía los dos sistemas empíricos del estudio.
- Sustitución de Liskov: las implementaciones de un mismo contrato deben respetar entradas, salidas, condiciones y semántica documentadas. Una estructura común no implica que las puntuaciones del diccionario y FinBERT sean equivalentes; se conservarán sistema, versión y puntuaciones nativas.
- Segregación de interfaces: contratos pequeños por capacidad; la puntuación común y las explicaciones específicas de cada método se separarán, sin exigir capacidades que un método no ofrece.
- Inversión de dependencias: la lógica de procesamiento dependerá de contratos pequeños; los puntos de entrada de scripts y notebooks proporcionarán lectores, analizadores y destinos concretos. Las llamadas específicas de Transformers quedarán encapsuladas en su implementación.

Se propone usar funciones para transformaciones sencillas, composición y clases o Protocol solo donde aporten claridad. Evitar abstracciones anticipadas. Documentar entradas, salidas, supuestos y ejemplos sigue siendo obligatorio para la explicabilidad; SOLID no explica por sí mismo las decisiones internas de FinBERT. Principios aceptados, contratos concretos y diseño detallado todavía pendientes; no hay código empírico cuya conformidad se haya verificado. Registro: T004 en el diario.

**Estado T027.** Existen `software/backend.py` y `software/frontend.py`. El backend genera un manifiesto con diagnóstico y huella del artefacto. La apertura del frontend requiere resolver CustomTkinter 5.2.2 mediante uv. No hay datos descargados ni resultados empíricos.

## 13 Fuentes de referencia iniciales

- Guía aportada: `Documentacion_teorica/Guía para la elaboración Trabajo Fin de Estudios 2026.pdf` (raíz de `TFM/`; excluida de Git).
- FNSPID: https://arxiv.org/abs/2402.06698 y https://github.com/Zdong104/FNSPID_Financial_News_Dataset
- Datos: https://huggingface.co/datasets/Zihan1004/FNSPID
- Diccionario: https://sraf.nd.edu/loughranmcdonald-master-dictionary/
- FinBERT: https://arxiv.org/abs/1908.10063 y https://github.com/ProsusAI/finBERT
- Sesgo de negatividad: Baumeister et al. (2001), https://doi.org/10.1037/1089-2680.5.4.323
- Partición temporal: https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html

Ampliación documental del 29 de noviembre de 2026: `Documentacion_teorica/ESTADO_DE_LA_CUESTION_Y_BIBLIOGRAFIA.md` organiza la búsqueda en cuatro ejes (negatividad y creencias, asimetría por horizonte, medición del sentimiento e inferencia con panel) e incluye una tabla de referencias verificadas. Las incorporaciones más pertinentes son Soroka, Fournier y Nir (2019, PNAS, https://doi.org/10.1073/pnas.1908369116), Sias, Starks y Turtle (2023, JFE, https://doi.org/10.1016/j.jfineco.2023.01.003), la versión publicada de Heston y Sinha (2017, FAJ, https://doi.org/10.2469/faj.v73.n3.3), Lopez-Lira y Tang (JFE 2026, https://doi.org/10.1016/j.jfineco.2026.104335), FNSPID (KDD 2024, https://doi.org/10.1145/3637528.3671629) y la base de inferencia Newey–West, Driscoll–Kraay, Hoechle, Bauer y colaboradores, White, Hansen y Romano–Wolf. Se han verificado metadatos y resúmenes en fuentes primarias. El mismo 29 de noviembre se descargaron doce PDF de esas referencias, comprobados por firma, tamaño, SHA256 y lectura de la primera página y registrados en `Documentacion_teorica/Bibliografia/manifest.json`; siete referencias siguen pendientes por HTTP 403. La lectura académica completa de los PDF descargados está todavía pendiente. Esta ampliación no cambia hipótesis, decisiones preespecificadas ni resultados.

La lista es un punto de partida, no una revisión bibliográfica completa ni confirmación de que el estudiante haya leído y contrastado todas las fuentes.

## 14 Siguiente paso y control de cambios

Prioridad vigente (T018): resolver las decisiones D01–D11 al llegar a su etapa consumidora, antes de observar resultados que puedan condicionarlas; la tabla de 15.13 es orientativa y no exige cerrar toda la metodología la primera semana. Siguiente paso propuesto: crear los dos archivos del software según la arquitectura decidida (T011: `software/backend.py` y `software/frontend.py`, con dependencias inline PEP 723 ejecutables por `uv`, verificando el índice cu128 de PyTorch) y repetir la auditoría de acceso a FNSPID, antes de la auditoría sistemática (lectura por lotes de los CSV completos: cobertura, duplicados, calidad temporal y % de horas 00:00:00 en todo el conjunto), la elección del fichero de noticias principal y la descarga de `full_history.zip`. No ejecutar compras ni suscripciones sin una petición específica.

M001 · 9 de noviembre de 2026 · Apertura del maestro con el alcance acordado. Las decisiones provisionales permanecen pendientes.

M002 · 9 de noviembre de 2026 · Por petición del usuario, el diario se limita al desarrollo de software y trabajo técnico futuro. Se retiran las entradas retrospectivas y sus referencias internas. El maestro conserva las especificaciones vigentes.

M003 · 9 de noviembre de 2026 · T005: primera versión desarrollada de la especificación técnica en la sección 15. Se consolidan requisitos aceptados y propuestas técnicas; no se modifica el alcance empírico ni se afirma implementación. El siguiente paso técnico es revisar esta especificación y comprobar el entorno antes de fijar dependencias; la auditoría de datos sigue siendo el primer paso empírico.

M004 · 9 de noviembre de 2026 · T006: creación de `ESPECIFICACIONES_TECNICAS.json` como representación separada de la especificación vigente. Se conservan los estados de propuesta y pendiente; no cambia el alcance empírico ni se instala o implementa el stack.

M005 · 9 de noviembre de 2026 · T007: revisión documental y aclaraciones de contratos, tiempo, Ridge, inferencia y reproducibilidad. JSON actualizado a versión documental 0.1.1; incorpora también hipótesis de sección 4. No hay comprobación empírica ni aprobación automática de decisiones pendientes.

M006 · 9 de noviembre de 2026 · T008: cotejo documental; historial centralizado y propuestas históricas identificadas. JSON 0.1.2 sincronizado.

M007 · 10 de noviembre de 2026 · T009: creación, por decisión del usuario, de la subcarpeta `software/` como contenedor único del software, adaptando el árbol de 15.3 y creando el esqueleto (carpetas, `pyproject.toml`, `configs/estudio.toml`, `contratos.py` y prueba unitaria de juguete). Dependencias declaradas como propuesta sin instalar; sin entorno, datos ni resultados empíricos. JSON sincronizado a 0.1.3. El estado del árbol pasa de «especificación» a «esqueleto creado»; el resto del alcance permanece sin cambios.

M008 · 10 de noviembre de 2026 · T010: entorno empírico fijado (uv 0.13.7, Python 3.14.7, torch 2.11.0+cu128 con CUDA verificada en RTX 5070 Ti, `uv.lock`, pytest y ruff superados), Git inicializado en la raíz con primer commit `ad672f1`, y auditoría de acceso a FNSPID: dataset público, tarjeta sin licencia formal, ficheros identificados con tamaños y muestras parciales por HTTP Range (validez limitada a la muestra). El estado técnico de la sección 12 se actualiza en consecuencia. JSON sincronizado a 0.1.4. No se ejecutan modelos de sentimiento ni se descargan datos completos; la auditoría sistemática completa queda como siguiente paso (sección 14).

M009 · 11 de noviembre de 2026 · T011: reinicio del software por decisión del usuario (los árboles de `software/`, `output/` —incluido el borrador Word de la propuesta— y `tmp/` se eliminan deliberadamente; quedan en el historial de Git `ad672f1`) y decisión de arquitectura: el software completo son solo dos archivos en `software/` — `backend.py` (ejecución, con las responsabilidades de la sección 15 organizadas internamente) y `frontend.py` (presentación y explicación con CustomTkinter; punto de entrada `uv run software/frontend.py`) —, con la documentación aparte en la raíz y sin más archivos de código (`scripts/`, `notebooks/`, `pyproject.toml`, `uv.lock`, README); las dependencias se declaran inline (PEP 723) y `uv` las resuelve al ejecutar, sustituyendo el requisito de scripts y notebooks de T002 y el soporte de entorno de T010 (las versiones decididas permanecen como referencia). Secciones 12 y 15 (introducción, 15.2, 15.3, 15.4, 15.6, 15.7, 15.8, 15.10 y 15.11) actualizadas y `AGENTS.md` redefinido. El JSON pasa a 0.1.4: la sincronización 0.1.4 anunciada en M008 no llegó a guardarse en disco (el archivo seguía en 0.1.3) y se materializa ahora junto con los cambios de T011, con la huella SHA256 de la sección 15 recalculada. Sin datos ni resultados empíricos; la auditoría de acceso a FNSPID debe repetirse.


M010 · 12 de noviembre de 2026 · T016: revisión de coherencia del maestro con T011–T015. Se incorpora un resumen vigente; se corrigen referencias al borrador eliminado, la inspección parcial T010 y la versión del JSON; se alinean la tabla de etapas y las fases de cierre con la auditoría completa y la selección de tratamientos antes de DuckDB. Se identifica TOML como antecedente sustituido y se distingue arquitectura prevista de implementación. Se conservan los antecedentes y las decisiones metodológicas pendientes. JSON sincronizado a 0.1.13. No se implementa código ni se ejecuta auditoría empírica.

M011 · 12 de noviembre de 2026 · T017: el usuario acepta ajustar el documento con todas las sugerencias presentadas. Se reformulan pregunta e hipótesis como asociación posterior, sin duración exacta; se adopta empresa–sesión de entrada; método principal prefijado y validación humana para evaluar límites; se acota frontend/auditoría y se condiciona Ridge al plazo. Se incorpora calendario relativo de 30 días y requisitos de dependencias de los puntos de entrada. JSON 0.1.14. Antecedentes sustituidos: pregunta sobre efecto «más potente y duradero», unidad empresa–fecha de noticias, selección del método principal por puntuación en la muestra lingüística y Ridge como componente secundario no condicionado al calendario. El editor amplio de excepciones queda como alcance futuro. Estimador, fórmulas de agregación, método principal concreto y población de sesiones permanecen pendientes; la aceptación de sugerencias no selecciona opciones que no se habían propuesto de forma concreta. No se registra retrospectivamente la revisión anterior ni se implementa software.

M012 · 12 de noviembre de 2026 · T018: concreción minuciosa de contratos, API, estados, CSV, auditoría SQLite, tratamientos, esquema DuckDB, UI/CLI, pruebas y orden de construcción en 15.14–15.25. El usuario decide resolver pendientes según avance el código, sustituyendo cierres generales de primera semana por bloqueos por etapa. La IA concreta parámetros operativos y panel ancho, sin elegir fórmulas científicas ni estimador. JSON 0.1.15; sin implementación ni resultados empíricos.

M013 · 12 de noviembre de 2026 · T019: revisión matemática y lógica previa a implementar; identidades de rendimientos y contraste verificadas con casos sintéticos. Se corrigen modo CSV estricto, disposición frente a procedencia, nullable de agregados y se detallan signos/escalas/covarianza, colinealidad, agregación, purga, MAE/F1 y hashes sin autorreferencia en 15.26. Se añaden V27–V36. JSON 0.1.16; inferencia y decisiones científicas siguen pendientes. Sin código de aplicación ni resultados empíricos.

M014 · 12 de noviembre de 2026 · T020: corregidos los cuatro contratos de la revisión técnica. Inspección parcial, informe de impacto verificable, bloqueos temporales por operación y tanda de anotación explícita. Se añaden V37–V40 y se sincroniza el JSON 0.1.17.

M015 · 12 de noviembre de 2026 · T021: auditoría con problemas priorizados y estrategias de mitigación razonadas. El usuario elige y confirma tras simular. El backend aplica, valida y publica en DuckDB. Casos V41–V44 y JSON 0.1.18.

M016 · 12 de noviembre de 2026 · T022: revisión de calidad y casos límite de la auditoría. Se incorporan 15.18.1, V45–V52 y JSON 0.1.19.

M017 · 12 de noviembre de 2026 · T023: corrección de coherencia documental y de configuración tras la revisión. Se actualiza el estado del diario a T023; la prioridad de la sección 14 se alinea con la resolución por etapas de T018; se aclara que `ROW_EXACT_DUPLICATE` compara contra otra fila registrada mediante el índice de hashes; se sincronizan las rutas de trabajo y `.gitignore` con 15.15; se corrige la ruta de la guía; se referencia el DOCX académico en el inventario; se asignan V01–V52 a las tareas P01–P12; y 15.26 se rotula T019–T022. JSON 0.1.20 con nueva huella. Sin implementación ni resultados empíricos.

M018 · 13 de noviembre de 2026 · T025: corrección de los cinco hallazgos de T024. Se definen encadenamiento y publicación de revisiones, evaluación humana, incidencias por periodo y pruebas de corte temporal. Se alinea el calendario con los bloqueos por etapa. JSON 0.1.21. D05 se mantiene pendiente.

M019 · 13 de noviembre de 2026 · T027: inicio de P01 en dos archivos. Diagnóstico y verificación de contratos ejecutados con Python 3.14.7 y uv 0.11.32 disponibles localmente. Apertura del frontend pendiente por acceso a PyPI. JSON 0.1.22.

M020 · 13 de noviembre de 2026 · T028: P02 iniciado en backend.py. Adquisición por huella, inspección muestral y lector estricto verificados con datos sintéticos. D01, D02 para auditoría completa y extracción ZIP pendientes. JSON 0.1.23.

M021 — 13 de noviembre de 2026 — T030: se corrigen los cuatro fallos de T029 en P02 y se añaden comprobaciones sintéticas. JSON 0.1.24.

M022 — 13 de noviembre de 2026 — T032: corrección y pruebas de los tres hallazgos de T031. JSON 0.1.25.

M023 — 13 de noviembre de 2026 — T033: implementación inicial de auditoría SQLite y CLI. JSON 0.1.26.

M024 — 13 de noviembre de 2026 — T035: corrección de los cinco hallazgos de T034. JSON 0.1.27.

M025 — 13 de noviembre de 2026 — T037: corrección de los cuatro hallazgos de T036. JSON 0.1.28.

M026 — 13 de noviembre de 2026 — T039: corrección de los dos hallazgos de T038. JSON 0.1.29.

M027 — 13 de noviembre de 2026 — T040: ampliación de P03, descarga íntegra de All_external.csv y prueba técnica de 100.000 registros. JSON 0.1.30; no equivale a auditoría exhaustiva del original.

M028 - 14 de noviembre de 2026 - T041: auditoría en la interfaz y borrador de tratamientos. JSON 0.1.31.

M029 - 14 de noviembre de 2026 - T042: simulación de impacto incremental sobre el borrador. JSON 0.1.32.

M030 - 14 de noviembre de 2026 - T043: clasificación orientativa de impacto y concentración por grupo. JSON 0.1.33.

M031 - 14 de noviembre de 2026 - T044: estrategias seleccionables para hora ambigua. JSON 0.1.34.

M032 - 14 de noviembre de 2026 - T045: desglose de ambigüedad temporal por causa. JSON 0.1.35.

M033 - 14 de noviembre de 2026 - T046: navegación principal del TFM e integración de Auditoría como módulo. JSON 0.1.36.

M034 - 14 de noviembre de 2026 - T047: verificación de identidades auditadas y criterios de unicidad para DuckDB. JSON 0.1.37.

M035 - 14 de noviembre de 2026 - T049: correcciones de la revisión T048. JSON 0.1.38.

M036 - 14 de noviembre de 2026 - T050: robustez de recuperación y recuentos de mitigación. JSON 0.1.39.

M037 - 14 de noviembre de 2026 - T051: preparación del piloto desde la interfaz. JSON 0.1.40.

M038 - 14 de noviembre de 2026 - T052: selector genérico de registros. JSON 0.1.41.

M039 - 14 de noviembre de 2026 - T054: correcciones de contratos tras T053. JSON 0.1.42.

M040 - 14 de noviembre de 2026 - T056: correcciones de fechas, manifiestos e inspección. JSON 0.1.43.

M041 - 14 de noviembre de 2026 - T058: validación del año civil en formatos semanales. JSON 0.1.44.

M042 - 14 de noviembre de 2026 - T060: coherencia de fechas civiles y ordinales. JSON 0.1.45.

M043 - 15 de noviembre de 2026 - T065: decisiones globales por incidencia y simplificación del flujo de auditoría. JSON 0.1.46.

M044 - 15 de noviembre de 2026 - T066: verificación independiente de cuerpo y resúmenes en toda la muestra de 100.000 registros. JSON 0.1.47.

M045 - 15 de noviembre de 2026 - T067: recorrido streaming del CSV original, estructura y presencia de campos. JSON 0.1.48.

M046 - 15 de noviembre de 2026 - T068: resolución cauta y decisiones globales para ticker ausente. JSON 0.1.49.

M047 - 15 de noviembre de 2026 - T069: propuesta de revisión semántica de menciones de empresas. JSON 0.1.50.

M048 - 15 de noviembre de 2026 - T070: adquisición y exploración preliminar de noticias de Yahoo Finance. JSON 0.1.51.

M049 - 15 de noviembre de 2026 - T071: separación de CSV fuente y limpieza de muestras/productos piloto. JSON 0.1.52.

M050 - 15 de noviembre de 2026 - T072: selección manual directa de archivos CSV desde la interfaz. JSON 0.1.53.

M051 · 16 de noviembre de 2026 · T098: revisión integral del proyecto y correcciones derivadas: suite `fuente` corregida (aislamiento del destino de publicación del propio test), manifiestos con `git_commit`/`git_dirty`, `.agents/` excluido de Git, registro documental de la reauditoría redundante `ff71642ad1af493c9cc7821301de684a` y sincronización de AGENTS, maestro y JSON (0.1.77). Las intervenciones T073–T097 no abrieron entrada propia en esta lista de control de cambios; el diario las registra y la numeración M continúa desde aquí. Sin cambios de alcance metodológico.

M052 · 16 de noviembre de 2026 · T099: revisión con superrevisión en tres pasadas; nueva suite interna `tratamientos` (borrador, simulación, confirmación y normalización con catálogo y Qwen simulados) y corrección de la fuga de bloqueo de fichero por cursor parcial en Windows. JSON 0.1.78.

M053 · 16 de noviembre de 2026 · T100: implementación de la carga inicial a DuckDB (P06) conforme a 15.20: escritor único con `BEGIN IMMEDIATE`, revisión inmutable en `output/bases/`, manifiesto de revisión, esquema v1, dependencias inline `duckdb==2.0.0` y `pytz==2026.6`, CLI `cargar` y suite interna `duckdb`. Estados provisionales de asignación documentados como pendientes de la decisión de identidad. JSON 0.1.79.

M054 · 16 de noviembre de 2026 · T107: prueba real del pipeline completo con una muestra técnica de 20.000 registros iniciales del original: auditoría, borrador de tres decisiones, simulación real con catálogo y Qwen3 (870 consultas), plan confirmado, normalización y revisión DuckDB aislada en la carpeta de la prueba. Registrada primero como T101 y renumerada por colisión con la corrección paralela de la carga (T101, commit 8dea4d8). Sin cambios de código ni de alcance metodológico.

M055 · 16 de noviembre de 2026 · T108: carpeta `pruebas/` para materiales de pruebas técnicas, excluida de Git; traslado de la prueba T107 y sus guiones; corrección documental de la ruta de base (`datos.duckdb`) en 15.15. JSON 0.1.84.

M056 · 16 de noviembre de 2026 · T109: borrado de todos los artefactos de pruebas anteriores por petición del usuario (se conservan T088 y el manifiesto de adquisición); muestra de 20.000 registros en `20000.csv` en la raíz; botón «Cargar a DuckDB» en la interfaz; reconocimiento de la muestra en el selector. JSON 0.1.85.

## 15 Especificación técnica del software (T005–T147)

Apertura: 9 de noviembre de 2026. Última revisión documental: 16 de noviembre de 2026 (T100). Esta sección desarrolla el diseño técnico; las notas de implementación identifican expresamente lo ejecutado. Son requisitos confirmados la ejecución íntegramente local, la arquitectura de dos archivos con la ejecución en `backend.py` y la presentación en `frontend.py` (T011), la modularidad, la explicabilidad y SOLID. Las decisiones expresas T011–T015 prevalecen sobre las propuestas históricas: dos archivos, DuckDB para datos depurados, auditoría completa y selección de tratamientos desde el frontend. Los detalles identificados como propuestas o pendientes no se consideran aprobados. El entorno T010 fue instalado y posteriormente eliminado en T011. En T100 la auditoría completa del original está ejecutada (T088), el pipeline previo a DuckDB incluye mitigación de empresa con catálogo y Qwen, borrador de tratamientos y normalización, y la carga inicial a DuckDB está implementada (P06); la carga real espera el plan confirmado y el análisis del estudio sigue pendiente.

Aclaración T011 (11 de noviembre de 2026): el usuario decide reiniciar el software desde cero (el esqueleto T009–T010 se elimina deliberadamente; historial en el commit `ad672f1`) y fija la organización en dos archivos dentro de `software/`: `backend.py` para la ejecución de toda la lógica científica, con las responsabilidades de esta sección organizadas internamente, y `frontend.py` para la presentación y explicación con CustomTkinter (punto de entrada `uv run software/frontend.py`). El software completo son solo esos dos archivos; no habrá `scripts/`, `notebooks/`, `pyproject.toml`, `uv.lock` ni README, y las dependencias se declararán inline (PEP 723) dentro de cada archivo. La ejecución reside en `backend.py` y los resultados se muestran en `frontend.py`; este requisito sustituye al de scripts y notebooks confirmado en T002 y al soporte de entorno por `pyproject.toml`/`uv.lock` de T010. La documentación del proyecto vive aparte, en la raíz de `TFM/`. La decisión es de arquitectura, no un estado implementado.

### 15.1 Objetivo y límites del software

Construir un proceso reproducible que transforme noticias y precios en un panel auditable, valide dos medidas de sentimiento y produzca el análisis estadístico y predictivo definido en las secciones 5–9. Cada tabla y figura deberá poder relacionarse con sus datos, configuración y ejecución de origen.

Se priorizan comprensión, trazabilidad y corrección temporal. No se requiere servicio web, API pública, base de datos de servidor, ejecución distribuida ni sistema de negociación. La extensibilidad del código no autoriza ampliar los modelos empíricos del estudio.

### 15.2 Stack propuesto y criterio de selección

T127 (17 de noviembre de 2026). Ambos puntos de entrada declaran torch==2.11.0 y transformers==4.57.6 en sus metadatos PEP 723. Se verificaron importaciones y contratos. El paquete instalado es torch 2.11.0+cpu, con CUDA no disponible en este entorno de FinBERT.

| Función | Propuesta | Motivo y condición pendiente |
|---|---|---|
| Lenguaje | Python | Ecosistema común para datos, FinBERT y estadística; versión por comprobar y fijar |
| Entorno | uv con dependencias inline (PEP 723) en los propios archivos | Sin `pyproject.toml` ni `uv.lock` (T011); `uv` resuelve el entorno desde los encabezados de `backend.py` y `frontend.py`; verificación del índice cu128 pendiente |
| Interfaz del frontend | CustomTkinter | Presentación y explicación en `software/frontend.py` (decidido en T011); punto de entrada `uv run software/frontend.py` |
| Datos tabulares | pandas y PyArrow | Claridad y compatibilidad con bibliotecas; DuckDB para datos depurados de FNSPID (T012) |
| Cálculo numérico | NumPy | Operaciones y gestión de aleatoriedad cuando proceda |
| Sentimiento contextual | Transformers y PyTorch | Inferencia con `ProsusAI/finbert`; revisión exacta y tokenizer pendientes |
| Panel y contrastes | linearmodels y statsmodels | Candidatos; elegir implementación tras cerrar estimador e inferencia |
| Predicción y métricas | scikit-learn | Ridge, transformaciones y evaluación lingüística y predictiva |
| Calendario bursátil | Biblioteca especializada por seleccionar | Verificar mercado, sesiones, cierres y festivos; no usar solo días laborables |
| Figuras | Matplotlib y seaborn | Gráficos exportables con etiquetas y unidades explícitas |
| Calidad | pytest y Ruff | Pruebas críticas, estilo y detección de errores estáticos |
| Versiones | Git | Trazar cambios de código y configuración; estado del repositorio por comprobar |

Se propone pandas como primera opción frente a la alternativa pandas/Polars de la sección 12. La lectura por lotes y la selección temprana de columnas y empresas deberán evitar cargar FNSPID completo en memoria. La necesidad de otra herramienta se evaluará mediante medición, sin presumir un problema de rendimiento.

Aclaración T010 (10 de noviembre de 2026): el entorno está instalado y fijado en `software/`, con `uv` 0.13.7, Python 3.14.7 en `.venv`, `uv.lock` con 70 paquetes y GPU NVIDIA RTX 5070 Ti (16 GB) verificada con torch 2.11.0+cu128. Versiones destacadas: transformers 5.22.2, pandas 3.1.1, scikit-learn 1.9.1, linearmodels 7.1, statsmodels 0.15.0, pytest 9.2.0, ruff 0.17.4. Registro en T010 del diario. Este cierre de entorno no aprueba decisiones metodológicas pendientes.

Aclaración T011 (11 de noviembre de 2026): la instalación descrita arriba se eliminó deliberadamente con el reinicio del software, y el soporte de `pyproject.toml`, `uv.lock` y `.venv` queda sustituido por dependencias inline (PEP 723) declaradas en los encabezados de `backend.py` y `frontend.py`, que `uv` lee y resuelve al ejecutar. Las versiones decididas en T010 permanecen como referencia para esos metadatos; trasladar a ellos el índice cu128 de PyTorch y verificar que `uv` lo aplica queda pendiente.

Comprobar sistema operativo, Python disponible, CPU, RAM, GPU y controlador antes de fijar PyTorch y la aceleración. No asumir que disponer de un PC potente implica compatibilidad CUDA. Mantener ejecución por CPU como alternativa local. Las descargas iniciales de datos y pesos no implican procesamiento en la nube; registrar origen y licencia antes de utilizarlos.

Ajuste T017: cada punto de entrada ejecutado con uv declarará todas las dependencias necesarias para su ejecución, incluidas las del backend importado por el frontend. No asumir que importar backend.py combina automáticamente sus metadatos PEP 723 con los del frontend. Verificar una ejecución mínima desde frontend y otra desde backend; mantener coherentes sus versiones comunes y comprobar el índice de PyTorch. Registrar las versiones efectivamente resueltas, también transitivas, en el manifiesto. Los encabezados y las versiones históricas, sin ejecución, no certifican compatibilidad ni reproducción del entorno.

### 15.3 Organización propuesta

Aclaración T009 (10 de noviembre de 2026): por decisión del usuario, el software vive en la subcarpeta `software/` dentro de `TFM/`; los documentos de seguimiento y la bibliografía permanecen en la raíz. El árbol de entonces se creó como esqueleto (carpetas, `pyproject.toml`, `configs/estudio.toml`, `contratos.py` y prueba de juguete); queda en el historial de Git (`ad672f1`).

Aclaración T011 (11 de noviembre de 2026): el software se reinicia desde cero y se reduce a dos archivos (decisión del usuario; sustituye el árbol T009). El árbol siguiente es la especificación vigente; no existe aún en disco: su creación es el siguiente paso.

```text
TFM/
├── AGENTS.md
├── DIARIO_IA.md
├── DOCUMENTO_MAESTRO.md
├── ESPECIFICACIONES_TECNICAS.json
├── Documentacion_teorica/Bibliografia/
└── software/              ← software: solo dos archivos (reinicio decidido en T011)
    ├── backend.py         # ejecución completa; dependencias inline (PEP 723)
    └── frontend.py        # presentación y explicación con CustomTkinter
```

No existe esqueleto en disco tras el reinicio (T011); el árbol anterior T009 queda en el historial de Git (`ad672f1`) y no debe restaurarse sin petición expresa. Cuando se implemente, `software/` contendrá únicamente los dos archivos de código: nada de `scripts/`, `notebooks/`, `configs/`, `tests/`, `pyproject.toml`, `uv.lock` ni `README.md`. Los datos y productos de las ejecuciones (descargas, tablas, figuras, manifiestos) se guardarán en carpetas de trabajo separadas del código, creadas en ejecución; su ubicación operativa inicial se concreta en 15.15 (`<raiz>/trabajo/` y `output/runs/`), configurable y registrada. Datos, pesos, cachés y salidas voluminosas no se incorporarán automáticamente a Git; las reglas concretas de exclusión y conservación se concretan en 15.15 y en `.gitignore`.

### 15.4 Responsabilidades y dependencias

| Bloque en `backend.py` | Responsabilidad | Límite |
|---|---|---|
| `datos` | Adaptar columnas de origen, leer y escribir tablas, conservar procedencia | No calcula sentimiento ni estima regresiones |
| `validacion` | Revisar esquemas, cobertura, duplicados y etiquetado humano | No usa precios posteriores para etiquetar sentimiento |
| `calendario` | Mapear disponibilidad a sesiones y construir ventanas | No selecciona fechas por resultados bursátiles |
| `sentimiento` | Implementar diccionario y FinBERT, puntuaciones y diagnósticos | No construye objetivos bursátiles |
| `variables` | Agregar noticias y construir controles y objetivos | Mantiene separadas variables conocidas y futuras |
| `analisis` | Validación lingüística, panel, contrastes y Ridge | No modifica silenciosamente criterios de muestra |
| `graficos` | Presentar resultados con unidades y etiquetas | No redefine estimaciones ni filtra hallazgos por significación |
| `ejecucion` | Coordinar etapas, configuración, registro y artefactos | No concentra la lógica científica de los otros bloques |

Aclaración T011 (11 de noviembre de 2026): los bloques anteriores no son módulos ni carpetas; son responsabilidades organizadas dentro de `backend.py` como secciones, funciones y clases documentadas. `frontend.py` importa `backend.py` (misma carpeta); `backend.py` nunca importa `frontend.py`. El frontend no contiene lógica científica: presenta y explica resultados producidos por el backend. Las transformaciones sencillas serán funciones con parámetros explícitos. Usar clases y `typing.Protocol` cuando haya implementaciones intercambiables o recursos con estado, como el modelo cargado. Preferir composición a jerarquías profundas y evitar una sección genérica que acumule funciones sin relación. Las comprobaciones se ejecutarán desde los propios archivos (por ejemplo, un modo de verificación en `backend.py`), sin crear archivos de prueba adicionales.

SOLID se concreta en responsabilidades separadas, contratos pequeños y dependencias proporcionadas desde los puntos de entrada. La lógica común no debe conocer cómo Transformers carga el modelo. Tampoco se exigirá a un diccionario ofrecer explicaciones propias de una red neuronal. Probar el comportamiento común de las implementaciones, además de sus particularidades.

Aclaración T007: `validacion` gestiona calidad de datos, protocolo de anotación y acuerdo entre evaluadores; `analisis` calcula macro F1 y matrices de errores de los sistemas frente a las etiquetas adjudicadas. Se evita duplicar la implementación de métricas entre ambos bloques. Aclaración T011: no existe paquete `tfm` ni instalación en modo editable; `frontend.py` accede a `backend.py` como módulo local de la misma carpeta, sin modificaciones manuales de `sys.path` más allá de lo imprescindible y documentado.

### 15.5 Contratos de datos propuestos

Los nombres siguientes son internos y provisionales; no se atribuyen al esquema real de FNSPID. Cada tabla documentará columnas, tipos, claves, nulos permitidos, unidades y reglas de validación. El adaptador conservará los valores originales antes de normalizarlos.

| Tabla | Granularidad y clave propuesta | Información mínima |
|---|---|---|
| Noticias | Una noticia, `news_id` | Titular original, procedencia, fecha original y precisión temporal |
| Asignaciones | Una pareja `news_id`–empresa | Identificador estable de empresa, ticker observado y origen de asignación |
| Precios | Empresa–sesión | Apertura, cierre, volumen y política de ajustes |
| Sentimiento | `news_id`–empresa–sistema–revisión | Etiqueta, puntuaciones nativas, incidencias y metadatos de ejecución |
| Agregados | Empresa–sesión de entrada–sistema | Intensidad positiva y negativa, neutralidad y recuentos |
| Panel | Empresa–sesión de entrada–sistema | Sesiones de inicio y fin, variables explicativas, controles y objetivos |
| Etiquetas humanas | Noticia–empresa–evaluador | Etiqueta, versión de instrucciones y resolución posterior separada |

La identidad de empresa se distingue del ticker para tratar cambios de símbolo. La política de deduplicación y el alcance de los identificadores se fijarán tras la auditoría; un hash detecta coincidencias bajo una regla concreta, no garantiza equivalencia editorial. No eliminar como duplicado un vínculo válido de una noticia con otra empresa.

Una llamada común de sentimiento recibirá registros identificados y devolverá registros vinculables por clave, nunca únicamente por posición. Validar cardinalidad, etiquetas reconocidas, textos ausentes y fallos. Conservar probabilidades de FinBERT y recuentos del diccionario con nombres distintos; no exigir que ambos produzcan probabilidades ni combinar directamente sus escalas. La clasificación referida a empresa y el tratamiento de titulares con varias empresas requieren validación explícita.

Aclaración T007 sobre claves: las claves de la tabla anterior identifican filas dentro de un artefacto y una configuración únicos. Para concatenar ejecuciones se deberá incluir `dataset_id`, revisión de medición y `run_id` según proceda; nunca sobrescribir o unir agregados de distintas revisiones solo por empresa, fecha y sistema. Las etiquetas conservarán versión del protocolo y ronda de anotación, con adjudicación separada de las etiquetas originales. Para precios de mercado se requiere además un identificador de referencia; no tratarlos como una empresa de la muestra sin distinguirlos. Los tipos, nulos y unidades siguen pendientes de concretar tras inspección del esquema real.

Ajuste T017: la clave de agregados y panel usa sesión de entrada, no fecha original de noticia. Conservar una relación trazable de cada noticia con su agregación. Concreción T018: formato ancho para objetivos según 15.20; sustituye la alternativa técnica ancho/largo. Las mediciones de los dos sistemas se analizan por separado, sin duplicar el tamaño muestral efectivo. La población de sesiones con noticias frente a todas las elegibles sigue pendiente de decisión explícita.

### 15.6 Flujo de ejecución y productos

Las etapas residen en `backend.py` y las coordina su bloque `ejecucion`; `frontend.py` permite lanzarlas y mostrar sus productos. Cada etapa deberá poder ejecutarse por separado con configuración explícita y entradas identificadas. No hay scripts ni notebooks (T011).

Decisión del usuario (T012): descargar y conservar los CSV originales de FNSPID, depurarlos y cargar los datos validados en una base local DuckDB. El esquema y las reglas detalladas de depuración quedan pendientes de la auditoría.

Precisión del usuario (T012): 1) descargar los datos y conservar los originales; 2) procesarlos, incluyendo detección y tratamiento documentado de valores ausentes (NaN, nulos o campos vacíos) y valores atípicos (outliers); 3) cargar los datos validados en DuckDB. Las reglas por variable se definirán tras la auditoría. La detección de un valor atípico no implica su exclusión automática.

Diseño de auditoría aceptado por el usuario (T012): descarga y conservación de los originales → auditoría → depuración documentada → carga de datos validados en DuckDB. La auditoría empieza con una inspección muestral y continúa con un recuento por lotes sobre los CSV completos. Incluye integridad, calidad temporal y textual, valores ausentes, duplicados y republicaciones, cobertura y atípicos. La revisión manual combina una muestra aleatoria reproducible por año y fuente con una muestra dirigida de incidencias. El informe recoge recuentos, porcentajes, ejemplos trazables y el impacto previsto de las reglas de depuración. Las reglas concretas quedan pendientes de la auditoría.

Diseño del módulo de auditoría aprobado por el usuario (T013): auditar_noticias() en backend.py recibe el CSV local original, la carpeta de salida y una semilla. Se podrá invocar desde consola y desde el frontend. Tendrá un modo de inspección muestral y un modo completo por lotes. Un índice temporal en disco permitirá detectar duplicados exactos entre lotes; las posibles republicaciones se revisarán por separado sobre candidatos acotados por fecha y empresa. Las horas 00:00:00 y los picos de volumen se marcarán para revisión. El módulo generará informe_auditoria.json con la huella del original, recuentos y denominadores, y CSV trazables con una muestra aleatoria reproducible por año y fuente y otra dirigida a incidencias. La prueba de aceptación usará un CSV sintético con un duplicado entre lotes, una fecha inválida, una hora 00:00:00 y un titular vacío. Verificará el cuadre de registros interpretados e ilegibles, la coexistencia de incidencias por fila y la reproducibilidad de las muestras.

Aclaración del usuario (T013): la auditoría debe revisar todos los registros del CSV original. La inspección muestral es preliminar y las muestras sirven para la revisión manual. El recorrido automatizado por lotes debe llegar al final del fichero y cuadrar los registros interpretados e ilegibles antes de declarar la auditoría completa. La prueba de aceptación incluirá incidencias en el último lote y un duplicado entre el primero y el último.

**Controles de auditoría incorporados por decisión del usuario (T013)**

- Integridad y recorrido completo: registrar fuente, versión, tamaño, SHA-256, esquema, codificación, configuración de lectura, llegada al final y cuadre entre registros interpretados e ilegibles. Si un error impide delimitar registros, localizar el tramo y declarar su cobertura no verificable.
- Validez por campo: medir ausencias, valores inválidos y formatos inesperados por columna, incluidos titulares vacíos, cuerpos ausentes, fechas inválidas y tickers sin identificar. Separar filas afectadas de incidencias, con denominadores explícitos.
- Disponibilidad temporal: conservar los valores originales y distinguir fechas sin hora, medianoche ambigua, zona explícita o desconocida y posibles fechas de actualización. Cuantificar qué registros permiten asignar sesión con las reglas del estudio, cuáles dependen de supuestos y cuáles carecen de fecha utilizable.
- Identidad y vinculación: distinguir filas idénticas, noticias repetidas, posibles republicaciones y vínculos legítimos con varios tickers. Comprobar la vigencia histórica del ticker cuando haya referencia disponible y revisar en una muestra si la empresa es protagonista o solo aparece mencionada. Documentar criterios, alcance y número de candidatos o casos revisados.
- Cobertura y sesgos: medir volumen, ausencias, calidad, concentración, picos y huecos por empresa, fuente y periodo. Distinguir ausencia de noticias y falta de cobertura cuando la evidencia permita hacerlo y registrar los casos indeterminados.
- Calidad textual y atípicos: detectar HTML residual, errores de codificación, posibles truncamientos y longitudes extremas. Revisar el contexto y origen de los picos antes de decidir su tratamiento.
- Impacto de las reglas: simular, por separado y en conjunto, cuántas filas se conservarían, marcarían o excluirían. Mostrar la pérdida de cobertura por empresa, fuente y año, incluida la sensibilidad a las reglas de horas ambiguas.
- Cierre y aptitud: aplicar los controles deterministas a todos los registros y documentar el alcance de las revisiones por muestra o candidatos. Exigir cuadre, denominadores explícitos, ejemplos trazables y reproducibilidad al variar el tamaño de lote. Informar por separado del estado de la auditoría y de la aptitud para medir sentimiento y asignar sesión de mercado.

| Etapa | Bloque en `backend.py` | Producto y condición para avanzar |
|---|---|---|
| 0. Entorno | `ejecucion` | Inventario de versiones y recursos, sin secretos ni identificadores personales innecesarios |
| 1. Auditoría | `datos` y `validacion` | Original descargado y conservado; licencia revisada y recorrido completo por lotes con cuadre, cobertura y reporte de incidencias (T013). Las muestras complementan la revisión manual |
| 2. Preparación | `datos` y `validacion` | Selección de tratamientos desde el frontend (T015), depuración documentada y carga de datos validados en DuckDB; muestra, reglas y exclusiones trazables |
| 3. Sentimiento | `sentimiento` | Salidas de ambos métodos sobre las mismas claves de entrada |
| 4. Validación humana | `validacion` y `analisis` | Métricas y errores sobre etiquetas independientes; evaluación del método principal prefijado y de su alternativa, sin selección retrospectiva (T017) |
| 5. Panel | `calendario` y `variables` | Ventanas, agregados, controles y objetivos con trazabilidad temporal |
| 6. Inferencia | `analisis` | Coeficientes, intervalos, contraste directo y robustez, tras fijar inferencia |
| 7. Predicción, condicionada al plazo | `analisis` | Solo si se cumple 15.13: MAE y diferencias respecto a referencia por horizonte sobre fechas comunes |
| 8. Presentación | `graficos` y `frontend.py` | Tablas, figuras y vistas vinculadas a ejecuciones completas |

La muestra para etiquetar se podrá preparar tras la limpieza, antes de mostrar salidas de los sistemas a los evaluadores. Ejecutar inferencia solo cuando las reglas de medición y de análisis estén fijadas. No escoger el método principal por su asociación bursátil.

Definir expresamente el tratamiento de noticias de fin de semana y festivos: varias fechas pueden compartir apertura de entrada. El diseño conservará la fecha original y agregará las noticias que compartan apertura en una observación empresa–sesión (T017); la regla temporal exacta se cerrará antes del panel definitivo. Para rendimientos a 1 y 20 sesiones, usar apertura de entrada y cierres correspondientes con ajustes compatibles; no mezclar apertura sin ajustar con cierre ajustado. Excluir o marcar ventanas incompletas con motivo explícito, sin inventar precios.

Aclaración T007: conservar fecha/hora original, zona horaria conocida y precisión de origen. No interpretar 00:00:00 como una hora real ni asignar UTC a una fecha sin zona conocida. La regla de disponibilidad y conversión al calendario del mercado deberá cerrarse antes del panel. Mantener una rejilla empresa–fecha elegible para representar ausencia de noticias; una tabla creada solo a partir de noticias no permite observar esas ausencias. El calendario y la población de fechas elegibles siguen pendientes; la agrupación de fechas que comparten apertura queda decidida en T017; no completar intensidades ausentes con cero sin distinguir falta de cobertura, ausencia de noticias y fallo de puntuación. Ambos métodos y las tres variantes Ridge usarán una muestra común documentada; los fallos o exclusiones de un método deberán reflejarse en el conteo de esa muestra.

Decisión del usuario (T015): descarga y conservación del original → auditoría → selección del tratamiento de incidencias en el frontend → depuración conforme a las decisiones seleccionadas → carga de datos validados en DuckDB.

Alcance para un mes (T017): mantener el recorrido automatizado completo del original, cuadre, ausencias, fechas, calidad textual, duplicados exactos entre lotes, cobertura e informes. La revisión semántica y contextual usa muestras o candidatos y declara su cobertura. Auditar todos los registros no implica interpretar manualmente cada incidencia ni calcular sentimiento en todo FNSPID: este se limita a la muestra analítica seleccionada por criterios previos de disponibilidad, nunca por rendimientos.

Quedan aplazadas la búsqueda exhaustiva de duplicados semánticos y la resolución automática de toda la identidad histórica; conservar controles disponibles, incidencias y casos indeterminados. Los extremos no se eliminan automáticamente: una noticia o rentabilidad extraordinaria puede formar parte del fenómeno. Las exclusiones requieren motivo y regla previa, sin seleccionar para favorecer las hipótesis.

### 15.7 Configuración, ejecuciones y reproducibilidad

Antecedente sustituido por T011: se propuso configuración TOML versionada con rutas relativas a la raíz del proyecto, fuentes, empresas, periodo, calendario, reglas de limpieza, versión del diccionario, revisión del checkpoint, lotes, dispositivo, semillas, controles y particiones. Los valores metodológicos pendientes permanecerán declarados como pendientes, sin introducir valores por defecto que parezcan decisiones aceptadas. Validar la configuración antes de ejecutar.

Aclaración T011 (11 de noviembre de 2026): sin archivo de configuración aparte. La configuración se definirá dentro de `backend.py` (constantes y funciones documentadas) o se proporcionará desde `frontend.py`, y cada ejecución registrará la configuración efectiva en su manifiesto. Se mantiene la exigencia de no introducir valores por defecto que parezcan decisiones aceptadas y de validar la configuración antes de ejecutar.

Cada ejecución creará un directorio `output/runs/<run_id>/` con configuración efectiva, registro de etapas, incidencias, tablas, figuras y un manifiesto. El manifiesto recogerá inicio y fin reales, estado, entradas y sus huellas SHA256, versiones de datos y modelos, versión de Python y dependencias, dispositivo, semillas usadas y versión del código. Si Git está disponible, registrar commit y si existen cambios sin guardar en un commit; no afirmar que un commit identifica por completo una ejecución con modificaciones locales.

Las etapas podrán reutilizar un producto solo si coinciden sus entradas, configuración y código relevantes; documentar por qué se reutiliza. Los resultados parciales se marcarán como incompletos y no sustituirán una salida válida. Los errores estructurales o temporales detendrán la etapa; las exclusiones permitidas generarán un registro con clave y motivo. Fijar semillas no garantiza igualdad bit a bit entre dispositivos o versiones de PyTorch: documentar límites de determinismo.

Aclaración T007: la reutilización también depende de versiones de dependencias, modelo/tokenizer y parámetros de ejecución relevantes. Registrar huellas de salidas y verificar su integridad antes de reutilizarlas. Identificar artefactos de etapas por su ejecución productora y el manifiesto que los consume. Para código con cambios locales, conservar una instantánea o huellas de los archivos relevantes además del commit. Usar identificadores de ejecución sin colisiones y publicar artefactos como completos solo tras escritura y validación satisfactorias. Un indicador de repositorio modificado no basta para reconstruir el código utilizado.

### 15.8 Frontend como presentación y explicación

Decisión T011 (11 de noviembre de 2026): el recorrido explicativo que antes se planteaba en notebooks pasa a `frontend.py` (CustomTkinter). No habrá notebooks; esta sección sustituye la propuesta anterior de ocho notebooks, que queda en el historial del diario y de Git. El frontend es presentación: importa `backend.py`, lee artefactos de ejecuciones identificadas y no recalcula análisis ni contiene lógica científica.

El recorrido presentará, por cada tema, pregunta, entradas y procedencia, método y supuestos, ejemplo concreto, resultados y comprobaciones, interpretación y límites. Los pasos costosos se ejecutan en `backend.py`; `frontend.py` los lanza y examina sus productos.

Los ejemplos seguirán titulares desde origen hasta puntuación y agregación; después mostrarán cómo esas observaciones entran en el panel. No atribuir una predicción individual al modelo de regresión de forma causal. Mostrar desacuerdos, ausencias y errores junto a ejemplos correctos; no seleccionar únicamente casos que favorezcan un sistema. Las conclusiones permanecerán pendientes hasta revisar resultados reales.

**Vista de auditoría en el frontend (T014)**

Por petición del usuario, frontend.py mostrará la ejecución de la auditoría y sus resultados detallados. Diseño propuesto por la IA:

- Ejecución: seleccionar el CSV y la carpeta de salida, lanzar inspección o auditoría completa, y mostrar progreso, registros leídos, estado final y errores. Permitir abrir informes guardados.
- Resumen: fuente, huella, modo, alcance, totales reconciliados y denominadores. Mostrar por separado el estado de la auditoría y la aptitud para medir sentimiento o asignar sesión bursátil.
- Detalle: tablas filtrables por empresa, fuente, periodo y tipo de incidencia cuando el informe contenga esos desgloses. Mostrar integridad, ausencias, fechas ambiguas, duplicados, posibles republicaciones, vínculos con empresas, cobertura, calidad textual y atípicos. Distinguir métricas exhaustivas, revisiones por muestra y comprobaciones pendientes.
- Evidencia e impacto: consultar las muestras aleatoria y dirigida con sus referencias al original, mostrar el efecto individual y combinado de las reglas y dar acceso a los informes JSON y CSV generados.
- Responsabilidades: backend.py calcula métricas, progreso e impacto; frontend.py presenta sus resultados en CustomTkinter. La interfaz consulta resultados resumidos y páginas de ejemplos para mantener la respuesta durante el procesamiento.

**Selección de tratamientos tras la auditoría (T015)**

El usuario requiere que el frontend ofrezca opciones para decidir qué hacer con cada tipo de incidencia y con casos concretos. Diseño propuesto por la IA:

- Mostrar recuentos, ejemplos y referencias al CSV. Permitir una regla por tipo de incidencia y excepciones por registro o grupo. Señalar conflictos cuando una fila tenga varias incidencias.
- Ofrecer acciones según el caso: conservar y marcar huecos de cobertura; conservar o excluir del análisis de sentimiento un titular ausente; mantener, agrupar o retirar copias exactas del conjunto analítico; revisar posibles republicaciones y conservar las asociaciones legítimas con varias empresas; marcar horas ambiguas o excluirlas de análisis que requieran hora; revisar valores extremos antes de decidir su tratamiento.
- Previsualizar los efectos individuales y combinados con recuentos de registros conservados, marcados y excluidos, y cambios de cobertura por empresa, fuente y periodo. Mostrar decisiones pendientes antes de aplicar el plan.
- Guardar las reglas y excepciones confirmadas junto con la referencia y huella de la auditoría. El backend calcula el impacto y aplica las decisiones. El frontend permite seleccionarlas y revisar sus efectos.

Prioridad vigente T017: para la entrega de un mes, el frontend permitirá ejecutar auditoría, consultar resumen y detalle filtrable, ver ejemplos trazables, elegir reglas por tipo de incidencia, previsualizar su impacto y guardar las decisiones aplicadas. Quedan aplazados el editor sofisticado de excepciones individuales, el acabado visual y las opciones avanzadas. Las propuestas T015 anteriores se conservan como antecedente de alcance ampliado; no obligan a revisar manualmente cada caso ni a construir ese editor en el primer mes. Los conflictos sin regla válida se señalan como pendientes y no se resuelven silenciosamente. Al día 14, si falta un panel validado, simplificar interfaz sin perder informes ni trazabilidad.

### 15.9 Explicabilidad en tres niveles

1. Software: funciones y módulos con entradas, salidas, condiciones, supuestos y ejemplos; instrucciones de ejecución y mapa de dependencias.
2. Medición: diccionario con términos activados, denominadores y negación según regla fijada; FinBERT con checkpoint, tokenización, truncamiento, etiquetas y probabilidades. Las probabilidades no explican su mecanismo interno. Atribuciones de tokens no forman parte del alcance por defecto y requerirían justificar su método y límites.
3. Análisis: definición y escala de variables, coeficientes, incertidumbre, contraste de asimetría y límites observacionales; para Ridge, transformación ajustada en entrenamiento y comparación con la referencia. La magnitud de un coeficiente no es una medida causal ni basta por sí sola para ordenar importancia entre variables correlacionadas.

Todo truncamiento, descarte o transformación relevante deberá ser observable. No registrar únicamente un indicador agregado cuando impida entender de dónde procede el resultado.

### 15.10 Comprobaciones críticas propuestas

T116, revisión del 16 de noviembre de 2026. La auditoría de calidad permanece abierta. Se han reproducido falsos positivos semánticos del catálogo (Amazon como selva y Gap como brecha), aceptación basada en una sola candidata aunque otra empresa del titular no esté cubierta, carga de noticias con hora pendiente sin disposición temporal cuando no se guarda la regla correspondiente, y un IndexError del callback de carga ante estados fallidos/cancelados/bloqueados. También se comprobó la divergencia de pendientes entre Impacto y normalización al consolidar duplicados. Siguen pendientes unificar la mitigación empresarial frente a las alternativas de ticker que solo añaden revisión, fechar los alias de entidades y conservar los insumos efectivos de inferencia por versión. Las cinco suites implementadas pasan; integración sigue sin implementar. La revisión no modifica el método aprobado ni corrige código, y no publica datos reales. Evidencias, límites y propuestas en DIARIO_IA T116. Antes de cerrar P03–P06 se deben corregir y probar estos contratos; la carga técnica en DuckDB no acredita elegibilidad científica.

T117–T119, 16–17 de noviembre de 2026. Cierre de la auditoría de calidad y nuevas decisiones del usuario. La T117 implementó el pipeline secuencial de mitigaciones (5 etapas con ledger por fila, confirmación por huellas sin repetir inferencia, carga que materializa exactamente la evaluación con umbral del 10 % y exclusiones externas a DuckDB), corrigió el IndexError del callback, implementó la suite `integracion` (ya no placeholder) y conservó el catálogo. Las decisiones del usuario del 17 de noviembre cierran los hallazgos: (1) las propuestas de Qwen se aceptan automáticamente — suprime la revisión prevista del vínculo; la validación humana de la sección 7 queda referida a la medición del sentimiento; (2) los homónimos no se desambiguan: el corpus es financiero y la coincidencia léxica de una candidata única se acepta como referencia a la empresa sin Qwen (el atajo conservador se retiró); (3) **todas las noticias se admiten en DuckDB**: la falta de vínculo empresarial ya no excluye — la fila entra sin asignación con motivo informativo en el ledger, y el gate del 10 % se aplica exclusivamente a las exclusiones de calidad (título/texto irrecuperable, fechas sin precisión suficiente, decisiones del usuario, cobertura). Además el ticker de FNSPID (`Stock_symbol`, 24,9 % del original; en la muestra, todas las filas) propone la empresa aunque el titular no la nombre: método `source_ticker` con identidad `source_annotated` (empresa del catálogo si existe en la fecha, entidad `orig:{ticker}` si no; la abstención de Qwen no anula la anotación), lo que eleva el enlace potencial de la muestra a ~100 % de sus filas. El diccionario se amplió con NasdaqTrader (nasdaqlisted + otherlisted; 5.385 símbolos nuevos → catálogo 2026-11-17.1, 6.394 entradas, huella `d87c55a4…`, copia previa conservada; los símbolos como alias se descartaron por casar palabras comunes). SEC sigue bloqueada por su política de acceso automatizado; alternativa pendiente de descarga manual o espejo. La evaluación humana de la sección 7 queda referida a la medición del sentimiento, no al vínculo empresarial. Ver T119 del diario para detalle y suites.



| Área | Comprobación con sentido científico o técnico |
|---|---|
| Identidad y uniones | Claves únicas según granularidad; detectar uniones muchos-a-muchos imprevistas y pérdida de registros |
| Calendario | Casos de viernes, festivo y fin de semana; sesión inicial y vigésima contadas sin desplazamientos |
| Rendimientos | Cálculos sobre precios sintéticos conocidos, tramo 1–20 y ajustes compatibles |
| Disponibilidad | Controles previos conocidos al inicio; ausencia de información futura en predicción |
| Sentimiento | Conservación de claves, etiquetas y puntuaciones válidas; misma muestra para ambos métodos |
| Ausencias | Separación explícita entre cero noticias, neutralidad y dato faltante |
| Particiones | Fechas completas para todas las empresas; ninguna etiqueta cruza fronteras; transformaciones ajustadas solo con entrenamiento |
| Inferencia | Contraste de suma de coeficientes y extracción coherente de incertidumbre según estimador elegido |
| Integración | Recorrido pequeño con datos sintéticos identificados como tales, sin confundirlos con resultados empíricos |
| Explicación | Frontend operativo sobre artefactos de una ejecución identificada y tablas/figuras vinculadas al manifiesto correspondiente |

Son criterios de pruebas futuras, no comprobaciones ya superadas. Priorizar los riesgos de alineación, fuga de información, escalas y uniones frente a pruebas que solo reproduzcan el código.

Comprobaciones adicionales T017: noticias de sábado y domingo que comparten apertura producen una sola unidad empresa–sesión; la trazabilidad permite recuperar sus noticias; las escalas e incrementos del contraste coinciden con el protocolo; la prueba de comprensión humana no se mezcla con la evaluación; ambos puntos de entrada resuelven sus dependencias reales. Todas estas comprobaciones están pendientes de ejecución.

### 15.11 Fases y condiciones de cierre

1. Cerrar diseño y stack; comprobar entorno local. Entregable: configuración de dependencias fijada, instrucciones y diagnóstico de compatibilidad.
2. Verificar acceso y licencia, descargar y conservar el original, y auditar todos sus registros por lotes (T012–T013). La inspección muestral es preliminar, no cierra la auditoría. Entregable: recorrido completo y cuadre verificable, incidencias y cobertura; selección de tratamientos en el frontend, depuración documentada y carga validada en DuckDB (T015).
3. Implementar preparación, calendario y sentimiento. Entregable: salidas trazables sobre una muestra común y comprobaciones críticas superadas.
4. Evaluar la medición prefijada mediante validación humana independiente. Entregable: etiquetas, acuerdo y errores; método principal fijado previamente (T017).
5. Comprobar antes de ejecutar que inferencia, controles y multiplicidad se han fijado al llegar a esta etapa (T018); cerrar también particiones si se activa Ridge. Entregable: especificación versionada antes de examinar resultados de hipótesis y prueba predictiva. La numeración organiza responsabilidades, no retrasa estas decisiones hasta después de la validación humana.
6. Ejecutar y explicar. Entregable: ejecuciones identificadas, resultados completos, recorrido explicativo del frontend y registro de limitaciones y desviaciones.

Pendientes que impiden cerrar toda la especificación: revalidar la compatibilidad del entorno con dependencias inline a partir de la referencia histórica T010; licencia y acceso real a datos; empresas y periodo; calendario y reglas de fechas no bursátiles; referencia de mercado y ajustes; diccionario y checkpoint exactos; negación, agregación y comparabilidad de intensidades; disponibilidad del segundo evaluador; estimador e inferencia con unas diez empresas y ventanas solapadas; controles, particiones y multiplicidad. Ninguno se presenta como resuelto por esta redacción.

### 15.12 Revisión técnica documental · T007 · 9 de noviembre de 2026

La revisión detecta omisiones de contrato y reproducibilidad, no fallos de software ejecutado. Se aclaran en 15.4–15.7 responsabilidades, instalación del paquete, ámbito de claves, zonas horarias, representación de ausencias, muestra común y reutilización de artefactos. Estas aclaraciones técnicas no sustituyen decisiones metodológicas pendientes.

Condiciones adicionales que se deberán cerrar y comprobar antes de ejecutar resultados:

- FinBERT: obtener el mapa de etiquetas desde la configuración del checkpoint, sin suponer el orden de índices; fijar tokenizer, revisión, longitud máxima y truncamiento; usar modo evaluación y sin cálculo de gradientes. Probar que cambiar el tamaño del lote conserva claves y resultados dentro de tolerancia. El modelo clasifica el texto recibido y no se vuelve específico de empresa por añadir una clave; decidir el tratamiento de titulares con varias empresas tras validación lingüística, sin introducir silenciosamente otro modelo.
- Rendimientos: fijar simples o logarítmicos y unidades. Si se eligen simples, `r_1 = cierre_1/apertura_entrada - 1`, `r_20 = cierre_20/apertura_entrada - 1` y `r_1_20 = cierre_20/cierre_1 - 1`; por tanto `(1+r_20) = (1+r_1)*(1+r_1_20)`. No sustituir el tramo por `r_20-r_1`. Verificar coherencia de dividendos y splits; las fórmulas son definiciones condicionales, no aprobación de un tipo de rendimiento.
- Ridge: dividir por fechas de disponibilidad y purgar observaciones cuyo fin de etiqueta cruce la frontera del conjunto siguiente; comprobar los intervalos reales, sin confiar únicamente en un número fijo de filas o en `TimeSeriesSplit`. Todas las empresas de una fecha permanecen juntas. Fijar búsqueda de alpha y selección solo con entrenamiento/validación; imputación, escalado y selección de variables dentro del proceso ajustado en entrenamiento. Reservar prueba final; no reutilizarla para decidir reglas, sistemas o hiperparámetros.
- Inferencia: con unas diez empresas, no asumir que errores agrupados por empresa proporcionan automáticamente inferencia fiable. Justificar el tratamiento de pocos grupos, dependencia entre empresas, solapamiento a veinte sesiones y multiplicidad antes de resultados. Sin resolver esto, la inferencia principal permanece bloqueada; elegir una biblioteca no lo resuelve.
- Validación humana: los titulares de evaluación no se usarán para ajustar reglas de negación, umbrales o agregación y después informar desempeño como si fueran una evaluación independiente. Si se ajustan reglas con anotaciones, separar desarrollo y evaluación y documentar el tamaño efectivo; estrategia y disponibilidad de evaluadores pendientes.
- Información histórica: documentar fechas y corpus conocidos del diccionario y checkpoint frente al periodo de estudio. No presentar el resultado como predicción históricamente ejecutable si no puede descartarse exposición posterior del sistema de sentimiento; distinguir evaluación retrospectiva de disponibilidad histórica. La partición cronológica de Ridge no elimina este riesgo.

No se certifica ausencia de errores ni compatibilidad del stack: no hay datos auditados, entorno fijado ni implementación empírica. La revisión documental reduce ambigüedades y establece condiciones verificables para la implementación.

La revisión independiente confirma además tres decisiones de contrato por cerrar: Panel en formato ancho con objetivos diferenciados o largo con horizonte en la clave; población de filas y ponderación cuando varias fechas comparten apertura, para evitar ponderar accidentalmente más un mismo evento; y política Ridge de intercepto, codificación de empresa y reentrenamiento final. La elección de alpha por variante y horizonte y cualquier reajuste con entrenamiento más validación deberán quedar fijados antes de acceder a prueba, preservando la purga temporal correspondiente. No se selecciona ninguna de estas alternativas mediante esta revisión.

Actualización T017: de los pendientes históricos del párrafo anterior, queda resuelta la agrupación de fechas que comparten apertura: una observación empresa–sesión de entrada. Antecedente T017: seguían pendientes formato de objetivos, población de sesiones y decisiones Ridge. Actualización T018: formato ancho definido técnicamente en 15.20; población de sesiones y decisiones Ridge continúan pendientes, estas últimas solo si se activa el componente secundario. La auditoría completa no garantiza por sí sola aptitud de los datos para la investigación.

### 15.13 Alcance y calendario de un mes · T017

Actualización T018: por decisión del usuario, los pendientes se resuelven según avance la implementación, antes de su etapa consumidora. La tabla temporal es orientativa y no obliga a cerrar toda la metodología la primera semana; prevalece D01–D11 de 15.14.

Ajuste aceptado el 12 de noviembre de 2026 mediante «ajusta con todas estas sugerencias». Objetivo: TFM defendible con análisis principal reproducible, validación lingüística, auditoría completa y frontend funcional acotado. La entrega no depende de confirmar las hipótesis. Se mantiene ejecución local y arquitectura de dos archivos.

El calendario expresa días relativos desde el inicio efectivo del trabajo, no una fecha de inicio o entrega ya confirmada. Supone dedicación regular, acceso a datos utilizables y segundo evaluador disponible. Horas semanales, número efectivo de participantes, fecha de inicio y plazo académico exacto siguen sin confirmar; no se garantiza la terminación por esta planificación.

| Plazo | Entregable verificable | Condición de avance |
|---|---|---|
| Días 1–7 | Entorno ejecutable, acceso y condiciones de uso revisados, auditoría determinista completa, muestra provisional, precios y ventanas viables | Verificar acceso, cobertura y viabilidad de las ventanas. Resolver solo las decisiones que consuma el trabajo de esta etapa y comprobar temprano la disponibilidad de los evaluadores |
| Días 8–14 | Datos depurados en DuckDB, puntuaciones de ambos métodos, anotación humana y panel validado | Ejecución pequeña completa y trazable; comprobaciones críticas superadas |
| Días 15–21 | Análisis principal, intervalos, robustez acotada y tablas definitivas | Decisiones congeladas; ninguna búsqueda de variantes por significación; Ridge solo si queda capacidad tras lo esencial |
| Días 22–26 | Memoria integrada, discusión, figuras y limitaciones | No añadir funcionalidades; introducción y metodología redactándose desde la primera semana |
| Días 27–30 | Reproducción final, correcciones y preparación de defensa | Reservar margen para fallos; no iniciar desarrollos nuevos |

Reglas de reducción de alcance: si al día 7 no hay datos/ventanas viables o no puede justificarse la medición o inferencia, revisar muestra, fuente o alcance antes de producir resultados; no improvisar datos ni declarar auditoría completa si no hay cuadre verificable. Si al día 14 falta un panel validado, aplazar Ridge y las funciones avanzadas del frontend. Incluso con panel validado, Ridge no debe desplazar el análisis principal o la redacción. La exclusión por plazo no depende de resultados predictivos.

No se rebajan para cumplir el calendario la alineación temporal, la validación humana, el tratamiento de dependencia, la conservación de originales ni la trazabilidad. Si falta el segundo evaluador o un requisito científico esencial, declarar el bloqueo y revisar el alcance con el usuario/tutor; no sustituir una revisión independiente por etiquetas automáticas o por precios posteriores.

Fuentes técnicas de apoyo: tarjeta oficial de ProsusAI/finbert (https://huggingface.co/ProsusAI/finbert), documentación de scripts de uv (https://docs.astral.sh/uv/guides/scripts/) y Petersen, Estimating Standard Errors in Finance Panel Data Sets: Comparing Approaches (https://www.nber.org/papers/w11280). Su consulta no constituye una prueba del entorno ni una auditoría del dataset.

### 15.14 Guía del agente y decisiones progresivas · T018

Leer AGENTS.md, secciones 1–9, 15.13 y 15.14–15.25 antes de implementar. Esta guía concreta contratos y entregables; no describe software existente. Las elecciones operativas siguientes son propuestas de implementación concretadas por la IA bajo la petición de desarrollar minuciosamente las especificaciones. Las decisiones científicas no resueltas siguen pendientes y no reciben valores por defecto.

**Decisión del usuario:** «las resolvemos segun avance la implementacion del codigo». Resolver cada pendiente al llegar a su etapa consumidora y antes de observar resultados que pudieran condicionar la decisión. Sustituye la obligación de cerrar toda la metodología durante la primera semana. La descarga y la auditoría no esperan al estimador. Cuando una decisión bloquee, presentar evidencia, alternativas y consecuencias, registrar la elección y continuar; mientras se responde pueden avanzar tareas independientes.

| ID | Decisión | Bloquea | Trabajo independiente permitido |
|---|---|---|---|
| D01 | Fichero, revisión y condiciones de uso | Adquisición/uso de fuente no identificada | Adaptador y fixtures |
| D02 | Codificación, dialecto y mapeo real | Auditoría completa del archivo | Inspección preliminar |
| D03 | Tratamientos y conflictos | Publicación depurada | Auditoría y simulación |
| D04 | Empresas, periodo y población de sesiones | Panel definitivo | Cobertura y almacenamiento válido |
| D05 | Calendario, zonas y disponibilidad | Asignación definitiva a sesiones | Diagnóstico temporal |
| D06 | Precios, benchmark, ajustes y tipo de retorno | Objetivos bursátiles | Auditoría de precios |
| D07 | Revisiones de modelos, tokenización, negación y multiempresa | Puntuación oficial | Adaptadores y pruebas |
| D08 | Agregación, escalas, denominadores y método principal | Agregados/análisis | Puntuaciones nativas con D07 resuelta |
| D09 | Protocolo, muestreo y dos evaluadores | Evaluación humana final | Importador y piloto |
| D10 | Estimador, controles, covarianza, contrastes y multiplicidad | Inferencia | Integridad del panel |
| D11 | Activación Ridge, particiones, alpha y reajuste | Predicción | Ningún desarrollo avanzado obligatorio |

null significa pendiente. No resolver un bloqueo usando valores científicos implícitos. Cambios después de observar resultados crean revisión nueva y declaran ese hecho. No atribuirles carácter preespecificado. Fecha de inicio, dedicación y participantes siguen desconocidos. Los valores operativos pueden ajustarse registrándolos sin nueva confirmación científica.

### 15.15 Organización, rutas y configuración

Solo dos archivos de código. Orden interno de backend.py: PEP 723; imports ligeros; tipos/errores; configuración; manifiestos; adquisición/lector; auditoría; tratamientos; persistencia; calendario/precios; sentimiento; anotación; panel/análisis; exportación; coordinador; CLI y autoverificación. Importar backend no descarga, no crea carpetas, no abre ventanas ni carga modelos. Imports pesados al entrar en su etapa; entrada protegida por if __name__ == '__main__'. Frontend contiene widgets y coordinación, nunca fórmulas científicas.

Raíz del proyecto = Path(__file__).resolve().parent.parent, independiente del cwd. Los CSV fuente viven directamente en `<raiz>/datos/`; la raíz operativa por defecto es `<raiz>/output/`, configurable y registrada. La descarga escribe staging en `output/descargas/` y publica los CSV planos en `datos/`; nombres en colisión reciben un sufijo de huella para no sobrescribir fuentes. Resolver rutas antes de escribir; no sobrescribir originales ni guardar datos en `software/`.

| Ruta | Contenido |
|---|---|
| datos/<archivo>.csv | Original CSV o conversión declarada, a nivel plano; sidecar de procedencia para descargas del backend |
| datos/procedencia.json | Inventario, fuentes, huellas y transformaciones declaradas de los ocho CSV actuales |
| datos/yahoo_exploracion_preliminar.json | Exploración descriptiva original, no auditoría |
| output/originales/<sha256>/ | Originales fuente no CSV adquiridos y verificados |
| output/descargas/<download_id>/ | .part y estado, no consumibles |
| output/auditorias/<audit_id>/ | JSON, índice SQLite y muestras CSV |
| output/planes/<plan_id>.json | Plan confirmado ligado a auditoría |
| output/publicacion.sqlite | Registro de revisiones, revisión activa y coordinación de escrituras entre procesos |
| output/bases/<revision_id>/datos.duckdb | Revisión analítica publicada |
| output/temporales/<run_id>/ | Staging incompleto |
| output/runs/<run_id>/ | Manifiesto, configuración efectiva, logs y referencias |

Reorganización T108: los materiales de pruebas técnicas viven en `<raiz>/pruebas/`, excluida de Git: la muestra y los productos de la prueba real T107 (movidos desde `output/runs/T101-muestra-real-duckdb/`, que conserva ese nombre de carpeta por haberse creado antes de la renumeración) y los guiones de prueba usados en `pruebas/scripts/`. Las rutas absolutas registradas en manifiestos y en el registro de publicaciones describen la ubicación de origen; tras el traslado siguen verificándose por huella, que es su identidad. No añadir más material de prueba al repositorio.

Reorganización T109: por petición del usuario se borraron todos los artefactos de pruebas anteriores (la carpeta `pruebas/` completa, las inspecciones y simulaciones nombradas por huella, los pilotos T080, T081, T082 y T084, la verificación de 5.000 de T088, el diagnóstico y la auditoría de la muestra T107). Se conservan la auditoría completa T088, el manifiesto de adquisición FNSPID y el `.gitkeep`. La muestra derivada de 20.000 registros quedó como `<raiz>/20000.csv` (huella `583107d5…`, idéntica a la de T107), excluida de Git, reconocida por la interfaz con el mapeo y formato de FNSPID y alcance «Archivo completo» para la prueba e2e del usuario. Los pilotos T080–T084 solo sobreviven como registros numéricos en el diario y el maestro.

Reorganización T074: FNSPID se movió a `datos/All_external.csv` con huella intacta. Los siete XZ originales de Yahoo se convirtieron a CSV con cabecera común de 169 columnas y se verificaron sus 70.974 registros antes de eliminar la jerarquía `trabajo/`. Las listas y objetos se guardaron como JSON válido en celdas; los 30.726 valores no finitos se convirtieron a NULL conforme al tratamiento previsto para DuckDB en T070. `datos/procedencia.json` conserva huellas comprimidas originales, salidas, fuente, licencia declarada y tratamiento; `datos/yahoo_exploracion_preliminar.json` conserva el informe. Se mantiene `output/runs/.gitkeep` y el manifiesto de adquisición FNSPID, que documenta la ruta de la adquisición original. La conversión no es una auditoría P03 ni valida licencia de los artículos.

Son artefactos, no archivos de código adicionales. JSON de configuración es evidencia generada, no archivo externo de configuración del proyecto. No añadir TOML, notebooks, pyproject o lockfiles. Excluir datos, bases, pesos, cachés y productos voluminosos de Git al implementar. No eliminar resultados anteriores automáticamente.

Dataclasses y Enum para contratos. Path para rutas; date para sesiones; datetime con zona solo para instantes conocidos; recuentos int no negativos; cálculos float finitos. Desconocido None/NULL. No compartir DataFrames mutables entre UI y worker.

| Tipo | Campos mínimos |
|---|---|
| SourceSpec | source_id, uri, revision?, filename, license_evidence?, expected_size?, expected_sha256? |
| InspectionConfig | encoding?, delimiter?, quotechar?, escapechar?, doublequote?, header?, column_map?, sample_limit; las opciones ausentes se exploran con una muestra acotada |
| CsvSpec | encoding, delimiter, quotechar, escapechar?, doublequote, header, column_map |
| AuditConfig | csv:CsvSpec, mode:inspection/full, batch_size, seed, sample_per_stratum, max_field_chars, sample_limit? |
| Decision | id, status:pending/resolved, value:JSON/null, reason, source, resolved_at? |
| StudyConfig | schema_version, decisions:dict[str,Decision], technical; validar claves reconocidas |
| ExecutionContext | run_id, output_dir:Path, cancel_event:threading.Event, emit:Callable; sin widgets |
| ArtifactRef | path:Path, sha256, schema_version, producer_run_id, status:complete/partial |
| StageResult | run_id, status, artifacts, warnings, blockers; referencias, no tablas completas |
| Filters | company_id?, source?, date_from?, date_to?, issue_code?, severity? |
| Page | columns, rows limitadas, total, offset, limit |

? indica nullable. Tipos de IDs/texto str, colecciones tuple/list/dict, tamaños int y flags bool. Iniciales técnicos ajustables: lectura 10 000 registros/lote; UI 200 filas, máximo 1 000; sondeo 100 ms; 5 eventos de progreso/s; muestra de auditoría 20 por estrato año–fuente. No son tamaños de muestra científica. Semilla explícita, no reloj. sample_limit solo en inspección. Límite de campo superado genera incidencia/error, nunca truncamiento silencioso. Medir recursos y disco con lote pequeño antes de procesamiento completo.

### 15.16 API, estados y manifiestos

Definir las siguientes funciones en backend.py, con precondiciones, productos e invariantes documentados. Plan e ImpactReport se detallan en 15.19. UI y CLI usan la misma API.

    validar_configuracion(stage: str, config: StudyConfig) -> tuple[str, ...]
    descargar_original(source: SourceSpec, work_root: Path, ctx: ExecutionContext) -> StageResult
    inspeccionar_csv(csv_path: Path, config: InspectionConfig, ctx: ExecutionContext) -> StageResult
    auditar_noticias(csv_path: Path, output_dir: Path, seed: int, *, config: AuditConfig, ctx: ExecutionContext) -> StageResult
    consultar_incidencias(audit: ArtifactRef, filters: Filters, offset: int, limit: int) -> Page
    simular_tratamientos(audit: ArtifactRef, plan: Plan, ctx: ExecutionContext) -> ImpactReport
    confirmar_plan(plan: Plan, impact: ImpactReport, ctx: ExecutionContext) -> ArtifactRef
    cargar_datos_validados(audit: ArtifactRef, plan: ArtifactRef, config: StudyConfig, ctx: ExecutionContext) -> StageResult
    preparar_calendario_y_precios(database: ArtifactRef, config: StudyConfig, ctx: ExecutionContext) -> StageResult
    puntuar_noticias(database: ArtifactRef, config: StudyConfig, ctx: ExecutionContext) -> StageResult
    preparar_anotacion(database: ArtifactRef, config: StudyConfig, ctx: ExecutionContext) -> StageResult
    importar_anotaciones(database: ArtifactRef, csv_path: Path, batch: ArtifactRef, config: StudyConfig, ctx: ExecutionContext) -> StageResult
    evaluar_anotaciones(database: ArtifactRef, batch: ArtifactRef, config: StudyConfig, ctx: ExecutionContext) -> StageResult
    construir_panel(database: ArtifactRef, config: StudyConfig, ctx: ExecutionContext) -> StageResult
    ejecutar_analisis(panel: ArtifactRef, evaluation: ArtifactRef, config: StudyConfig, ctx: ExecutionContext) -> StageResult
    exportar_resultados(result: StageResult, ctx: ExecutionContext) -> StageResult
    verificar_sistema(suite: str) -> int

En auditar_noticias exigir seed == config.seed. El parámetro output_dir identifica carpeta de auditoría; ctx.output_dir identifica directorio de ejecución/manifiesto. Cada ejecución de datos lo reserva en exclusiva; un directorio existente devuelve E_RUN_EXISTS y conserva el manifiesto previo. confirmar_plan corresponde a una acción del usuario en UI/CLI, no a una aprobación externa adicional.

Estados: pending → running → succeeded/failed/cancelled/blocked; interrupted para ejecución abandonada detectada al reiniciar. blocked incluye decisiones faltantes. Inspección succeeded con scope=sample no equivale a auditoría completa. Aptitud separada para sentimiento y tiempo: eligible/ineligible/conditional/unknown.

manifest.json: schema_version, run_id, stage, status, scope, started_at, finished_at, input_artifacts, effective_config, config_sha256, code_sha256, git_commit, git_dirty, dependencies, device, seed, outputs, counts, warnings, errors, decisions. JSON UTF-8 sin NaN/Infinity; instantes de ejecución UTC ISO 8601, sin convertir fechas de noticias sin zona a UTC. Hash de configuración con JSON canónico, claves ordenadas, separadores fijos y versión de serialización. No excluir reglas científicas del hash.

Escribir temporal en misma carpeta, cerrar y reemplazar atómicamente. succeeded solo después de verificar productos/hashes. Caída entre publicación y manifiesto requiere comprobación antes de reutilizar. Reuso exige mismas entradas, reglas, código y dependencias relevantes; conservar referencia al productor real. Cambios invalidan descendientes, no borran histórico.

Errores mínimos: E_CONFIG_PENDING, E_SOURCE_CHANGED, E_CSV_STRUCTURE, E_ENCODING, E_DISK_FULL, E_DATABASE_LOCKED, E_REVISION_STALE, E_PLAN_STALE, E_INVARIANT, E_MODEL_LOAD, E_CANCELLED. Incluir etapa, mensaje, referencia de origen y acción sugerida. No ocultarlos con resultados vacíos. Logs separados de UI y sin tokens/secretos.

Estado T049: la auditoría guarda un registro de publicación junto a sus productos. Un reintento con el mismo ID y configuración recupera un manifiesto en ejecución tras verificar los productos y el origen. La CLI permite indicar --run-id.

Estado T050: recuperar la publicación exige los cinco productos, sus huellas, alcance y estado coherentes, además de verificar la procedencia de muestras también en el reintento. Un fallo inicial de escritura permite reintentar si el directorio recién creado está vacío.

### 15.17 Descarga, lectura CSV e identidad

Descargar en streaming a .part, contando bytes y SHA256. Verificar tamaño/hash esperado si existen; hash local no equivale a autenticidad certificada por proveedor. Timeouts y máximo tres intentos transitorios con cancelación; no reintentar 401/403/404 silenciosamente. Sin tamaño remoto, progreso indeterminado. MVP sin reanudación automática parcial: nuevo intento identificado. Verificar integridad de original ya existente antes de reusar. ZIP: destinos resueltos dentro de carpeta autorizada, límites de extracción y espacio disponible.

CSV local de solo lectura; registrar tamaño/mtime antes/después y comprobar hash antes de carga definitiva. Si cambia, invalidar ejecución. No identificar archivo solo por nombre.

Usar csv.reader con newline='', strict=True, dialecto explícito y decode estricto (T019: sin strict=True V05 puede aceptar silenciosamente comillas abiertas). No split(',') ni descarte silencioso de filas. Leer como texto; NA/N/A/NULL solo son ausencias según política por columna, nunca globalmente: preservar tickers legítimos. Pandas/PyArrow pueden transformar lotes interpretados.

record_ordinal comienza en 1 después de cabecera e incluye registros delimitados con cardinalidad incorrecta. line_start/line_end son líneas físicas, con soporte multilineal. source_row_id = source_sha256 + ':' + record_ordinal, estable por lote. Comillas sin cerrar: localizar tramo desde última frontera fiable y declarar cobertura desconocida; no saltar una línea suponiendo una fila. Mapeo/cabecera obligatoria ausente bloquea controles de campos. La inspección acepta opciones parciales y propone codificación, dialecto y mapeo con evidencia y ambigüedades explícitas. Un corte muestral no cuenta como error de delimitación si interrumpe un registro. La auditoría completa exige un CsvSpec confirmado en D02. Nunca promover automáticamente una sugerencia ambigua.

Cuadre: records_delimited = records_parsed + records_rejected. Parsed incluye filas con problemas semánticos y estructura correcta; rejected son registros delimitados incompatibles con esquema. Líneas físicas, cabecera y líneas vacías separadas; si parser omite vacías, no contarlas como registros interpretados. Cabeceras repetidas se marcan. audit_complete exige EOF real, cuadre y cero tramos desconocidos.

source_row_id = origen; content_hash = igualdad bajo regla versionada; news_id = noticia canónica del plan; company_id distinto de ticker. Hash exacto sobre JSON canónico de todos los campos, preservando caso/espacios; igualdad de campos, no de bytes físicos. Titular normalizado solo genera candidatos; no autoriza eliminar vínculos empresariales.

Implementación inicial T028: CLI `descargar` e `inspeccionar`, y autoverificación `verificar --suite fuente`. La inspección lee hasta 1 MiB y compara delimitadores candidatos. La codificación no confirmada y el dialecto propuesto requieren revisión en D02. La adquisición conserva los bytes recibidos, incluso para un ZIP. La extracción ZIP queda pendiente.

Corrección T030: la adquisición HTTP exige estado 200 sin Content-Range. Original y procedencia se publican juntos bajo `trabajo/originales/<sha256>/publicados/<nombre>/`; en una reutilización se comprueba el hash y se conserva el productor registrado, referenciándolo como entrada en el nuevo manifiesto. Las copias de la estructura anterior se conservan; una nueva adquisición verificada publica su propia copia con procedencia. Inspección y lector omiten registros físicamente vacíos al buscar la cabecera o primera fila, conservando la numeración de líneas físicas.

Corrección T032: una lectura HTTP fragmentada incompleta consume un intento y el agotamiento devuelve E_DOWNLOAD con manifiesto fallido. El lector ubica un registro indelimitable en la línea física donde empezó, aun tras líneas vacías. Para reutilizar un original se verifica su hash y el manifiesto del productor. La procedencia guarda la ruta de ese manifiesto; para la procedencia T030 se busca por run_id en la carpeta de ejecuciones del contexto. Si el original publicado es íntegro y el manifiesto compatible sigue en running sin salidas, reconstruir su salida y finalizarlo antes de devolver la referencia reutilizada. Si no se puede verificar o recuperar, devolver E_SOURCE_CHANGED.

Adquisición real T040 (complementa 15.17): `Zihan1004/FNSPID/Stock_news/All_external.csv`, revisión Hugging Face `bf9189c41527198897d1af3e17b1a0095279fc45`, 5.731.397.037 bytes, SHA256 `5d4c018036bd82ca821da71b7a9c0c7db3289642e0fc6f897ea69f4a0c5135c3`. Descargado mediante el backend con HTTP real y coincidencia de tamaño/huella esperados. Original bajo `trabajo/originales/<sha256>/publicados/All_external.csv/datos/All_external.csv`; manifiesto productor `output/runs/56df4ab0d4134b20a805e33b64a388c6/manifest.json`. La API de Hugging Face no declara SPDX; se consultó el README de `https://github.com/Zdong104/FNSPID_Financial_News_Dataset`, cuya nota de 24/07/2025 permite uso de investigación. Evidencia registrada, no dictamen jurídico ni decisión de redistribución. La selección del archivo menor es una decisión técnica de la IA para esta prueba, no la selección definitiva del estudio.

Reorganización T071: el CSV anterior se movió íntegro a `trabajo/csv_originales/<sha256>/publicados/All_external.csv/datos/All_external.csv`; su huella permanece idéntica. La referencia anterior describe la ubicación inicial al descargarlo.

Lectura real T040: UTF-8, coma, comillas dobles y cabecera; mapeo `Date→date`, `Article_title→title`, `Stock_symbol→ticker`, `Publisher→source`, `Article→body`; resto de columnas conservadas. Formato observado `%Y-%m-%d %H:%M:%S %Z`. D01 y D02 quedan concretados para la prueba de este archivo, sin confirmar aptitud del conjunto entero. `Publisher` se conserva como etiqueta de origen sin validar: contiene nombres de autores y no acredita una fuente editorial. UTC/GMT explícitos se reconocen; medianoche sigue siendo ambigua. No se ha resuelto D05.

Adquisición exploratoria T070: conjunto `luckycat37/financial-news-dataset` en Hugging Face, revisión fijada `6d997eb7c8293502ac3533fe559285531f5c3619` (18/03/2025), derivado de artículos de finance.yahoo.com. Siete ficheros XZ (2017–2023), 105.919.076 bytes comprimidos; SHA256 individual y tamaño contrastados con la API del repositorio. Conservados inmutables en `trabajo/originales/c325209462484be9c4acaed9ac82c642d228a1b702ff9ea15feefe8ef669d454/`; el identificador es SHA256 del inventario ordenado de nombres/tamaños/huellas. La ficha declara CC BY-NC-SA 4.0 y no comercial; la descarga no valida los derechos de los artículos de terceros ni es dictamen legal.

Exploración preliminar T070, no auditoría: lectura de los siete arrays JSON completos (70.974 objetos; 2017:403, 2018:407, 2019:1.588, 2020:1.855, 2021:20.706, 2022:21.204, 2023:24.811). Titular, cuerpo, fecha, URL, dominio, idioma y ticker(s) mencionados presentes en todos; cuerpo mediano 4.323 caracteres. La ficha y el README afirman 51.272 noticias: exactamente 51.272 filas contienen un ticker mencionado y 19.702 contienen varios, por lo que se registra discrepancia pendiente de aclarar, no corrupción probada. Los tickers son 49 distintos; 19.702 filas (27,8 %) tienen más de un ticker mencionado. Todos los `date_publish` son timestamps sin zona, pese a que la ficha describe fecha UTC. Ninguna URL exacta repetida; 758 pares titular normalizado–timestamp iguales son candidatos para revisión de duplicidad, no eliminación. Hay 30.726 valores numéricos no finitos aceptados por el lector JSON tolerante; 30.706 ocurren como `NaN` en `related_companies`, además de 20 campos de precio. Una copia estricta para análisis/DuckDB deberá convertirlos a NULL, sin tocar el original.

La descarga incluye columnas precomputadas de sentimiento/emoción y precios anterior, contemporáneo y posterior; no deben usarse como etiquetas ni objetivos del estudio. `mentioned_companies` es mención explícita y `related_companies` relación industrial según la ficha; ninguno determina el sujeto semántico del titular. El único dominio registrado es finance.yahoo.com. Informe reproducible: `trabajo/descargas/yahoo-finance-exploracion/6d997eb7c8293502ac3533fe559285531f5c3619/exploracion_preliminar.json`. No se ha seleccionado como sustituto de FNSPID, aplicado tratamiento, revisado licencia de origen ni ejecutado auditoría P03.


### 15.18 Auditoría completa y muestras

T102. La auditoría exige un titular mapeado. Si no existe columna de ticker, registra la ausencia para las filas interpretadas. Al seleccionar otro CSV, la interfaz descarta la auditoría, las decisiones y el impacto de la sesión anterior. Abrir un manifiesto muestra el identificador en Decisiones.

T088. Auditoría completa de FNSPID terminada sobre el original `datos/All_external.csv`. El manifiesto en `output/runs/T088-fnspid-completo/manifest.json` registra éxito y cinco productos. Se delimitaron e interpretaron 13.057.514 filas sin rechazos y se verificaron 15.421 copias exactas. Hubo 3.557.586 candidatas por repetición de titular, 4.455.866 medianoches ambiguas, 9.804.627 tickers ausentes, 11.809.202 cuerpos ausentes y un titular ausente. La incidencia de comprobación empresarial cubre los 13.057.513 titulares presentes. Las coincidencias de titular no acreditan republicación ni autorizan borrar datos. Los 2.131.051 intervalos provisionales usan días del calendario fuente. La cobertura sigue desconocida y requiere una referencia. Quedan pendientes precisión independiente, umbrales de longitud y volumen, catálogo histórico y plan de tratamiento. Se cerró la ejecución de auditoría. No se publicaron datos en DuckDB.

**T088 · Evidencia y cierre de la ejecución.** La ejecución previa de 5.000 registros fue una comprobación muestral. La ejecución completa procesó el original con UTF-8, separador coma, mapeo FNSPID y semilla 42 en 2 h 17 min 25 s. El manifiesto y el informe consignan la huella del CSV original. Se reabrió el manifiesto, se cotejó la huella SHA256 de cada uno de los cinco productos y se comprobó que los desgloses suman el total de filas. La consulta paginada de papel empresarial devolvió el recuento esperado. Pasó la suite interna de auditoría.

| Producto en `output/runs/T088-fnspid-completo/auditoria/` | Uso |
|---|---|
| `audit.sqlite` | Índice consultable para rastrear la fila original, sus incidencias y su grupo exacto |
| `informe_auditoria.json` | Recuentos, denominadores, alcance y controles pendientes |
| `muestra_aleatoria.csv` | Muestra reproducible para revisión por año y etiqueta de origen |
| `muestra_incidencias.csv` | Ejemplos para revisar cada tipo de incidencia |
| `desgloses.csv` | Recuentos y ausencias por año, etiqueta de origen y ticker original |

**Lectura de los resultados.** Hay 13.042.093 filas distintas tras descontar las 15.421 copias exactas. Las 45.954.777 incidencias se solapan y no equivalen a filas defectuosas. En particular, «papel empresarial sin verificar» indica que la revisión sigue pendiente. En 9.030.871 filas (69,16 %) falta la etiqueta de origen. Los desgloses por fuente deben conservar esa categoría. La medianoche ambigua requiere una decisión sobre disponibilidad y los intervalos observados no confirman huecos de cobertura.

**Siguiente paso acordado.** Revisar las muestras de incidencias y cerrar las reglas globales en Impacto. El catálogo histórico, la revisión del papel empresarial, los controles de extremos y la confirmación del plan siguen pendientes. T088 completó la ejecución de auditoría sin aplicar tratamientos, consultar Qwen ni cargar datos en DuckDB. Yahoo permanece como fuente complementaria para auditar por separado.

Índice de auditoría en SQLite estándar, audit.sqlite; no es la base analítica ni modifica el destino DuckDB de datos validados. Tablas de filas mínimas, incidencias y grupos exactos; índices por origen/hash/filtros, transacciones por lote. No almacenar todos los titulares/IDs en un set en RAM.

Incidencia: audit_id, source_row_id, code, field, severity:info/warning/error, evidence, rule_version. PK compuesta audit_id+source_row_id+code+field; field vacío para problema de fila. Una fila admite varias incidencias; contar afectadas por IDs distintos.

Incidencia de cobertura: entidad separada identificada por audit_id, tipo e ID de entidad (empresa validada o ticker observado), fuente (incluido un valor explícito para desconocida), intervalo [inicio, fin) y código. Conservar estado, evidencia, versión de la regla y unidad/denominador cuando sea medible. No requiere source_row_id. El informe y consultar_incidencias permiten consultar cada granularidad de forma paginada con filtros compatibles. Un intervalo sin filas sigue siendo consultable; con evidencia insuficiente se marca como unknown.

| Código | Detección | Consecuencia inicial |
|---|---|---|
| TITLE_MISSING | Titular vacío bajo regla de espacios | No puntuable |
| BODY_MISSING | Cuerpo ausente si existe columna | Informativo, no excluye titular válido |
| DATE_INVALID | Fecha incompatible con formatos aprobados | Sin sesión definitiva |
| TIME_AMBIGUOUS | Hora/medianoche/zona sin fiabilidad | Condicional, no inventar hora |
| TICKER_MISSING / TICKER_UNVERIFIED | Ausencia o referencia insuficiente | No inventar identidad |
| ROW_EXACT_DUPLICATE | Todos los campos iguales a otra fila ya registrada (índice de hashes) | Grupo; retirar solo mediante plan |
| TITLE_REPEAT_CANDIDATE | Coincidencia normalizada | Revisar, no eliminar |
| TEXT_HTML / TEXT_ENCODING_SUSPECT | Regla determinista versionada | Conservar y marcar |
| TEXT_LENGTH_EXTREME / VOLUME_SPIKE | Umbral explícito | No eliminar automáticamente |
| COLUMN_COUNT_INVALID | Registro delimitado con campos incorrectos | Rechazo estructural trazable |

Documentar controles ejecutados/no aplicables/pendientes. Cobertura por ticker observado rotulada como provisional. Desgloses año/fuente/ticker, ausencias y concentración. Hueco no prueba cero noticias: no_news/coverage_gap/unknown según evidencia; sin referencia, unknown. Cada métrica incluye numerador, denominador y población; denominador cero produce null. Duplicados entre primer/último lote se resuelven en disco y se confirma igualdad de campos ante hash igual, evitando fusionar colisiones.

Muestreo hash_bottom_k_v1: prioridad SHA256 del JSON canónico [seed,stratum,source_row_id]; k menores por año–fuente, desempate source_row_id; ausencias como estrato explícito. Independiente del lote; selección en SQLite si exceso de estratos. Dirigida: primeras k evidencias por código/ordinal, rotulada no aleatoria. No extrapolar prevalencias de dirigida. No usar estos tamaños como protocolo de anotación humana.

Productos: informe_auditoria.json, audit.sqlite, muestra_aleatoria.csv, muestra_incidencias.csv y hashes. Informe con scope, EOF, parser, cuadre, filas/incidencias, denominadores, cobertura de controles y aptitudes. Inspección usa contrato idéntico con audit_complete=false y no habilita carga final completa.

Política T068 para TICKER_MISSING: el nombre de empresa extraído del titular es únicamente un candidato, nunca una identidad confirmada por similitud textual. Proponer su contraste contra un catálogo versionado de alias empresariales, con fechas de vigencia e identificador estable de empresa. Asignar automáticamente solo una coincidencia única que supere validación documental independiente; si el titular menciona varias empresas, la coincidencia no es única o el catálogo no aporta evidencia, mantener sin asignar. No usar cotizaciones o rendimientos posteriores para resolver identidad. El ticker histórico se deriva de la asignación empresa–instrumento y su vigencia, no se inventa desde el texto. La asignación manual requiere fuente verificable, motivo, responsable y versión. Conservar el ticker original y la fila fuente.

Propuesta T069 para la relación semántica: el diccionario/catálogo solo detecta menciones y alias candidatos; no prueba qué entidad es sujeto de la noticia ni si otra se menciona como rival, contraparte o comparación. La revisión debe identificar spans de entidades y asignar a cada mención un papel explícito (sujeto principal, actor/contraparte, comparación/competidor u otro/indeterminado), con evidencia del titular. Un extractor supervisado o LLM podría proponer esos papeles; el LLM es una alternativa por evaluar, no requisito ni decisión aprobada. Como los titulares son breves y a menudo carecen de contexto, no autoasignar en casos ambiguos: revisión humana o estado sin resolver. Si se evalúa LLM, preferir ejecución local por el límite del proyecto, fijar modelo/revisión/prompt, salida estructurada y confianza calibrada, medir precisión y cobertura en una muestra adjudicada por personas y reportar desacuerdos. No convertir confianza verbal del modelo en validación ni usar datos de mercado posteriores. Sin evaluación, todos los papeles semánticos generados por modelo son candidatos.

#### 15.18.1 Controles de calidad y casos límite · T022

Marco de referencia: [Government Data Quality Framework](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework) y [documentación de csv de Python](https://docs.python.org/3/library/csv.html). La revisión aplica las seis dimensiones al uso previsto. La auditoría completa acredita recorrido y reconciliación. La aptitud se evalúa por uso y puede quedar desconocida.

| Dimensión | Comprobación exigida |
|---|---|
| Completitud | Medir nulos por campo y distribución por fuente, periodo y ticker. Declarar qué población se puede verificar y distinguir huecos de periodos sin noticias |
| Unicidad | Claves de origen únicas, duplicados exactos con evidencia y candidatos editoriales separados. Mantener vínculos empresa–noticia legítimos |
| Consistencia | Reconciliar original, auditoría, simulación y carga por granularidad. Validar relaciones, elegibilidad y procedencia |
| Oportunidad temporal | Distinguir fecha de publicación, disponibilidad e ingesta. Registrar la precisión y los supuestos de zona. Verificar calendario solo cuando esté resuelto |
| Validez | Comprobar esquema, formatos y valores permitidos. Preservar el dato original y señalar fallos por campo |
| Exactitud | Comparar con evidencia independiente cuando exista. Registrar fuente y cobertura de verificación. Un dato válido en formato puede seguir sin verificar |

**Lectura y estructura.** Tratar archivo de cero bytes, cabecera sola y archivo con cero filas útiles como estados distintos y visibles. La cabecera sola puede tener recorrido completo con cero registros, pero no se activa como revisión analítica vacía. Si tras aplicar un plan queda cero material elegible para un uso, informar ese resultado. Si quedan cero filas analíticas publicables, conservar la revisión activa anterior. Admitir BOM solo según codificación confirmada y tratarlo exclusivamente al inicio. Comprobar cabeceras vacías, duplicadas y colisiones tras el mapeo antes de construir diccionarios; bloquear mapeos ambiguos. Separar columnas extra, filas cortas y saltos de línea entre comillas. Una última fila válida sin salto final cuenta como registro. Ante bytes inválidos, error de delimitación o límite de campo que impida delimitar, identificar el tramo, declarar auditoría incompleta y conservar el original. Las filas cortas o largas con frontera fiable se contabilizan como rechazos localizados.

**Semántica y representatividad.** Conservar texto original, símbolos, ceros iniciales y Unicode. Aplicar reglas por columna para distinguir vacío, espacios y marcadores de ausencia; conservar valores literales válidos. Marcar HTML, caracteres de control o texto sospechoso sin corregir a ciegas. Rechazar fechas imposibles y tratar formatos día/mes ambiguos, offsets contradictorios y horas ambiguas o inexistentes por cambio horario mediante evidencia o estado desconocido. Medianoche explícita y hora imputada solo se distinguen si lo permite la fuente. Comparar cobertura antes/después por estrato, con grupo desconocido visible. Advertir si el plan elimina un estrato entero o concentra pérdidas. La exclusión por calidad se justifica por el dato y el uso, sin consultar rendimientos posteriores.

**Medición y publicación.** Cada control declara versión, población, recuento, denominador, resultado y motivo de ausencia de evidencia. No usar porcentajes de muestras como si fueran exhaustivos. Priorizar por impacto en el uso y alcance, conservando el recuento de filas únicas aparte del de incidencias. Aplicar controles de integridad como bloqueos y mostrar pérdidas de cobertura como advertencias para la decisión del usuario. No inventar umbrales estadísticos universales. Antes de publicar, verificar claves, relaciones, procedencia, elegibilidad por uso y cuadre contra el plan confirmado. Ante cancelación, fallo de disco o validación fallida, no activar staging. Repetir un plan idéntico para el mismo origen y versiones debe devolver o reconstruir la misma revisión lógica sin duplicar registros.

Estado T033: API auditar_noticias y CLI auditar requieren confirmación explícita de D02 para el CSV de entrada. El mapeo admite campos canónicos title, body, date, ticker y source; las fechas usan solo formatos configurados. El índice conserva filas y procedencia, rechazos delimitados e incidencias, con agrupación exacta contrastada por campos y muestreo determinista. Los cuatro productos se publican juntos en una subcarpeta auditoria. Los tramos indelimitables generan productos parciales y ejecución fallida. audit_complete certifica el recorrido y cuadre; la aptitud analítica sigue desconocida. Pendientes desglose completo de ausencias, candidatos editoriales, extremos y volumen, intervalos de cobertura y consulta paginada.

Corrección T035: la auditoría exige las columnas canónicas title y ticker tras el mapeo confirmado. Una repetición exacta de la cabecera original conserva ordinal y campos, cuenta como rechazo HEADER_REPEATED y queda fuera de la muestra aleatoria. Los formatos de fecha sin año mantienen el estrato de año desconocido y usan un año bisiesto auxiliar solo para validar el calendario. Un dialecto inválido devuelve E_CSV_DIALECT. Ante un error de decodificación el lector conserva los registros completos previos e indica el inicio del registro afectado.

Corrección T037: una respuesta HTTP con menos bytes que Content-Length se reintenta hasta el límite habitual de tres intentos. La inspección admite únicamente codificaciones de texto. La auditoría exige tamaños enteros de lote y muestra y conserva por separado la semilla configurada y la solicitada. Una configuración no representable en JSON estricto termina con E_CONFIG y registra configuración efectiva y huella como null.

Corrección T039: un puerto HTTP(S) explícito debe estar entre 1 y 65535. Un puerto inválido se rechaza antes de abrir la conexión y la ejecución termina en failed con E_INPUT. La inspección exige sample_limit entero entre 1 y 1000; fuera de ese contrato termina en failed con E_CONFIG.

Ampliación de P03 en T040 (complementa 15.18): candidatos por NFKC, casefold y espacios normalizados, sin deduplicación automática; ausencias por campo con marcadores explícitos por columna y preservación de tickers literales como NA; controles HTML/caracteres de sustitución o control en titular y cuerpo; concentración y desgloses año–etiqueta de origen–ticker. Las incidencias se cuentan por filas distintas, separando su número de evidencias por campo. Longitud del titular y volumen por día civil de origen requieren umbrales positivos explícitos, quedan pendientes si no se configuran y no activan exclusiones. El denominador de volumen incluye solo registros con día interpretable; una fecha parcial o declarada ausente no genera días imputados.

Cobertura T040: SQLite conserva extensiones observadas, huecos interiores y ventanas solicitadas mediante `CoverageWindow`; todos quedan `unknown`, con ticker observado provisional, fuente desconocida explícita, límites [inicio, fin), unidad y denominador externo desconocido. Los huecos incluyen fines de semana y no prueban falta de noticias ni equivalen a sesiones bursátiles. La exactitud e identidad empresarial requieren contraste externo pendiente. `consultar_incidencias` y CLI `incidencias` consultan filas o cobertura, con paginación de hasta 1.000 resultados, filtros parametrizados y orden estable. La primera consulta verifica SHA256; una caché de ocho verificaciones por proceso reutiliza el resultado mientras ruta, huella esperada, identidad del archivo, tamaño y mtime no cambien. No protege frente a alteraciones deliberadas que falsifiquen esos atributos.

Escala T040: perfiles acumulados por lotes y almacenados en SQLite. El JSON muestra hasta 1.000 estratos, indicando total y truncamiento; el nuevo quinto producto `desgloses.csv` conserva todos los grupos, además de la tabla `profiles`. Índices específicos de cobertura y filtros. Algunas sentencias SQL largas solo atienden cancelación al volver al código Python; no se declara validación de cancelación inmediata a escala completa.

Muestras T040: `AuditConfig.input_scope=sample` exige huella del original padre y método de selección declarados; manifiesto e informe indican `sample`, referencias de salida `sample`, `audit_complete=false`, incluso con EOF del derivado. Un error de parser sigue produciendo artefactos parciales y ejecución fallida. La prueba vigente `output/runs/T040-muestra-100000-validada/` usa los primeros 100.000 registros, semilla 42 para las muestras internas de auditoría y procedencia en `trabajo/pruebas/T040/`. No es muestra aleatoria del original ni habilita carga final. Se observan 0 rechazos estructurales, 20.734 candidatos de titular repetido, 96.314 horas ambiguas y cuerpo ausente en los 100.000 registros; cifras limitadas a ese tramo, sin extrapolación. No se han aplicado umbrales de extremos/volumen a datos reales ni tratamientos. Pendientes: recorrido completo de All_external.csv, validación de las referencias externas y etapas P04–P12.

Verificación T066: se recorrieron directamente todas las filas de `trabajo/pruebas/T040/primeros_100000.csv` con `csv.DictReader`, sin modificar el archivo. Las 100.000 filas tienen `Article_title`, `Url`, `Stock_symbol`, `Date` y `Publisher` no vacíos; `Article`, `Lsa_summary`, `Luhn_summary`, `Textrank_summary` y `Lexrank_summary` están vacíos en las 100.000. La huella SHA256 `3686548f724dde97e280c02bda034a87e243e837948c84bdc54d80065f23628a` coincide con el archivo de origen declarado en el informe T045, que registra 100.000 filas interpretadas y cero rechazos. Esto caracteriza la muestra inicial, no el original completo.

Recorrido completo del original T067: lectura streaming en UTF-8 estricto con `csv.reader(strict=True)`, separador coma y comillas dobles; archivo de 5.731.397.037 bytes, SHA256 `5d4c018036bd82ca821da71b7a9c0c7db3289642e0fc6f897ea69f4a0c5135c3`, coincidente con su identificador de origen. Se interpretaron 13.057.514 registros; cero errores de parseo, cero filas vacías y cero anchos distintos de las 11 columnas. Recuentos no vacíos: `Article_title` 13.057.513; `Article` 1.248.312 (9,5601 %); cada resumen (`Lsa_summary`, `Luhn_summary`, `Textrank_summary`, `Lexrank_summary`) 0; `Stock_symbol` 3.252.887 (24,9120 %); `Url` 13.056.828 (99,9947 %); `Publisher` 4.026.643 (30,8377 %); `Author` 1.186.315 (9,0853 %); `Date` 13.057.514. Es un recorrido estructural y de presencia de campos, no la auditoría sistemática completa P03: no calcula aquí todos los duplicados, incidencias temporales, concentraciones ni tratamientos, y no crea un índice ni carga DuckDB.

Estado T045: las auditorías nuevas distinguen cuatro códigos de ambigüedad temporal mutuamente excluyentes: TIME_CLOCK_MISSING (hora no explícita), TIME_MIDNIGHT (medianoche con zona reconocida), TIME_ZONE_UNKNOWN (otra hora sin zona reconocida) y TIME_MIDNIGHT_ZONE_UNKNOWN (medianoche sin zona reconocida). Los índices anteriores conservan TIME_AMBIGUOUS.

Estado T047: antes de publicar la auditoría se verifica el cuadre de ordinales e identidades SHA256 del archivo + ordinal, la coincidencia de campos con el primer representante exacto, los recuentos de copias y la integridad referencial. CLI validar-identidad admite verificar índices históricos. En una muestra, la identidad corresponde al archivo derivado y su procedencia se conserva por separado.

Estado T049: la identidad recalcula SHA256 sobre los campos del índice. El formato de 12 horas sin AM/PM deja la hora indeterminada. Las huellas conocidas de los pilotos impiden declararlos completos incluso si se renombran. En una muestra nueva se verifica la huella del original local; el método de extracción sigue siendo declarado y una copia modificada desconocida no se detecta automáticamente.

Estado T054: TIME_DAY_UNKNOWN identifica fechas sin día calendario completo aunque aporten hora y zona. Quedan fuera de la cobertura observada y no admiten mitigación de fin de día sin recuperar la fecha. El informe distingue verificación de huella del padre de identificación de una extracción documentada por su huella; para muestras nuevas, el método y la pertenencia siguen declarados.

Estado T056: el día ordinal 366 se rechaza en años no bisiestos y la cobertura reutiliza la misma validación.

Estado T058: en formatos semanales civiles (%U/%W con %Y/%y), la fecha resuelta debe pertenecer al año indicado. Los registros incoherentes reciben DATE_INVALID y quedan fuera de los recuentos por año y de la cobertura fechada. Las semanas ISO se atribuyen al año civil de la fecha resuelta.

Estado T060: si el formato contiene fecha civil y día ordinal, ambos deben identificar el mismo día. La auditoría marca DATE_INVALID si se contradicen y la cobertura usa la misma validación.

### 15.19 Tratamientos e impacto

T125 (17 de noviembre de 2026). pending_review en COVERAGE_UNKNOWN y TITLE_REPEAT_CANDIDATE conserva una marca informativa y no excluye la noticia de la carga. Las exclusiones explícitas siguen aplicándose. La cobertura desconocida debe considerarse al construir el panel y un titular coincidente no demuestra duplicación editorial.

T124 (17 de noviembre de 2026). Medianoche con zona reconocida se atribuye al día civil anterior en published_date. published_at conserva la frontera de disponibilidad original, que representa el fin de ese día anterior. time_precision registra midnight_previous_day_end. TIME_MIDNIGHT resuelto deja de provocar exclusión temporal y supera decisiones anteriores de revisión, salvo exclusión explícita. Fechas sin zona siguen requiriendo resolución.

T111. Alineación de la revisión con la política T092/T096, por decisión del usuario: las filas que el catálogo resuelve limpiamente (una candidata con ticker histórico resuelto en la fecha) dejan de contar como pendientes de revisión en la simulación de impacto; el previsualizador de empresa registra sus resultados por fila en una tabla temporal (`company_proposals`) que el cálculo SQL consulta, y la marca de revisión de la regla de empresa se limita a las filas sin resolución limpia: propuestas de Qwen, filas sin candidata y empresa identificada sin ticker fechado. Nueva métrica `company_assigned_count` (vínculos aceptados de catálogo) expuesta en el informe y en la interfaz; `pending_count` pasa a significar estrictamente «pendiente de revisión o sin resolución», y `kept_count` incluye las filas resueltas limpiamente. La normalización ya aplicaba esta distinción; con el cambio, simulación y normalización comparten la misma semántica. Las filas con pendencia temporal (p. ej. medianoche) siguen pendientes hasta que exista calendario D05, aun cuando su vínculo de empresa esté resuelto.

T096. Impacto habilita «Ejecutar normalización» tras simular un borrador de auditoría completa. El clic confirma las huellas del impacto, del borrador y de las propuestas y ejecuta el plan sobre el índice en solo lectura. Un cambio de decisión invalida la vista previa. Se escribe `normalizacion/` dentro de la ejecución con el plan confirmado, `datos_normalizados.jsonl`, `exclusiones_analiticas.jsonl` e `informe_normalizacion.json`. Las copias exactas se separan con referencia a su representante. Las exclusiones de un alcance específico se registran por fila conservando la noticia. Se conservan marcas, causas pendientes y propuestas empresariales de la simulación. Las propuestas de Qwen requieren revisión. Las decisiones que dependen de evidencia manual, cobertura, calendario o corrección de codificación quedan pendientes de esos requisitos. La limpieza HTML produce una copia pendiente de revalidar. Los productos se exponen juntos al completar las comprobaciones y el proceso se detiene antes de DuckDB.

T090. En la interfaz, la acción de copias exactas se llama «Borrar duplicados». Excluye las copias adicionales de la muestra analítica y conserva la fila representante y la trazabilidad del original.

T089. Impacto materializa en una tabla SQLite temporal el efecto por fila y lo reutiliza para los totales, los estratos y los ejemplos. La consulta de rechazos se omite cuando el informe declara cero. El cálculo muestra tiempo transcurrido por etapa y conserva la cancelación. El índice original se abre en solo lectura.

Plan: schema_version, plan_id, audit_id, audit_report_sha256, source_sha256, rules, status:draft/confirmed, confirmed_at, impact_ref:ArtifactRef?, plan_sha256. impact_ref es obligatorio en estado confirmed. TreatmentRule: rule_id, issue_code, action, scope, parameters, reason. Alcances sentiment/temporal/analytical_row/assignment. MVP reglas por tipo, sin editor avanzado de excepciones. Para incidencias de cobertura, admitir conservar y marcar, revisión pendiente o exclusión del alcance analítico por la clave de cobertura. Conservar los intervalos excluidos como restricciones para D04 y documentar el impacto por intervalos y, cuando D05 lo permita, por sesiones; antes de D05, el impacto por sesiones queda pendiente. Mantener aparte el impacto por filas realmente afectadas, sin inventar filas en los huecos. Obtener datos alternativos requiere nueva auditoría.

Acciones: keep_and_flag, exclude_scope, deduplicate_exact, normalize_text_copy, pending_review. Sin «rellenar NaN» genérico para títulos, fechas o precios. Transformar solo copia conservando original y algoritmo. keep_and_flag no convierte título vacío o fecha inválida en utilizables.

Orden: detectar → transformar según plan → revalidar → deduplicar según plan → calcular elegibilidad por alcance. Transformaciones incompatibles sin orden explícito generan conflicto. Exclusión de sentimiento no elimina automáticamente vínculo. Restricciones duras prevalecen: no puntuar título vacío. pending_review impide incluir caso requerido, o exige una exclusión explícita confirmada.

**Auditoría orientada a decisiones (T021).** El informe lista los problemas principales ordenados por gravedad y alcance, con código, descripción, evidencia, filas afectadas, denominador, cobertura por empresa/fuente/periodo y aptitud afectada. Mantener accesible el detalle completo y distinguir filas únicas de incidencias. Para cada problema presentar estrategias aplicables al caso, con una recomendación razonada cuando la evidencia la permita, requisitos, consecuencias y limitaciones. Si falta evidencia, mostrar revisión pendiente. La recomendación nunca se convierte automáticamente en regla.

| Problema | Estrategia recomendada cuando corresponda | Otras opciones y límites |
|---|---|---|
| Duplicado exacto confirmado | Consolidar en un representante, conservando procedencia y vínculos | Conservar y marcar si existe una justificación documentada. Una coincidencia de titular requiere revisión y no autoriza deduplicar |
| Titular ausente o ilegible | Excluir de sentimiento y conservar evidencia para otros usos elegibles | Corregir desde una fuente verificable mediante nueva revisión. No inventar texto |
| Fecha inválida u hora ambigua | Excluir de asignación temporal si no puede resolverse. Para fecha válida sin hora aplicar la regla aprobada en D05 | Conservar y marcar para otros usos. No inventar hora ni anticipar disponibilidad |
| Ticker ausente o vínculo dudoso | Revisar con referencia verificable y excluir del panel empresarial mientras siga sin resolverse | Conservar en inventario. No asignar por similitud del nombre sin evidencia |
| Huecos de cobertura | Marcar periodos y empresas afectados. Revisar fuente o acotar la población antes del análisis | Conservar con cobertura desconocida cuando proceda. Un hueco no equivale a cero noticias |
| HTML o artefacto textual | Normalizar una copia y revalidarla, manteniendo el original | Conservar y marcar o excluir de sentimiento si la recuperación fiable no es posible |
| Valor extremo o pico de volumen | Conservar y marcar mientras se contrasta con la fuente | Corregir un error verificable o excluir con motivo explícito. No recortar automáticamente observaciones plausibles |
| Registro estructuralmente inválido o tramo indelimitable | Aislar rechazo localizado y conservar evidencia. Si el tramo no se puede delimitar, corregir fuente/lectura y repetir auditoría | Una auditoría incompleta no habilita publicación |

**Flujo del usuario.** El frontend muestra problemas, ejemplos y alternativas por tipo. El usuario selecciona estrategias y puede editarlas. El backend genera un borrador y simula efectos individuales y combinados, con conteos por alcance, solapamientos y ejemplos. La interfaz distingue estimaciones de recomendaciones y cifras de la simulación efectiva. Resolver conflictos y pendientes que afecten a la publicación antes de confirmar. Una decisión de conservar una incidencia admite únicamente los usos para los que sigue siendo elegible. Tras confirmar, aplicar el plan sobre una copia, revalidar resultados y publicar en DuckDB solo la revisión validada. Conservar el original, las reglas, las exclusiones, el informe de impacto y la procedencia. Un cambio del origen o del plan invalida la simulación; un fallo de aplicación o validación conserva la revisión publicada anterior.

El backend genera un catálogo versionado por código de incidencia. Cada opción define action, scope, parámetros, condición de aplicabilidad y motivo. La interfaz muestra como deshabilitadas las incompatibles y explica el requisito faltante. Estrategias que requieren obtener o corregir la fuente quedan como revisión pendiente hasta tener evidencia y repetir la auditoría. Vincular las elecciones a rule_id, audit_id y al informe de impacto confirmado. Reutilizar el motor de tratamientos para simulación y aplicación, con la misma configuración efectiva.

ImpactReport: audit_id, plan_draft_sha256, source_sha256, baseline_count, kept_count, excluded_count, marked_kept_count, pending_count, conflict_count, per_scope_counts, per_rule_counts, by_company_source_period, examples, preview_sha256. Conservada/excluida/pendiente son partición; marcada es subconjunto conservado. Impactos individuales se solapan, combinado por fila, nunca sumando marginales.

Cambio de regla invalida preview/confirmación. Persistir el informe de impacto como JSON inmutable y guardar en el plan confirmado su ArtifactRef, con SHA256 de los bytes del archivo. El informe conserva plan_draft_sha256. Calcular ese hash sobre el contenido estable del borrador, excluyendo status, confirmed_at, impact_ref y plan_sha256, tanto en simulación como al verificar la confirmación. plan_sha256 del plan confirmado cubre impact_ref y el estado de confirmación, excluyendo únicamente su propio campo. Antes de publicar, verificar archivo del informe, payload del plan, vínculo con el borrador, auditoría y original. Recalcular conteos por alcance y granularidad y exigir que coincidan con el informe. Ante un archivo ausente, hash discrepante o conteos distintos, devolver E_PLAN_STALE y conservar la revisión previa. Ledger por fila con reglas/motivos. Representante exacto = menor ordinal en fuente, preservando procedencia y vínculos; no fusionar noticias editoriales por título repetido. T019: copias de estructura válida pueden almacenarse como provenance_only y enlazarse al representante, sin contribución analítica adicional. Los conteos por fila fuente, noticia y asignación se verifican por separado (15.26.6).

Estado T042: simulación incremental sobre filas interpretadas del índice auditado, verificado por huella. Cuenta exclusiones por alcance, consolidaciones exactas, pendientes, marcas y solapamientos; presenta hasta 50 estratos afectados. Los rechazos estructurales quedan fuera del denominador. La normalización cuenta como revisión pendiente hasta transformar y revalidar; los intervalos se contabilizan aparte, con impacto en sesiones y filas por resolver. Prioridad en la partición: exclusión en cualquier alcance o consolidación, revisión y conservación. La vista previa se guarda por ejecución vinculada al borrador y al informe. Pendientes el motor común de aplicación, la confirmación, la resolución de conflictos para publicar y DuckDB.

Estado T043: escala orientativa v1 de muy bajo, bajo, medio, alto y muy alto, con umbrales 1 %, 5 %, 10 % y 25 %. Usa el máximo entre proporción de filas interpretadas afectadas y diferencia absoluta respecto a la proporción de un ticker, etiqueta de origen o año con al menos 100 filas. Informa aparte los grupos menores totalmente afectados, la falta de comparaciones y la cobertura sin impacto por filas calculable. Clasifica el plan, cada regla de filas, las exclusiones por alcance y la consolidación. Las marcas sin cambio de disponibilidad no cuentan como pérdida; la revisión y normalización pendientes se consideran exposición potencial. Es un indicador de impacto y riesgo de selección sobre lo auditado. No cuantifica el sesgo inferencial ni el efecto de retirar columnas, acción aún no disponible.

Estado T044: para TIME_AMBIGUOUS se permite elegir verificar hora y zona en la fuente y volver a auditar; asignar tras el fin del día con fecha fiable, zona documentada y calendario aprobado en D05; o conservar para sentimiento según elegibilidad y dejar pendiente el cruce temporal. Las tres opciones registran revisión temporal pendiente en la simulación y conservan las alternativas anteriores. La vista previa cuenta candidatos con día calendario interpretable en el índice, sin acreditar fecha o zona fiables ni asignar sesiones.

Estado T045: cada causa temporal admite una estrategia independiente. El simulador combina las reglas sin duplicar filas y cuenta candidatas a fin del día entre las filas de todas las causas con esa estrategia. Los borradores anteriores siguen vinculados a su auditoría original.

Estado T049: el guardado de borrador comprueba la versión leída bajo bloqueo de escritura. La exclusión de sentimiento requiere incidencia en el titular. El indicador temporal incluye la revisión temporal además de las exclusiones y los rechazos estructurales previos se muestran aparte del denominador de simulación.

Estado T050: las candidatas a fin de día se cuentan tras descontar copias consolidadas y exclusiones temporales.

Estado T054: la revisión pendiente genérica de fechas u horas también se contabiliza en el indicador de impacto temporal.

### 15.20 Persistencia y esquema DuckDB

T144: añadida publicación física de revisiones científicas hijas con padre activo explícito, escritor único, validación de alcance y población, manifest/puntero atómicos y recuperación desde el registro después del commit. La identidad de origen en `dataset_revision` se preserva; el manifiesto identifica la revisión física hija, padre y etapa. Es una elección técnica de implementación, no una aprobación de metodología. Las pruebas solo publican en raíces temporales.

T102. La carga mantiene pendiente la asignación si falta el ticker histórico, aunque el catálogo haya identificado la empresa. Las copias consolidadas se conservan como procedencia y la asignación analítica procede de su fila representante. Los errores del motor DuckDB o los campos inválidos de la normalización cierran el manifiesto como fallido.

T101. La carga lee exactamente una fila normalizada por fila auditada válida y comprueba que el índice y los datos normalizados se mantienen durante la lectura. Verifica la huella del impacto confirmado y su vínculo con el informe. Solo consolida copias exactas si el plan lo ordena. Admite revisiones sin empresas, conserva el alcance de revisión analítica y distingue fecha inválida o desconocida de fecha completa. Si falla el registro de una revisión trasladada, se retiran sus dos productos y el cambio de puntero se revierte. La identificación de bloqueo SQLite se limita a los códigos de contención.

T100. Carga a DuckDB implementada (P06, backend y CLI `cargar`; la conexión del frontend queda pendiente). `cargar_datos_validados(manifest, normalizacion_dir)` publica la revisión inicial desde un plan confirmado y su normalización, verificando auditoría, plan, propuestas e informe con sus huellas. Escritor único: `output/publicacion.sqlite` mantiene `BEGIN IMMEDIATE` con timeout cero durante toda la operación y un competidor recibe `E_DATABASE_LOCKED`. La revisión se construye en staging con transacciones por lote, se cierra con `CHECKPOINT`, se mueve a `output/bases/<revision_id>/datos.duckdb` junto a `revision_manifest.json` con las huellas de entrada y salida; el registro de la revisión y el puntero activo se confirman en la misma transacción SQLite, único punto de activación. Esquema v1 completo de esta subsección; la carga inicial rellena `dataset_revision`, `source_rows` (con `raw_fields_json` original del índice y rol analítico o `provenance_only`), `news` (título original y copia limpia, `published_date` del día observado y `time_precision` con la causa temporal auditada), `news_provenance`, `row_dispositions` (solo exclusiones y pendientes; la ausencia equivale a conservada), `companies` y `assignments`. `news_id` usa el algoritmo `sha256_revision_representante_v1` sobre la revisión y la fila representante. Estados provisionales de asignación, pendientes de la decisión de identidad: `catalog_rule` con `validity_status='accepted'` e `identity_status='catalog_verified'`; las propuestas de Qwen o sin ticker se conservan con `validity_status='pending_review'` e `identity_status='pending'`, sin vínculo a precios. `assignments` añade `ticker_inferred` junto a `ticker_observed` conforme a la decisión T076. `duckdb==2.0.0` y `pytz==2026.6` declarados inline en ambos puntos de entrada (requisito T017). Suite interna `duckdb`: carga correcta, huellas y puntero, recuentos por tabla, copia con representante, rechazo de datos manipulados, segunda revisión con puntero actualizado e inmutabilidad de la primera, bloqueo con segundo escritor y cancelación.

T107. Prueba real del pipeline completo con una muestra técnica de 20.000 registros iniciales del original (4.705.582 bytes; SHA256 `583107d5e920a3c805fb3b789bba476b334cfcf5b7f9c711bc2f098bcc4b195c`; origen, huella padre y método declarados en la auditoría del derivado). Nota de numeración: registrada primero como T101 y renumerada a T107 por colisión con la corrección paralela de la carga; la prueba se ejecutó con el código de T100, antes de las correcciones de las intervenciones T101 y T102, y la carpeta conserva el nombre `T101-muestra-real-duckdb`. Auditoría del derivado con 20.000 filas interpretadas y cero rechazos; borrador con tres decisiones (cuerpo ausente → conservar y marcar; papel empresarial → mitigación con catálogo y Qwen3; medianoche → conservar para sentimiento); sin duplicados exactos ni ticker ausente en este tramo. Simulación real: 870 consultas a Qwen3-1.7B (unos 37 minutos en serie), 4.716 titulares con una candidata y 870 con varias, 3.772 propuestas de ticker y 16.228 pendientes; impacto con 20.000 filas pendientes y ninguna excluida. Plan confirmado y normalización de las 20.000 filas con 19.928 pendientes, sin exclusiones ni limpieza. Revisión DuckDB `5d68f754…` activada en la carpeta de la prueba con escritor único y manifiesto con huellas: 20.000 `source_rows`, 20.000 `news`, 20.000 procedencias, 5.448 asignaciones y 374 empresas; base de 21,8 MB con huella `e8c1c766…`. La prueba vive aislada (su registro de publicaciones y su base están dentro de la carpeta de la prueba) y no publica la base del proyecto; la carga real de T088 sigue condicionada a confirmar su plan. Las propuestas de Qwen requieren la revisión prevista antes de aceptarlas.

Una tarea escritora por raíz de trabajo local, compartida por frontend y CLI. Usar una conexión SQLite dedicada a publicacion.sqlite y mantener BEGIN IMMEDIATE con timeout cero durante la operación escritora completa. Un competidor recibe E_DATABASE_LOCKED sin modificar el estado. La conexión DuckDB pertenece al hilo escritor; la UI consume resultados a través del backend. Crear la revisión en staging y usar transacciones DuckDB por lote.

Cerrar y validar la base, moverla a su ruta final única y verificar sus hashes y el manifiesto de revisión inmutable. Registrar revisión, referencia al manifiesto y puntero activo en la misma transacción SQLite. El commit de esa transacción es el único punto de activación. Antes del commit, una cancelación o un fallo conserva la revisión anterior; después del commit, la publicación se considera completada. Las revisiones publicadas son inmutables y las lecturas ya iniciadas conservan su referencia.

Al reiniciar bajo el mismo bloqueo, una base final sin registro SQLite se considera huérfana y no se activa ni reutiliza automáticamente. Si existe registro publicado, verificar la base y su manifiesto de revisión. Si son íntegros y falta actualizar el manifiesto de ejecución tras el commit, reconstruir su estado desde el registro. Si falla la integridad, bloquear el consumo y mostrar el error; no cambiar silenciosamente el puntero. Este protocolo prima sobre el criterio genérico de recuperación de 15.16 para DuckDB.

Encadenamiento: cargar_datos_validados publica la revisión inicial. Preparar calendario/precios, puntuar e importar anotaciones reciben una revisión publicada explícita, crean copia con DuckDB cerrado y devuelven la revisión hija con parent_revision_id. Para ampliar la cadena, exigir que el padre esperado siga activo al adquirir el bloqueo; si cambió, bloquear con E_REVISION_STALE y mostrar las revisiones. No fusionar ramas ni resolver dependencias por «la última base» implícita. Preparar anotación y evaluar anotaciones leen una revisión y producen artefactos. El manifiesto de tanda liga la revisión depurada y las claves seleccionadas; puede importarse a una hija si conserva esa revisión depurada, los mismos ítems y sus textos, y el protocolo coincide. construir_panel consume una sola revisión publicada que contiene los insumos compatibles de calendario, precios y medición y devuelve un artefacto de panel con esas referencias exactas. Las etapas de lectura y los manifiestos conservan la procedencia sin mover el puntero.

Panel ancho como concreción técnica T018: una fila por panel_revision+company_id+entry_session+measurement_id; objetivos r_1/r_20/r_1_20 en columnas. Resuelve formato físico pendiente, no población científica. Cada método se analiza aparte sin duplicar n.

Esquema v1, nombres internos, no columnas atribuidas a FNSPID. VARCHAR IDs, BIGINT recuentos/ordinales, DATE sesiones, DOUBLE finito cálculos, BOOLEAN flags, JSON metadatos. PK/obligatorios NOT NULL; desconocido NULL. Validar unicidad y relaciones mediante restricciones y anti-joins antes de publicar.

| Tabla | PK | Otros campos mínimos |
|---|---|---|
| dataset_revision | revision_id | parent_revision_id?, schema_version, source_sha256, audit_id, plan_sha256, run_id, status |
| source_rows | source_row_id | source_sha256, record_ordinal, line_start/end, raw_fields_json, row_hash, storage_role:analytical/provenance_only; filas de estructura válida |
| news | news_id | title_original/clean, source_name?, date_original?, published_date/at?, time_precision, text_revision |
| news_provenance | news_id+source_row_id | Procedencia tras deduplicar |
| companies | company_id | name?, identity_status, identity_source? |
| assignments | news_id+company_id | ticker_observed, assignment_source, validity_status |
| row_dispositions | source_row_id+scope | disposition, rule_ids_json, reason_codes_json, representative_source_row_id? |
| sessions | calendar_id+session | open_at, close_at, calendar_revision |
| prices | price_revision+instrument_id+session | instrument_kind:company/benchmark, open, close, volume?, adjustment_policy, source_ref |
| measurements | measurement_id | system, model_revision, tokenizer_revision?, rules_json, code_sha256 |
| sentiment | news_id+company_id+measurement_id | label?, probabilidades?, recuentos?, token_count?, status, truncated, reason? |
| news_sessions | news_id+company_id+mapping_revision | entry_session?, availability_rule, status, reason? |
| aggregates | aggregate_revision+company_id+entry_session+measurement_id | positive_indicator?, negative_indicator?, neutral_indicator?, news_count, coverage_status, eligibility_status |
| panel | panel_revision+company_id+entry_session+measurement_id | end_1/end_20, r_1/r_20/r_1_20?, indicadores, controles y elegibilidad |
| annotations | protocol_revision+round_id+news_id+company_id+evaluator_id | label, is_pilot, comment? |
| adjudications | protocol_revision+round_id+news_id+company_id | final_label, reason |

En sentiment: p_positive/p_negative/p_neutral y positive_count/negative_count explícitos; no mismo campo para probabilidades y recuentos. row_dispositions puede referenciar excluidos existentes solo en auditoría: validar contra su índice, sin FK obligatoria a source_rows. Evidencia cruda rechazada permanece en original/auditoría. Evaluadores con IDs seudónimos.

UUID para runs/planes/revisiones, SHA256 para contenido, nunca hash() de Python. news_id derivado de revisión y representante mediante algoritmo versionado. SQL parametrizado; nombres/ordenación de lista permitida; paginar con orden estable y desempate PK. Esquema incompatible exige migración explícita o reconstrucción, no ALTER silencioso.


Detalle de tipos SQL: dates de noticia sin hora = DATE; published_at/open_at/close_at conocidos = TIMESTAMPTZ, manteniendo zona original como metadato. source_rows.record_ordinal BIGINT NOT NULL; sentiment probabilidades DOUBLE nullable, recuentos BIGINT nullable y status VARCHAR NOT NULL. Fallo de puntuación exige motivo y probabilidades/recuentos NULL. news puede conservar título vacío si el plan permite almacenar el registro para otro alcance, pero nunca puntuarlo; elegibilidad se conserva en row_dispositions. Registro de controles del panel: nombres concretos, tipos, ventanas y unidades se fijan en D10 antes de crear la matriz; no guardar controles opacos sin diccionario de variables.

Criterio de aceptación T047 para la carga pendiente: probar repetición del mismo plan y carga por lotes sin duplicar identidades ni contribuciones; exigir una sola noticia de procedencia por fila fuente mediante UNIQUE(source_row_id) en news_provenance dentro de cada revisión; exigir unicidad del vínculo (news_id, company_id) y de la granularidad del panel. Conservar vínculos legítimos multicompañía y tratar las coincidencias editoriales como candidatas separadas. Cargar una revisión completa como snapshot: el piloto derivado no se añade a la revisión final. Bloquear publicación si falla el cuadre o hay huérfanos. La validación del índice SQLite no sustituye las pruebas en DuckDB sobre la revisión completa.

Identidad T068: company_id es estable y distinto del ticker, que puede cambiar con el tiempo. El catálogo pendiente debe versionar nombres/alias, fuente de verificación y validez temporal; una regla candidata no debe convertir coincidencia de texto en vínculo. Mantener asignaciones pendientes fuera de joins de precios. Al cargar DuckDB, conservar ticker_observed, estado y procedencia de asignación; filas sin empresa resuelta pueden seguir disponibles para sentimiento de titulares sin participación en paneles empresariales. No inferir que un titular describe una única empresa cuando menciona varias.

### 15.21 Calendario, precios, medición y anotación


**Política vigente T143 (19 de noviembre de 2026; desarrolla T136):** P08 tiene un recorrido automático que no exige anotación humana. Los contratos históricos de tandas, dos evaluadores y evaluación final que siguen en esta sección describen una ruta opcional de referencia; no bloquean el recorrido automático. Sin etiquetas independientes se informa «desempeño predictivo no medido», no macro F1 inferido del acuerdo entre modelos. Esta aclaración sustituye la obligación histórica de disponer de evaluadores para completar el flujo, sin convertir controles automáticos en validación de exactitud científica. D09 solo aplica si se activa esa evaluación opcional.

T132 (17 de noviembre de 2026). D05 aprobado por el usuario: calendario regular XNYS, zona America/New_York, primera apertura estrictamente posterior a disponibilidad; igualdad pasa a la sesión siguiente. Implementados asignar_sesiones y botón Asignar sesiones. exchange-calendars 4.11.3. Genera CSV y manifiesto con huellas, sin activar revisión hija. Prueba real sobre 20.000 noticias completada.

T130 (17 de noviembre de 2026). La ejecución FinBERT verifica etiquetas, probabilidades finitas en [0,1] y suma con tolerancia 0.00001 antes de exponer el resultado. Guarda sentimiento_manifest.json con fuente y salida por SHA256, medición, código, modelo y dispositivo. La activación como revisión hija sigue pendiente.

T122 (17 de noviembre de 2026). FinBERT puntúa titulares con asignaciones aceptadas y usa la máscara de atención del tokenizador. Escribe una copia de trabajo sentimiento.duckdb en la ejecución y conserva la revisión publicada y su huella. La copia no activa una revisión hija ni acredita validación científica. La interfaz reutiliza la cola de operaciones con progreso y cancelación.

Decisión T076. Aplicar una regla global para tickers ausentes: resolver la empresa con un catálogo versionado de nombres, alias, mercados y vigencias. Inferir el ticker solo si hay una cotización inequívoca en la fecha y el titular sitúa claramente a la empresa como protagonista. Si se identifica la empresa pero hay varias cotizaciones posibles, conservar su identificador y dejar el ticker pendiente. Guardar en DuckDB el ticker original, el identificador de empresa, el ticker inferido y el estado de resolución.

Criterio de anotación propuesto en T076. Evaluar el sentimiento por empresa y con evidencia textual. Una mención incidental queda sin etiqueta de sentimiento. Neutral corresponde a una afirmación sobre la empresa sin valoración ni efecto claro. Si falta contexto para decidir, marcar como indeterminado. En comparaciones y titulares con varias empresas, anotar el papel y el efecto expresado para cada una. Un LLM local puede proponer el papel, la polaridad y el fragmento de evidencia. Evaluarlo contra una muestra anotada manualmente antes de automatizar casos ambiguos.

Asignar noticias a aperturas exige D05. Puede ejecutarse sobre registros auditados y elegibles antes de fijar la población definitiva. Calcular objetivos bursátiles exige D06 y el calendario resuelto en D05. D04 delimita empresas, periodo y población al construir el panel. Conservar fechas originales y mapa news_sessions. Día sin hora según sección 6/D05; hora conocida según política resuelta. Sesión 1 entrada, sesión 20 índice +19; no días naturales ni vigésima fila de precios con huecos. Usar festivos/jornadas cortas del calendario. Si disponibilidad no verificable, supuesto/indeterminado. Varias fechas con misma apertura se agregan.

Precios positivos y finitos, volumen presente no negativo. Duplicados conflictivos bloquean, no último gana. Sin interpolación ni arrastre. r1 puede existir sin r20; comparaciones por objetivo sobre claves comunes entre sistemas. Ajustes compatibles de apertura/cierre y benchmark idénticas ventanas. Fórmula simples/log según D06; no restar retornos simples para tramo.

Puntuación exige D07. Titulares, no cuerpos como sustituto silencioso. Diccionario recuentos/denominador nativos. FinBERT eval/sin gradientes, id2label por nombre, revisión/tokenizer/truncamiento fijados. Probabilidades finitas en [0,1], suma próxima a 1 con tolerancia registrada. Fallo no es neutral; denominador cero no se transforma en cero. Cache por texto realmente puntuado y revisión; expansión a empresas conforme a D07, sin suponer que el modelo es específico de empresa.

Modelos se cargan al solicitar etapa. Lote inicial pequeño, medir; ante OOM reducir lote de modo acotado y registrar dispositivo efectivo. No modificar truncamiento para esconder OOM. Alternativa CPU registrada; auditoría no requiere GPU.

Anotación exige D09. Exportar item_id, news_id, company_id, empresa conocida, titular, protocolo, etiqueta vacía y comentario; sin predicciones/precios posteriores ni orden revelador. Separar piloto/evaluación. Preparar anotación publica un manifiesto de tanda con batch_id, revisión de datos y protocolo, lista de item_id con sus claves, fase piloto/evaluación y referencias a plantillas. Incluir batch_id en cada fila de la plantilla y exigir coincidencia en toda la importación. Al importar, exigir ArtifactRef a ese manifiesto y verificar su hash, protocolo, revisión y fase. Validar las filas contra el mapa de esa tanda y el evaluador declarado. Rechazar IDs ajenos, duplicados y etiquetas inválidas; señalar omisiones. Conservar ambas etiquetas y adjudicación, nunca sobrescribir. Informar n por clase, acuerdo y macro F1/matriz con orden fijo; clases ausentes/precisión limitada explícitas. Muestra dirigida no sustituye evaluación representativa.

evaluar_anotaciones verifica el manifiesto de tanda, su fase final, las dos etiquetas originales por ítem exigible, las adjudicaciones y las revisiones de los dos métodos. Aplicar la regla de faltantes de D09 e informar exclusiones y soportes. Publicar evaluacion_humana.json con referencia a tanda, revisión depurada, protocolo, ítems, revisiones de anotación y de ambas mediciones, estado y métricas. Si faltan requisitos del protocolo, devolver blocked. ejecutar_analisis exige un ArtifactRef completo a esa evaluación, verifica hash, compatibilidad con la revisión depurada, protocolo y mediciones del panel, y registra ambas referencias. Una tanda piloto, evaluación incompatible o incompleta bloquea la inferencia oficial.

### 15.22 Panel, análisis y productos

T143: la exigencia histórica de una evaluación humana final se limita a la ruta opcional de referencia según T136/15.21. P08 publica informes de integridad y, cuando se solicitan referencias, bloquea sus métricas finales ante incumplimientos. No se modifica en esta intervención la implementación de P09–P11 ni se certifica su inferencia.

Agregados requieren D04/D05/D08. Funciones de fórmula versionadas, sin eval de código libre desde UI/JSON. Reconstruir pertenencia de cada noticia a agregado mediante mapa/revisión/reglas. Diferenciar noticias únicas/asignaciones, neutralidad/cero noticias/cobertura ausente/fallo.

Verificar cardinalidad y pérdidas en cada join. Exportar universo, disponibilidad por método, intersección por objetivo y n final. Controles con fórmula, ventana y momento máximo de información; rechazar futuros en Ridge. Retorno de mercado en ventana solo ajuste descriptivo del análisis, no predictor conocido al inicio.

Inferencia exige D10, medición congelada y evaluación humana final. Guardar matriz, nombres/orden de coeficientes, rango, exclusiones y covarianza con parámetros. Rango/grados de libertad insuficientes bloquean; no eliminar regresores automáticamente. Contraste c'b con SE=sqrt(c'Vc), índices por nombre y c de incrementos aprobados. Signos inesperados se informan. Conservar hipótesis, multiplicidad y robustez; no buscar variantes por significación.

Ridge solo con condición 15.13/D11. Fechas completas y purga de intervalos por tiempos reales de disponibilidad, incluyendo regla explícita de igualdad de frontera. Transformaciones entrenadas solo en entrenamiento, alpha en validación; tres variantes con claves comunes. Registrar intercepto/empresa desconocida/reajuste; no mirar prueba para decidir. MAE, n y diferencias, sin prometer mejora. Disponibilidad histórica de modelo es límite independiente.

Productos: resultados.json, CSV y PNG, PDF/SVG si procede, todos con run_id/unidades/población. JSON con hipótesis, estimación, intervalo, n, procedimiento e incidencias. Pendiente/no evaluable sustituye datos ficticios. CSV técnico fiel y copia segura para hoja de cálculo, cuando se ofrezca, neutralizando fórmulas en texto y declarando transformación; originales intactos.

### 15.23 Frontend y CLI

T144: Panel, Asociaciones y Ridge solicitan configuración JSON científica confirmada/versionada. La interfaz permite importar evidencia de cobertura, publicar una hija de padre activo y generar aceptación. CLI añade `panel`, `asociaciones`, `ridge`, `importar-cobertura`, `publicar-etapa`, `aceptacion` y `plantillas-ciencia`; aceptación incompleta devuelve salida no exitosa, nunca «todas superadas». Plantillas de propuesta con `confirmed=false`.

T131 (17 de noviembre de 2026). Exportar CSV permite guardar la medición FinBERT con claves de noticia/empresa, tickers original e inferido, titulares original/limpio, fecha, etiqueta, probabilidades, tokens y truncamiento. Exportación por lotes en UTF-8 BOM, sustitución al completar y cuadre contra asignaciones.

T129 (17 de noviembre de 2026). El botón Ver resultados abre una base puntuada en modo lectura y presenta distribución y ejemplos sin ejecutar FinBERT. consultar_sentimiento exige una medición inequívoca o identificador explícito. Comprobación real de la base T128 con 17.842 resultados. La ejecución FinBERT también reutiliza esta consulta para mostrar sus resultados.

T120. Las consultas a Qwen van **en paralelo**: el servidor se arranca con `--parallel 8` y contexto total 32768 (4096 por slot), y la fase de empresa procesa los titulares multi-candidata con un `ThreadPoolExecutor` de 8 hilos contra los slots del servidor; las propuestas se fusionan ordenadas por ordinal desde dos corrientes (directas y Qwen). Las consultas con error de transporte se reintentan en serie tras reiniciar el servidor, y si Qwen se abstiene la anotación de origen (si existe) toma el relevo. Base del cambio: T081 ya demostró 1.000 consultas paralelas en 43,8 s; en serie tardaba ~2,5 s por consulta.

T115. El catálogo local 2026-11-16.3 incorpora nombres y símbolos de referencia de las dos descargas públicas de Alpha Vantage LISTING_STATUS, acciones activas y bajas hasta la fecha de la demostración de julio de 2014. Se añadieron 1.679 entidades nuevas y 2.497 alias. Los casos con conflictos de nombre o símbolo se excluyeron de la incorporación. La fecha de alta y la baja de los archivos se conservan en las fuentes originales y no se extrapolan a intervalos de símbolo. Se conservan los 1.009 intervalos históricos anteriores. Impacto muestra «símbolos de referencia». En una submuestra de 1.000 del export muestral estratificado de T088, las detecciones de una empresa pasaron de 145 a 146; 25 tenían varias y 107 conservaron una correspondencia histórica directa. No se infiere exactitud ni cobertura global con esa submuestra.

T113. Barra de progreso determinada y texto de etapa para las operaciones largas: `ExecutionContext` incorpora `stage_progress(done, total, texto)` y las tres etapas largas lo usan — vínculos empresariales (total conocido de antemano por el recuento de la incidencia; informa filas examinadas y consultas a Qwen cada 25 filas), normalización (cada 20.000 filas con pendencias acumuladas) y carga a DuckDB (cada 20.000 filas). La interfaz muestra la barra con el porcentaje real, el texto en la barra de estado y lo registra en el registro de operaciones; mientras no llegue avance la barra es indeterminada. Sin cambios de contratos de datos.

T112. La consulta a Qwen tiene tope duro y autorrecuperación: cada consulta corre en un hilo auxiliar con presupuesto de 90 s; si el servidor no responde, se reinicia una vez (cerrando el proceso, lo que desbloquea el socket del hilo auxiliar) y se reintenta; si vuelve a atascarse, la simulación aborta con mensaje claro en lugar de colgar indefinidamente. Un error de transporte aborta sin reiniciar. Al terminar el reinicio final queda un servidor fresco disponible para el siguiente intento. Suite: servidor atascado simulado (dos reinicios y aborto) y error de transporte (aborto sin reinicio). Causa del cambio: la simulación de la muestra del usuario se atascó 15 minutos con el servidor consumiendo CPU sin producir propuestas.

T109. Impacto añade «Cargar a DuckDB»: habilitada tras una normalización terminada en la misma auditoría, se deshabilita al simular de nuevo o abrir otra auditoría y llama a `cargar_datos_validados` con el manifiesto de la auditoría y la carpeta `normalizacion/` de la ejecución de normalización; publica en la raíz operativa por defecto (`output/publicacion.sqlite` y `output/bases/<revision_id>/datos.duckdb`) y muestra identificador de revisión, recuentos y ruta. La interfaz reconoce `20000.csv` (muestra derivada de FNSPID) con su mapeo, formato de fecha y alcance «Archivo completo» precargados. Un cambio de decisiones obliga a repetir simulación y normalización antes de recargar, conforme a las huellas del plan. El informe de impacto muestra además los vínculos resueltos por catálogo sin revisión (T111).

T103. El backend expone `resolver-ticker NOMBRE AAAA-MM-DD` para consultar nombre o alias completo sin Qwen y devolver las cotizaciones vigentes del emisor. Resuelve automáticamente solo un símbolo inequívoco y conserva los candidatos cuando hay varias clases. `importar-cotizaciones ORIGEN DESTINO --revision VERSION` incorpora un CSV UTF-8 con company_id, name, ticker, market, valid_from, valid_to y source, y alias opcionales separados por barra vertical. Exige ambas fechas, detecta solapamientos del mismo ticker entre emisores cuando el mercado coincide o no se conoce, conserva la huella de la entrada y valida el resultado antes de sustituir el destino. El catálogo actual sigue siendo 2026-11-16.2. No se acreditó cobertura histórica completa: la consulta pública LISTING_STATUS con clave de demostración no devolvió registros y una descarga EDGAR de prueba devolvió HTTP 403. La ampliación depende de un suministro histórico con vigencias verificables y cobertura del universo.

T099. Revisión con superrevisión en tres pasadas. Se añade la suite interna `tratamientos`: recorre borrador, simulación, confirmación y normalización con catálogo y Qwen3 simulados, rechaza un impacto manipulado y verifica recuentos, propuestas, pendientes, exclusiones y representantes; `integracion` sigue pendiente como tarea P12. Se corrigió una fuga de bloqueo de fichero en Windows: un cursor de sqlite3 iterado parcialmente retenía el fichero tras cerrar la conexión, de modo que interrumpir las propuestas, la normalización o la exportación dejaba el directorio temporal sin borrar y enmascara el error original; los tres recorridos cierran ahora el cursor expresamente. El fixture de catálogo de la suite respeta el orden de alias por longitud del contrato de carga. Ruff con selectores de errores reales sin hallazgos; el resto de observaciones de estilo se aceptan como deuda documentada.

T098. Revisión integral del proyecto. La suite interna `fuente` se corrigió: el test de descargas concurrentes usa ahora un destino de publicación aislado, porque las fases previas ya habían publicado el mismo fichero y la aserción exigía un productor imposible; la fase de recuperación del manifiesto del productor recibió el mismo aislamiento y su comprobación de estado admite escrituras sin campo `status`. Los manifiestos de ejecución y diagnóstico consignan `git_commit` y `git_dirty` cuando Git está disponible. La reauditoría completa `ff71642ad1af493c9cc7821301de684a` (16 de noviembre de 2026) se registró como redundante respecto de T088: mismos recuentos y productos salvo `audit_id`; con confirmación expresa del usuario se eliminaron esa reauditoría y la ejecución incompleta T075, reduciendo `output/runs/` de ~107 GB a ~37 GB. `.agents/` queda excluido de Git como copia local de herramientas de agentes. AGENTS, maestro y JSON quedan sincronizados a T098 (0.1.77).

T095. En Decisiones, «Identificar empresa del titular» ofrece la mitigación global «Identificar empresa y ticker automáticamente». Se guarda en el borrador y se ejecuta al simular Impacto. Usa el catálogo para reconocer empresas y proponer el ticker histórico. Qwen interviene ante varias candidatas. Los casos pendientes se conservan para revisión.

T094. El catálogo 2026-11-16.2 incorpora 1.006 intervalos históricos para 899 emisores, derivados de la pertenencia al S&P 500 desde 2007-03-05 y acotados por la fecha de alta, la primera observación del símbolo y la baja. Esa fuente aporta evidencia durante la pertenencia al índice, sin acreditar cotización fuera de esos tramos ni el mercado. Se conserva la fuente y su SHA256 en el catálogo. El cambio FB a META el 2022-06-09 se cotejó con el aviso oficial de Nasdaq y la memoria SEC. Una empresa se identifica automáticamente por alias. Con varias candidatas, Qwen propone una protagonista. El ticker se resuelve por fecha. Si hay varias clases, un símbolo explícito en el titular puede elegir una única clase vigente. Sin vigencia o con ambigüedad, queda pendiente; un símbolo actual de referencia no sustituye esa vigencia. Identificar y proponer ticker es automático dentro de Impacto y las propuestas de Qwen conservan revisión. En la muestra T082, 874 de 1.000 filas quedaron sin candidata, 104 con una y 22 con varias. En 64 se pudo inferir directamente un ticker histórico. Es un diagnóstico de cobertura y no una medida de acierto. El catálogo no cubre todo FNSPID.

T093. El motor carga `datos/catalogo_empresas.json` versión 2026-11-16.1. El catálogo separa entidades y alias de las cotizaciones con vigencia. Contiene 7.965 entidades, 13.329 registros de alias y tres cotizaciones acotadas a 2020 (Apple, Microsoft y Amazon), con fuentes en el catálogo. Los nombres de la SEC proceden de la instantánea local T082. Se normalizaron nombres legales, se evitaron alias de una palabra generados automáticamente y se añadieron alias manuales de emisores conocidos. El motor prioriza coincidencias más largas, agrupa alias de la misma entidad y conserva varios candidatos cuando un mismo nombre corresponde a entidades distintas. Una candidata fija la empresa objetivo del sentimiento. Varias habilitan Qwen para proponer la protagonista con evidencia. La salida distingue símbolos de referencia SEC y ticker histórico único. Fuera de la cobertura histórica inventariada, el ticker histórico queda pendiente. El catálogo de nombres es operativo para Impacto y requiere ampliación de vigencias para cubrir el original completo.

T092. La incidencia pasa a llamarse «Identificar empresa del titular». Su recuento indica el alcance de la revisión y el frontend omite el porcentaje. Impacto muestra cero, una o varias candidatas. Una empresa reconocida se toma como objetivo del titular sin Qwen. Con varias candidatas se consulta Qwen dentro de los límites del motor. Sin candidatas se deja pendiente. La identidad y la cotización histórica se resuelven por separado. El catálogo operativo datos/catalogo_empresas.json falta.

T091. La auditoría en el frontend usa una barra aproximada por bytes durante la lectura y animación sin porcentaje al verificar el origen, calcular recuentos, comprobar identidades, exportar y verificar huellas. Las actualizaciones viajan por la cola de la interfaz. La pestaña Archivo muestra un registro de operaciones con horas, resumen de inspección, etapas, cancelación y resultado. El informe JSON mantiene el detalle reproducible.

T087. En auditorías nuevas, «Papel de la empresa sin verificar» cubre todo titular presente con independencia de su ticker original. La mitigación global consulta Qwen solo ante dudas con candidatas y conserva ticker de origen, empresa y cotización propuestas, evidencia y motivo pendiente. El papel puede examinarse con fecha indeterminada, aunque el ticker requiere fecha y cotización histórica única. Los verbos de analista raises y cuts no bastan por sí solos para identificar a la protagonista. Las auditorías previas necesitan reauditarse para usar la incidencia nueva. Se conserva la lectura de borradores antiguos y se rechaza simular la acción Qwen antigua por ticker ausente.

Confirmar un plan verifica las huellas del informe, índice, borrador, simulación y archivo de propuestas ya evaluado. El plan conserva las referencias al impacto y a sus propuestas. La confirmación no repite Qwen ni aprueba automáticamente las asignaciones. Por indicación expresa del usuario no se publica ningún piloto en DuckDB. Siguen pendientes el catálogo histórico operativo y una auditoría completa publicada. La ejecución T075 conserva su manifiesto original en running, sin salidas finales verificadas.

#### Política vigente de tratamiento antes de DuckDB (T085)

1. Conservar la fila fuente, el titular y el ticker original. En FNSPID, el titular es el texto del análisis, conforme a la decisión anterior basada en la baja cobertura del cuerpo. El ticker original no determina de qué empresa habla el titular.
2. Detectar menciones con un diccionario versionado de nombres y alias. Aplicar reglas de contexto para distinguir empresa protagonista, fuente o analista, contraparte o contraste y mención incidental. Si hay varias protagonistas, registrar esa situación. Sin candidatas, dejar pendiente la detección de entidad y registrar el motivo.
3. Consultar un único Qwen3-1.7B Q8_0 local con llama.cpp cuando haya candidatas y quede duda sobre el papel o la protagonista. La mitigación es una decisión global de Auditoría e Impacto muestra propuestas con su evidencia. La cita literal apoya la revisión y requiere comprobar que la expresión se refiere a la protagonista. La tarea de Qwen en este paso es la referencia empresarial. La polaridad corresponde a la etapa de sentimiento.
4. Validar el vínculo antes de aceptar una propuesta. Después, traducir la empresa al ticker mediante el catálogo histórico y exigir una cotización inequívoca vigente en la fecha. Trazar el identificador de empresa, ticker original, ticker inferido, evidencia, método, versión del catálogo y estado de revisión. Si el ticker sigue siendo incierto, conservar la identidad validada y dejar el ticker pendiente.
5. Conservar la noticia en DuckDB y excluirla del panel que exige un vínculo único si el papel, la identidad o el instrumento siguen pendientes, o si hay varias protagonistas. Registrar el motivo y resumir las exclusiones por año y fuente. Medir precisión de las asignaciones aceptadas, cobertura utilizable y propuestas emitidas cuando correspondía abstenerse antes de autorizar aceptación automática.

Evidencia. T081 obtuvo 657/1.000 coincidencias en la muestra dirigida. T082 derivaría 163/1.000 filas aleatorias con el diccionario ampliado, con 820 sin candidatas. T084 evaluó esas 163 derivaciones con referencias fijadas por Codex antes de inferir: 104 coincidencias, 73 de 120 propuestas correctas y 31 abstenciones correctas. Con la protagonista disponible, acertó 73 de 85. Hubo 47 asignaciones forzadas cuando faltaba la candidata correcta o no cabía elegir una sola. Las cifras son diagnósticas y la cobertura del diccionario condiciona la tasa de derivación. La política de revisar las propuestas sigue vigente.

Estado del software. La mitigación implementada se ofrece en la incidencia de ticker ausente y genera propuestas en Impacto. Aplicar la detección del papel también a registros con ticker, completar el catálogo histórico operativo y publicar vínculos revisados en DuckDB quedan pendientes. Los pilotos T082 y T084 ya estudiaron la referencia empresarial sin usar el ticker original.

T084. Se evaluó Qwen sobre los 163 titulares derivados en T082. Codex leyó cada titular y fijó la expectativa antes de inferir, sin usar ticker original. Se distinguió protagonista disponible (85), ausencia de protagonista única (40) y protagonista o instrumento objetivo ausente de las candidatas (38). Qwen coincidió en 104/163 (63,8 %): 73 asignaciones correctas de 120 propuestas y 31 abstenciones correctas de 78 esperadas. En las 85 filas con candidata protagonista, acertó 73 y se abstuvo en 12. Propuso una empresa 21 veces cuando no había protagonista única y 26 cuando faltaba la candidata correcta. Esta evaluación mide el flujo con candidatas de T082 y referencia de Codex, sin adjudicación humana independiente. Se mantiene la revisión previa a aceptar propuestas.

T083. Política acordada para la calidad del vínculo empresa–titular antes de DuckDB. Evaluar el papel de la empresa con independencia del ticker original. Usar Qwen como mitigación para proponer la empresa cuando las reglas dejan dudas. Tras validar la identidad y el papel, traducir la empresa al ticker mediante el catálogo histórico vigente en la fecha. Conservar la evidencia, el estado de revisión y el motivo de exclusión cuando proceda.

Si el titular sigue siendo ambiguo, la propuesta carece de respaldo suficiente o hay varias protagonistas y el panel exige una sola, conservar la noticia en la base con el vínculo pendiente y excluirla del panel por empresa. Registrar las exclusiones por año y fuente para evaluar cambios en la composición de la muestra. Una cita literal por sí sola acredita presencia, pero no protagonismo.

Antes de automatizar la aceptación, evaluar Qwen sobre los 163 titulares derivados en T082 con referencias fijadas por lectura previa del titular. Medir la precisión de las asignaciones aceptadas, la proporción de titulares utilizables y las asignaciones forzadas cuando procedía abstenerse. El 16,3 % de derivación de T082 y el 65,7 % de coincidencia de T081 proceden de muestras distintas. Quedan pendientes esa evaluación y la aplicación de la política a DuckDB.

T082. Piloto de volumen de derivación a Qwen con 1.000 filas al azar de FNSPID, sin filtrar ni usar el ticker original, semilla 42. Se aplicaron reglas de papel a nombres y alias reconocidos. Con el diccionario de T081, 62 se derivarían a Qwen, 4 a reglas y 934 quedaron sin candidatas. Con ampliación de nombres de emisores actuales de la SEC, 163 se derivarían a Qwen, 17 a reglas y 820 quedaron sin candidatas. La revisión puntual detectó nombres omitidos, falsos positivos y una atribución de analista que la regla habría tomado por empresa protagonista. El 16,3 % es la tasa de derivación del prototipo ampliado. La cobertura y la calidad de las reglas impiden interpretarla como tasa definitiva de necesidad de Qwen. Este piloto separa resolver el papel de la empresa en el titular y traducir su identidad a un instrumento con catálogo histórico. No ejecutó inferencia ni modificó el flujo operativo.

T081. Línea base diagnóstica sobre 1.000 titulares únicos de FNSPID con menciones múltiples, seleccionados mediante patrones de atribución, contraste, listado y coparticipación. Se incluyeron 302 con ticker ausente y 698 con ticker ocultado a Qwen. Las candidatas y expectativas se prepararon antes de inferir mediante un repertorio de alias y patrones lingüísticos. Se comprobó por lectura directa una submuestra de 64 sin consultar las predicciones. Las 64 expectativas coincidieron con las de los patrones. El ticker original se conservó como trazabilidad. Qwen3-1.7B Q8_0 con llama.cpp b12416 obtuvo 657 coincidencias, 504 empresas correctas entre 772 propuestas y 153 abstenciones correctas de 383 esperadas. Hubo 230 asignaciones forzadas, 75 abstenciones donde se esperaba empresa y 38 selecciones de empresa incorrecta. Concordancia de 187/302 en ausencias reales y 470/698 en ocultación. La línea base mide el desambiguador ante candidatas ya preparadas. La muestra dirigida y la referencia semiautomática limitan la extrapolación. Resultados y configuración en `output/runs/T081-linea-base-1000/`.

T080. Piloto diagnóstico sobre 12 titulares reales de FNSPID seleccionados por mención múltiple entre los primeros 6.947 registros. Se introdujeron candidatas y expectativas manuales para aislar la desambiguación de Qwen3. Coincidió en 9 de 12 casos, con dos abstenciones correctas. En dos titulares colectivos forzó una empresa y en otro confundió un actor que influye en los resultados con la empresa cuyos resultados se anuncian. La muestra no es representativa. No valida catálogo, ticker ni aplicación a DuckDB.

T079. Se verificó inferencia real con llama.cpp b12416 para Windows x64 (CPU) y Qwen3-1.7B Q8_0. El repositorio oficial de Qwen usado ofrece Q8_0 y la ruta Q4_K_M ensayada devolvió 404. El ejecutable portátil y el GGUF oficial quedan en `output/modelo/`. La ruta de pesos vigente es `output/modelo/Qwen3-1.7B-Q8_0.gguf`, que sustituye Q4_K_M en T077 y T078. El prompt pide distinguir explícitamente fuente de protagonista y abstenerse si hay protagonistas equivalentes. La evidencia literal comprueba presencia, no pertinencia semántica. Las propuestas dudosas requieren revisión. Los resultados de titulares sintéticos son diagnósticos. Quedan pendientes el catálogo histórico operativo y la evaluación con una muestra real anotada.

T078. Al seleccionar un CSV, la interfaz inicia en segundo plano un proceso local de llama.cpp con Qwen3-1.7B. El backend busca `llama-server.exe` en `output/modelo/`, `llama-server` en PATH o `llama serve` en la distribución unificada. Colocar los pesos oficiales cuantizados en `output/modelo/Qwen3-1.7B-Q4_K_M.gguf`. El ejecutable y los pesos son dependencias locales, excluidas de Git. El código espera a que el servidor esté listo en un puerto local asignado para la sesión. La ventana reutiliza el proceso al cargar otro CSV y lo cierra al salir. Si faltan las dependencias, se informa en la interfaz y el CSV puede auditarse.

En el tratamiento previo a DuckDB, Impacto usa ese proceso para casos ambiguos cuando se elige la mitigación global. Los casos claros se resuelven por catálogo y la selección del CSV no ejecuta inferencia sobre sus filas. Las ejecuciones del backend fuera de la ventana arrancan su proceso al encontrar el primer caso ambiguo y lo cierran al finalizar. Sigue pendiente la aplicación de las propuestas a DuckDB. Esta configuración sustituye el arranque manual de T077.

T077. En Auditoría, la incidencia «Falta el ticker» ofrece la mitigación global «Desambiguar con Qwen3 · llama.cpp». La fase «Empresa ambigua» se evalúa al simular esa decisión sobre las filas del índice. Si falta la columna de ticker, las auditorías nuevas registran la incidencia en todas las filas interpretadas. Reejecutar auditorías anteriores si omitieron esa columna.

Configurar `datos/catalogo_empresas.json` con un objeto `version` y una lista `entries`. Cada entrada requiere `company_id`, `aliases` (lista de nombres), `ticker`, `market` y `valid_from` (AAAA-MM-DD). `valid_to` es opcional y ambos límites son inclusivos. Cada cotización tiene su propia entrada. El operador aporta el catálogo histórico y su procedencia. La simulación requiere un titular mapeado. Sin fecha interpretable, sin candidatas en catálogo o con varias cotizaciones vigentes para la empresa, el ticker queda pendiente.

El motor reconoce un único candidato seguido de un verbo directo de una lista acotada al inicio del titular. Para candidatas cuyo papel siga dudoso consulta únicamente Qwen3-1.7B GGUF mediante `llama-server` local en `127.0.0.1:8080`, con el alias `qwen3-1.7b`. Usa candidatura cerrada, semilla 42, temperatura cero y respuesta JSON. La evidencia debe ser un fragmento literal con un alias que distinga a la candidata. Una respuesta sin respaldo deja el caso pendiente. El modelo resuelve referencia a empresa. El ticker se toma del catálogo y la polaridad se tratará en su propio paso. Se consultan como máximo 16 candidatas y titulares de hasta 2.000 caracteres por llamada.

En Windows, con el binario de llama.cpp disponible, ejecutar `llama-server -hf Qwen/Qwen3-1.7B-GGUF:Q4_K_M --alias qwen3-1.7b --host 127.0.0.1 --port 8080 --jinja`. Si se usa la distribución con ejecutable unificado, sustituir `llama-server` por `llama serve`. Referencias: [llama.cpp](https://github.com/ggml-org/llama.cpp/releases) y [GGUF oficial](https://huggingface.co/Qwen/Qwen3-1.7B-GGUF).

Impacto muestra las filas examinadas, las consultas, las propuestas, las pendientes y ejemplos con evidencia. El JSONL de la simulación conserva las decisiones propuestas por fila, las candidatas y el método. El resumen incluye las huellas del artefacto, del catálogo y de la instrucción. Estas propuestas se revisan antes de aplicar cambios a la base. La prueba con pesos reales, el catálogo histórico operativo y la validación en una muestra anotada quedan pendientes.

Una ventana CustomTkinter con pestañas principales por módulo y estado de ejecución visible en el módulo correspondiente. Las etapas pendientes se identifican como tales y no simulan éxito.

| Pantalla | Acciones | Salida |
|---|---|---|
| Fuente | Elegir origen, inspeccionar, resolver mapeo | Columnas, ejemplos, dialecto/hash |
| Auditoría | Modo/semilla, iniciar/cancelar, consultar problemas | Progreso, cuadre, gravedad, alcance, evidencias y estrategias razonadas |
| Tratamientos | Elegir estrategias por código, simular, confirmar y aplicar | Impacto por alcance, pendientes, conflictos y revisión validada en DuckDB |
| Base | Elegir revisión y tabla permitida | Recuentos y páginas |
| Medición | Puntuar, exportar/importar anotaciones | Revisiones, fallos y evaluación válida |
| Panel/análisis | Construir/verificar/ejecutar | n, exclusiones y bloqueos |
| Resultados | Elegir ejecución completa/exportar | Artefactos sin mezclar revisiones |

Solo hilo principal accede a Tk. Worker único de larga duración, cola de eventos inmutables y after(100,...). ProgressEvent: run_id, stage, kind:progress/warning/terminal, message, processed, total|null, unit, status|null, artifact_refs. Consolidar progreso si cola crece sin perder terminal/error. Porcentaje por bytes rotulado aproximado; 100 % tras validar/publicar, no contar líneas como registros.

Cancelar activa Event entre lotes; mostrar solicitud pendiente hasta cerrar recursos. No matar hilo durante transacción. Cerrar ventana con trabajo activo permite esperar/cancelar y espera estado terminal. Hashing/SQL fuera de callbacks. No compartir conexión entre hilos; con worker ocupado mostrar resúmenes cacheados y esperar consultas. Bloquear operaciones incompatibles y explicar conflicto de otro escritor.

CLI argparse: inspeccionar, auditar, simular, cargar, verificar; etapas científicas al implementarlas. --help con entradas/precondiciones/productos. Plan JSON es artefacto, no nueva configuración del proyecto.

    uv run software/backend.py verificar --suite contratos
    uv run software/backend.py verificar --suite auditoria
    uv run software/backend.py verificar --suite integracion
    uv run software/frontend.py

Códigos: 0 completado, 2 argumentos/pendientes, 1 error técnico/invariante, 130 cancelado. Verificar genera fixtures temporales dentro de funciones de backend, sin red/modelos reales por defecto; pruebas reales opt-in y diferenciadas. Limpiar solo destino temporal resuelto/verificado. No volcar datasets en consola.

Estado T041: la interfaz permite elegir o inspeccionar un CSV local, precargar FNSPID, confirmar D02, ejecutar o cancelar la auditoría y abrir ejecuciones guardadas. Muestra recuentos, controles pendientes, ausencias y concentración, y pagina evidencias de filas e intervalos. Las operaciones de backend se ejecutan en un hilo de trabajo. Las elecciones por código y motivo se guardan como borrador vinculado al informe y al CSV auditado. Simulación, confirmación, reglas para intervalos concretos, aplicación y DuckDB quedan pendientes.

Estado T042: la pestaña Impacto ejecuta y puede cancelar la simulación del borrador guardado, muestra resultados incrementales y retira de la vista la simulación anterior al guardar reglas distintas o cambiar de auditoría.

Estado T046: Auditoría es una pestaña principal de la aplicación del TFM. Contiene Fuente y ejecución, Informe, Incidencias y decisiones e Impacto. Noticias y tickers, Modelos, Asociaciones y Resultados tienen pestañas principales propias con estado pendiente. La navegación conserva el estado de la auditoría. La futura fase de modelos distinguirá puntuación y evaluación de las etapas con entrenamiento previsto.

Estado T051: Preparar muestra de prueba precarga el CSV local de 100.000 registros, el dialecto, mapeo, formato de fecha, semilla 42 y procedencia. Conserva la confirmación explícita del usuario antes de ejecutar. Abrir piloto abre un informe existente.

Estado T052: Abrir registro sustituye los accesos de selección de CSV por un selector con CSV de prueba y CSV completos. Muestra los dos pilotos locales y el original FNSPID si están disponibles y permite buscar otro CSV en ambas categorías. Los registros conocidos precargan formato y alcance; la confirmación explícita sigue siendo necesaria.

Estado T054: el selector limpia la inspección anterior al cambiar de registro. La interfaz y la CLI de incidencias solo abren ejecuciones finalizadas cuyo estado concuerda con el informe y sus productos, incluidos informes parciales fallidos. La paginación valida límites de SQLite y el filtro de año se limita al intervalo 1–9999.

Estado T056: los manifiestos deben declarar las referencias de salida y sus campos obligatorios. La inspección advierte cuántos registros tienen una anchura irregular y no propone ese delimitador, aunque se haya solicitado explícitamente.

Estado T065: la auditoría se organiza en Archivo, Decisiones e Impacto. El formato y mapeo se mantienen plegados hasta solicitarlos; la confirmación D02 permanece visible. Decisiones enumera una vez cada incidencia presente en el conjunto auditado, con filas afectadas, porcentaje, gravedad y decisión guardada. Al seleccionar una incidencia se muestra la recomendación y las alternativas disponibles; guardar crea una regla para todas las filas de ese tipo en esa auditoría, sin filtros por ticker, fuente o año. La consulta paginada de filas se abre aparte y es informativa; no modifica el alcance de la decisión. La simulación de impacto sigue siendo un paso separado.

Estado T068: para TICKER_MISSING, la lista global propone cuatro opciones: sugerir empresa desde titular y validar contra catálogo versionado (recomendada; no asigna coincidencias ambiguas), asignar manualmente con evidencia verificable, conservar para análisis de titulares sin vínculo a precios, o excluir del panel empresarial conservando la noticia. Las dos opciones de resolución se representan como revisión pendiente en impacto. La interfaz y el borrador permiten elegirlas para toda la incidencia; el catálogo, la adjudicación efectiva, el editor de asignaciones y la carga DuckDB quedan pendientes. Esta recomendación se basa en la decisión aceptada por el usuario tras el recorrido del original T067: aproximadamente 90 % sin cuerpo, por lo que el análisis de sentimiento usará titulares.

Estado T071: la interfaz solo precarga el original FNSPID desde `trabajo/csv_originales/`; los pilotos T040/T045 y sus botones de apertura se retiraron con los artefactos. El selector sigue permitiendo al usuario elegir un CSV y marcar alcance de muestra/completo. Las auditorías y pilotos eliminados deberán regenerarse antes de probar esos flujos.

Estado T073: «Seleccionar CSV…» abre directamente el diálogo nativo de archivos. El selector se inicia en `trabajo/csv_originales/` cuando existe; al cancelar no cambia la selección actual. Una ruta reconocida de FNSPID carga su mapeo y alcance completo. Cualquier otro archivo elegido se carga como muestra, con formato/mapeo genéricos para revisar y confirmar; el usuario puede ajustar el alcance antes de auditar. Verificación interactiva: la GUI arrancó con CPython 3.14.7; se seleccionó el original FNSPID y se observaron la ruta, el alcance completo, formato y mapeo precargados. Cancelar una segunda selección conservó la ruta y configuración. No se inspeccionó ni auditó el CSV.

Estado T074: el selector se inicia en `<raíz>/datos/`, donde están FNSPID y los siete CSV Yahoo, todos planos. FNSPID se identifica como archivo completo. Para otras rutas el alcance inicial continúa siendo muestra. Backend usa `<raíz>/output/` para staging de adquisiciones; publica las descargas CSV directamente en `datos/` y evita sobrescribir una fuente añadiendo sufijo de hash si el nombre ya existe con contenido distinto.

Propuesta de evaluación T069: separar detección de entidades y desambiguación semántica. Para titulares con dos o más candidatos, medir por separado detección de entidad, clasificación del papel y asignación correcta de empresa; crear una muestra estratificada de titulares con una empresa, varias empresas, comparaciones/rivalidad, adquisición/contraparte, alias ambiguos y ningún candidato. Dos revisores humanos pueden etiquetar papeles de forma independiente y adjudicar discrepancias antes de comparar reglas, modelo supervisado o LLM local. Mantener revisión humana para desacuerdos y ambigüedad. No implementar ni usar asignaciones del LLM en el panel hasta que el estudiante apruebe método, protocolo y umbrales a partir de esa evaluación.

### 15.24 Pruebas de aceptación

Pruebas internas de backend, fixtures temporales y aserciones independientes. Son requisitos futuros, no comprobaciones ya superadas.

| ID | Caso | Resultado exigido |
|---|---|---|
| V01 | 7 registros; 2 títulos vacíos, uno además fecha inválida | 7 parsed/0 rejected; códigos título=2/fecha=1; 2 filas afectadas y 3 incidencias para esos códigos |
| V02 | Registro7 copia del1; lotes2/3/10 | Igual grupo, representante1, conteos/muestras idénticos |
| V03 | Coma/comillas/salto dentro de titular | Un registro íntegro y líneas físicas correctas |
| V04 | 3 registros delimitados, uno con campo extra | 2 parsed+1 rejected=3 |
| V05 | Comillas sin cerrar al final | Incompleto, tramo desconocido y carga bloqueada |
| V06 | Ticker NA, medianoche, título vacío | NA conservado, incidencias separadas, hora no inventada |
| V07 | Decode inválido/original cambiado | Error explícito y sin publicación |
| V08 | Dos reglas excluyen misma fila | Combinado excluye1, no2 |
| V09 | Regla editada tras simulación | E_PLAN_STALE |
| V10 | Copia exacta/noticia con dos empresas | Procedencia y vínculos preservados |
| V11 | Cancelación/fallo disco en staging | Base previa intacta, sin éxito |
| V12 | Dos fechas con misma apertura | Una unidad empresa–sesión por sistema |
| V13 | Apertura100/cierre1=102/cierre20=110, simples en fixture | .02/.10/tramo=110/102-1 e identidad multiplicativa |
| V14 | Falta cierre20 o ajustes incompatibles | Objetivo no elegible/bloqueo según caso |
| V15 | id2label permutado y lotes distintos | Clases por nombre, claves y resultados equivalentes |
| V16 | Fallo modelo/título ausente/cero tokens | Estado explícito, no neutral/0 por defecto |
| V17 | Anotación ajena/duplicada/piloto mezclado | Rechazar hasta corregir |
| V18 | Join duplica PK panel | E_INVARIANT antes de regresión |
| V19 | D10 pendiente/matriz singular | blocked sin p-valor oficial |
| V20 | b=[.2,-.3], V=diag(.04,.09), c=[1,1] | Contraste -.1, varianza .13 |
| V21 | Etiqueta cruza frontera | Purga por intervalos y fechas completas |
| V22 | Cambiar solo datos de prueba | Transformaciones/alpha invariantes |
| V23 | Misma ejecución y después regla cambiada | Reuso íntegro, luego invalidar descendientes |
| V24 | Trabajo lento/cancelación/paginación UI | Responde, páginas limitadas, sin Tk desde worker |
| V25 | Otro cwd/segundo escritor | Rutas correctas/conflicto explicado |
| V26 | Hash igual y campos distintos en fixture | No deduplicar colisión |

V01 fija otros campos válidos y cuenta códigos concretos. V20 comprueba álgebra, no validez de estimador. V24 incluye revisión visual/manual registrada. Fixtures no prueban calidad real de FNSPID ni desempeño de FinBERT.

### 15.25 Orden de construcción y definición de terminado

Agente implementador: tareas secuenciales, prueba sintética significativa, implementación mínima y verificación antes de siguiente entregable. Conservar dos archivos y cambios previos. No operaciones Git destructivas; commits conforme a autorización disponible. Esta guía define el orden de implementación. Estado T027: P01 iniciado. CLI de diagnóstico y autoverificación operativas; frontend mínimo escrito, pendiente de prueba de apertura. Estado T028: P02 iniciado con adquisición local/HTTP(S), inspección muestral y lector estricto. Se verificó la vía local con fixtures. Estado T030: regresiones de T029 cubiertas en la suite fuente, con HTTP simulado. D01, verificación HTTP real, extracción ZIP y P03–P12 siguen pendientes.

| Tarea | Bloques/archivo | Consume → produce | Validación |
|---|---|---|---|
| P01 | backend contratos/manifiesto/CLI; frontend mínimo | Config → contexto/diagnóstico | Import sin efectos, --help, V25 rutas |
| P02 | backend fuente/lector | SourceSpec/CsvSpec → original/registros | V03–V07, V37, V46, V47 y V49 |
| P03 | backend auditoría/SQLite | Registros → informe/índice/muestras | V01–V06, V26, V45, V48 y V56 |
| P04 | frontend fuente/auditoría | API → vistas/cancelación | V24 |
| P05 | ambos tratamientos | Informe → plan/impacto | V08–V10, V32, V41–V44, V50–V51 y V56 |
| P06 | backend DuckDB/frontend base | Plan → revisión | V07, V11, V23, V25, V33, V38, V52–V54 |
| P07 | backend calendario/precios | Base+D05 → asignación temporal; D05+D06 → objetivos | V12–V14, V36, V39 y V57–V58 |
| P08 | ambos medición/anotación | Base+D07–D09 → puntuaciones/evaluación | V15–V17, V34, V40 y V55 |
| P09 | backend agregados/panel | Mapeo, objetivos, medición y D04/D08 → panel ancho | V12, V18, V30 y V53 |
| P10 | ambos análisis/resultados | Panel+D10 → resultados | V19–V20, V27–V29 y V55 |
| P11 opcional | backend Ridge | Panel+D11 → evaluación temporal | V21–V22, V31 y V35; condición 15.13 |
| P12 | ambos integración | Recorrido → reproducción | Suites completas V01–V58 y ejecución real diferenciada |

La columna de validación enumera los casos mínimos de cada tarea; P12 ejecuta la suite completa V01–V58. Esta asignación no modifica el contenido de los casos.

Terminado: API implementada, pruebas pertinentes superadas, artefactos trazables, fallos visibles y documentación fiel. P01–P06 avanzan sin decisiones estadísticas; etapas posteriores solicitan solo los pendientes necesarios. Si una respuesta tarda, continuar tareas independientes.

Casos transversales: multilineal/decode (P02), original/plan obsoletos (P05–P06), cancelación/transacción (P04–P06), duplicados entre lotes/colisiones (P03), clases ausentes/cobertura/matriz singular (P08–P10). Entrega informa etapas implementadas/bloqueadas, comandos reales, versiones y límites. No placeholders exitosos ni porcentajes inventados.

Fuentes oficiales para implementación: [CSV Python](https://docs.python.org/3/library/csv.html), [hilos Tkinter](https://docs.python.org/3/library/tkinter.html#threading-model), [concurrencia DuckDB](https://duckdb.org/docs/stable/connect/concurrency) y [scripts uv](https://docs.astral.sh/uv/guides/scripts/). Comprobar contra versiones instaladas; consulta documental no prueba compatibilidad.


### 15.26 Revisión matemática y lógica previa a implementación · T019–T022

**Alcance:** revisión documental, álgebra y contraejemplos sintéticos ejecutados. No certifica software inexistente, calidad de datos, potencia estadística ni validez empírica. Las decisiones D04–D11 se siguen resolviendo antes de su etapa; esta revisión corrige contratos y explicita condiciones matemáticas, sin elegir un estimador o agregación por el usuario.

#### 15.26.1 Rendimientos y ventanas

Para empresa i, sesión de entrada s, apertura ajustada compatible O_s y cierres C_s y C_{s+19}, todos positivos:

- Simples: r1=C_s/O_s−1; r20=C_{s+19}/O_s−1; r1_20=C_{s+19}/C_s−1.
- Identidad exacta: 1+r20=(1+r1)(1+r1_20). Por tanto r1_20=(r20−r1)/(1+r1), no r20−r1.
- Logarítmicos: l1=log(C_s/O_s), l20=log(C_{s+19}/O_s), l1_20=log(C_{s+19}/C_s); l20=l1+l1_20.
- r=exp(l)−1; no mezclar unidades decimales y porcentuales ni sumar retornos simples para obtener un acumulado.
- Apertura100/cierre102/cierre110: .02, .10 y .0784313725490196; diferencia simple .08 no es el tramo.
- El tramo cierre1–cierre20 contiene 19 intervalos cierre–cierre. La ventana principal comprende 20 sesiones, contando la entrada como primera.

T141 (18 de noviembre de 2026). `construir_panel` aplica esta convención de forma explícita: `end_1` es la sesión de entrada, `end_20` es la vigésima sesión distinta desde la entrada y `r_1_20` se calcula con el cierre de la entrada. La implementación anterior desplazaba una sesión las tres medidas. La suite `integracion` verifica el caso 100/102/110 y la identidad exacta. `entrenar_ridge` usa `r_1`, que no cruza fronteras de partición bajo esta convención; el uso de `r_20` exigiría un embargo explícito antes de cualquier partición temporal.

Si se usan precios ajustados, comprobar qué incorporan (splits/dividendos) y consistencia de apertura/cierre; no etiquetar automáticamente como rentabilidad total cualquier cociente de precios ajustados. La referencia de mercado debe admitir exactamente la ventana aprobada; si solo hay cierres, no sustituir apertura por cierre previo sin cambiar explícitamente el objetivo.

Los objetivos a 1 y 20 sesiones pueden tener muestras distintas por disponibilidad. Para comparar su evolución o estimar continuación/reversión usar además una comparación sobre claves comunes y declarar su n; no atribuir a duración una diferencia causada por selección de filas. Restar coeficientes de regresiones de r20 y r1 no estima automáticamente el coeficiente del tramo simple. Para log-retornos, la identidad de coeficientes requiere mismas filas, diseño y estimador lineal; tampoco autoriza restar errores estándar.

#### 15.26.2 Contraste de asimetría, signos y escalas

Plantilla descriptiva, no elección definitiva de estimador:

    y[i,s,h] = efecto_empresa[i] + beta_pos[h]*P[i,s]
               + beta_neg[h]*N[i,s] + gamma[h]'X[i,s]
               + theta[h]*mercado[s,h] + error[i,s,h]

P,N se codifican no negativos. D08 define indicadores e incrementos positivos comparables delta_pos/delta_neg. Bajo beta_pos>0 y beta_neg<0:

    A = beta_pos*delta_pos + beta_neg*delta_neg
    magnitud_negativa - magnitud_positiva = -A

A<0 corresponde a predominio negativo bajo esos signos; A>0 al positivo. H1 es direccional en ese sentido; H2 plantea asimetría sin dirección fijada en su redacción vigente. D10 deberá fijar pruebas unilaterales/bilaterales, umbral y multiplicidad antes de resultados. No elegir cola después de ver signos ni dividir mecánicamente por dos un p-valor bilateral sin comprobar dirección/distribución. Si los signos esperados no se cumplen, informar A pero no llamarlo diferencia de magnitudes sin matización; contrastar valores absolutos sería otro problema, no una sustitución silenciosa.

Con c incorporando deltas en posiciones correctas y ceros en controles: A=c'b, Var(A)=c'Vc. Para dos coeficientes:

    Var(A)=delta_pos²*Var(beta_pos)+delta_neg²*Var(beta_neg)
           +2*delta_pos*delta_neg*Cov(beta_pos,beta_neg)

V20 con covarianza cero es correcto pero insuficiente. Ejemplo adicional: b=(.2,−.3), deltas=(1,1), V=((.04,.03),(.03,.09)): A=−.1, Var=.19, SE=sqrt(.19), no sqrt(.13). No sumar SE ni descartar la covarianza. Distribución crítica y grados de libertad corresponden a D10 y al procedimiento de covarianza elegido; no asumir siempre normal/1.96.

Si x se transforma a z=(x−media)/sd, el coeficiente gamma=beta*sd y un incremento original delta se representa como delta/sd. Contraste correcto gamma_pos*delta_pos/sd_pos + gamma_neg*delta_neg/sd_neg. Sumar gammas prueba simetría por desviaciones típicas, una hipótesis distinta. sd cero bloquea esa transformación. Confirmar matriz V simétrica, dimensión/nombres coincidentes y forma cuadrática no negativa salvo redondeo numérico documentado; no forzar una varianza materialmente negativa a cero.

#### 15.26.3 Agregación, identificación y muestra

Probabilidades FinBERT suman uno. Si las tres se promedian sobre exactamente las mismas noticias y pesos, P+N+U=1. Incluir P,N,U y constante/efectos de empresa genera colinealidad exacta. Usar una parametrización identificada decidida en D08/D10, sin eliminar columnas arbitrariamente. Con P,N y neutral como referencia, incrementar P manteniendo N fijo reduce U; no equivale a «añadir una noticia positiva» manteniendo todo lo demás constante. En sesiones con U cercano a cero, algunos incrementos no son factibles: comprobar soporte antes de interpretar contrastes.

Si se usan conteos de etiquetas exhaustivas, n_pos+n_neg+n_neutral=n_total; incluir todos esos conteos y el total también es redundante. No confundir neutralidad por clasificador con cero palabras de diccionario; D07 fija el mapeo del diccionario a etiquetas para poder calcular F1.

Dos agregaciones distintas: media_j(c_pos,j/tokens_j) pondera titulares por igual; sum_j(c_pos,j)/sum_j(tokens_j) pondera por longitud. Con noticias (1 término positivo/2 tokens) y (0/100), dan .25 y 1/102≈.009804. Ninguna es una corrección automática de la otra; D08 decide y documenta denominadores, noticias elegibles y pesos. Usar igual conjunto de noticias/denominador para polaridades comparadas. No calcular positiva solo entre positivas y negativa solo entre negativas sin explicitar cambio de medida y casos vacíos.

Preservar diferencias entre conteo de filas originales, noticias canónicas y vínculos empresa–noticia. Evaluar cobertura e intersección de ambos sistemas tras exclusiones; un fallo de modelo no es neutral ni puede desaparecer del denominador sin registro. Rejilla de sesiones conserva categorías de ausencia; agregados con indicadores desconocidos necesitan NULL y status, no cero automático.

Una muestra de empresas elegida por disponibilidad no representa necesariamente todo el mercado; registrar supervivencia/cambios de ticker y límites de selección. La elección por cobertura se hace sin rendimientos. Ventanas solapadas y errores comunes impiden tratar filas como independientes. Esta revisión no fija potencia ni garantiza inferencia con diez empresas. Si se añaden efectos fijos completos por fecha, un benchmark idéntico para todas las empresas de esa fecha queda absorbido; evitar exigir ambos coeficientes identificables.

#### 15.26.4 Temporalidad, particiones y Ridge

Sin hora, «terminar la jornada» significa disponibilidad al final del día calendario bajo la convención de zona aprobada, no asumir que toda noticia fechada ese día existía al cierre bursátil. Zona desconocida implica supuesto explícito/aptitud condicional, no garantía absoluta contra fuga. Antes de asignar sesiones, D05 debe fijar la zona y revisión del calendario, el instante de disponibilidad para horas conocidas, el corte previo o coincidente con la apertura, la regla de igualdad y el tratamiento de instantes sin zona fiable. Registrar la apertura elegida y el motivo de aplazamiento o indeterminación. Una apertura anterior a la disponibilidad es inválida. Si se permite igualdad, D05 debe justificar que la información podía usarse en esa apertura. La hora conocida antes de la apertura puede cambiar la sesión de entrada según la regla aprobada; hasta entonces no hay asignación definitiva.

Definir para cada variable feature_available_at y para cada objetivo label_available_at, incluyendo retrasos conocidos de publicación de datos. Requisito para entrenar antes de una predicción en t_fit: etiquetas y transformaciones de ajuste usan solo información disponible estrictamente antes de t_fit, salvo igualdad justificada por protocolo. Por defecto operativo conservador, igualdad se purga hasta que D11 resuelva ese caso. Aplicar también a validación frente a prueba y a reajuste final.

Para preservar «fechas completas», si una observación que se iba a usar en entrenamiento obliga a purgar su fecha, purgar todas las empresas elegibles de esa fecha en ese conjunto/horizonte. Distinguir esta purga de ausencias originales del panel; no fabricar observaciones faltantes. Usar mismas claves purgadas entre las tres variantes. La ventana histórica de un predictor puede remontarse a entrenamiento al predecir validación: no es fuga si era conocida; el problema es usar futuro.

Ridge minimiza, según la convención de scikit-learn, ||y−Xw||²+alpha*||w||². No intercambiar sin conversión alpha de una implementación que divide la pérdida por n. Penalización e intercepto/codificación según D11, escalado entrenado solo en entrenamiento. Ridge puede dar solución estable con colinealidad, pero eso no valida la identificación de coeficientes del análisis principal.

MAE=(1/n)sum|y−pred|, misma población por variante/horizonte. Mejora absoluta=MAE_base−MAE_texto, positiva significa menor error; mejora relativa=(MAE_base−MAE_texto)/MAE_base si MAE_base>0; si base=0, relativa NULL. Comparar pérdidas emparejadas y no muestras diferentes; incertidumbre, si se estima, respeta dependencia temporal/empresas. Un MAE menor en un conjunto no demuestra por sí solo significación ni utilidad económica.

#### 15.26.5 Validación humana y métrica

F1_k=2TP_k/(2TP_k+FP_k+FN_k); macro F1=media sobre las clases predefinidas por D09, no sobre las que casualmente prediga el modelo. Denominador cero se trata según regla explícita de D09 y se informa; no eliminar silenciosamente clases difíciles ni fijar desempeño perfecto. Una clase sin soporte humano limita evaluación aunque el software pueda producir un número.

Calcular acuerdo entre etiquetas originales, antes de adjudicar; coincidencia con etiqueta adjudicada no es acuerdo entre evaluadores. D09 fija medida de acuerdo; no se presupone kappa ni umbral aceptable. Muestreo estratificado/desbalanceado cambia la población evaluada: informar cuotas y soportes, no presentar una muestra dirigida como desempeño poblacional. Si se pondera, justificar pesos; F1 es no lineal y no basta promediar F1 de estratos para recuperar F1 global.

#### 15.26.6 Lógica de auditoría, datos y hashes

El cuadre de registros prueba consistencia del lector con el dialecto aprobado, no verdad absoluta del archivo. csv.reader debe usar strict=True para que V05 no acepte silenciosamente comillas abiertas; no basta decode estricto. Configuración real se registra. Un registro con longitud excesiva o delimitación rota produce tramo desconocido y bloqueo de auditoría completa, no salto silencioso.

Partición de disposiciones se calcula sobre filas fuente delimitadas y por alcance:
baseline=kept+excluded+pending; marked_kept<=kept. Declarar si rejected está incluido en baseline; contrato vigente T019: incluir todos los registros delimitados, con rechazados estructurales como excluded para alcance analítico. Una auditoría con tramos desconocidos no permite baseline global verificable.

Deduplicación exige distinguir disposition de contribución: copia retirada como observación independiente puede conservarse como evidencia y en news_provenance. Registrar reason=duplicate y representative_source_row_id. Conteo de filas fuente excluidas por duplicación no equivale a número de noticias eliminadas ni a vínculos perdidos. Carga compara con preview cada métrica de su misma granularidad, no kept_count con COUNT(news). Si se conserva la fila de procedencia duplicada en source_rows, status=provenance_only, nunca evidencia de que contribuye dos veces al panel. Las filas rechazadas estructuralmente permanecen solo en auditoría.

Plan/previsualización/manifiesto pueden contener su hash; no calcular un punto fijo del propio hash. Definir payload de plan excluyendo plan_sha256; payload de preview excluyendo preview_sha256. Un ArtifactRef.sha256 externo se calcula sobre bytes finales del archivo completo. No exigir que hash del payload coincida con hash de archivo. El manifiesto no incluye su propio digest dentro de outputs: si se desea, usar sidecar externo. Filtrar timestamps/UUID de fingerprint de reutilización no permite eliminar reglas, semillas, fuentes o revisiones relevantes.

Límite de fuente/revisión: schema v1 admite una fuente de noticias por revisión depurada; múltiples fuentes exigen revisión explícita del contrato, no reutilizar ordinales sin source_sha256. Calendario y revisiones de precios/mapeo/agregación quedan ligados explícitamente al panel en manifiesto y metadata; unicidad de PK por sí sola no impide mezclar revisiones incompatibles. No agrupar por ticker sin identidad validada.

##### 15.26.7 Casos de aceptación añadidos en T020

| ID | Caso | Resultado exigido |
|---|---|---|
| V37 | Inspección con codificación y columnas sin confirmar | Propuestas y ambigüedades visibles; auditoría completa bloqueada hasta D02 |
| V38 | Simular y confirmar; modificar después informe o regla | Verificación falla con E_PLAN_STALE; revisión DuckDB previa intacta |
| V39 | D05 resuelta y D04/D06 pendientes | Asignación temporal disponible; objetivos y panel bloqueados por sus requisitos propios |
| V40 | CSV con batch_id de otra tanda y algunos item_id coincidentes | Rechazo por identidad de tanda, revisión o ítems; anotaciones anteriores intactas |

#### 15.26.8 Casos de aceptación añadidos en T021

| ID | Caso | Resultado exigido |
|---|---|---|
| V41 | Auditoría con duplicados, titulares vacíos, huecos y extremos | Problemas priorizados con evidencia, alcance y estrategias aplicables. Ninguna recomendación queda aplicada por defecto |
| V42 | Usuario elige consolidar duplicados y excluir títulos vacíos solo de sentimiento | Simulación y carga reconciliadas por alcance. Procedencia preservada y elegibilidad diferenciada |
| V43 | Cambio de selección después de simular o validación posterior fallida | Nueva simulación requerida o publicación rechazada, con revisión anterior intacta |
| V44 | Hueco con cobertura desconocida y valor extremo plausible | Se conservan como incidencias explícitas. No se imputan noticias ni se eliminan observaciones automáticamente |

#### 15.26.9 Casos límite añadidos en T022

| ID | Entrada o situación | Resultado exigido |
|---|---|---|
| V45 | Cero bytes, cabecera sola, o todas las filas excluidas | Estados diferenciados, denominadores cero como null y revisión activa preservada |
| V46 | BOM permitido, dos nombres de columna que colisionan al mapear, cabecera vacía | BOM tratado al inicio. Mapeos ambiguos bloqueados antes de perder campos |
| V47 | Campo con saltos entre comillas, última fila sin salto, filas corta y larga | Registros válidos contados una vez y rechazos localizados reconciliados |
| V48 | Bytes ilegales o campo excesivo con frontera no fiable | Tramo desconocido, auditoría incompleta y publicación bloqueada |
| V49 | Ticker NA válido, valor vacío y espacios, literal con ceros iniciales | Clasificación por columna y original preservado |
| V50 | Fecha imposible, día/mes ambiguo y hora ambigua o inexistente por cambio horario | Estados explícitos, ninguna sesión inferida sin evidencia |
| V51 | Exclusiones que eliminan una fuente en un periodo | Mostrar pérdida del estrato y denominadores antes de confirmar |
| V52 | Reintento del mismo plan y cancelación durante escritura | Sin duplicación lógica y revisión activa intacta al cancelar |

#### 15.26.10 Comprobaciones y cierre de revisión

Ejecutadas en runtime Node durante T019: 100 combinaciones de tres precios positivos para verificar identidades simples/logarítmicas; ocho comprobaciones adicionales de covarianza no nula, cambio de escala, restricción de simplex, agregaciones distintas, aritmética macro F1, unión/partición de incidencias, purga por fecha y signo de mejora MAE. Son comprobaciones algebraicas externas al futuro backend; no constituyen sus tests ni un backtest. Semilla no utilizada: cuadrícula determinista. Además se ejecutó en Python un CSV con comillas sin cerrar: strict=False lo aceptó y strict=True produjo csv.Error («unexpected end of data»), confirmando el fallo de contrato corregido.

Casos adicionales obligatorios para implementación:

Los casos V27–V36 se definieron en T019 y conservan su numeración original; las subsecciones 15.26.7–15.26.9 recogen los añadidos en T020–T022, por lo que el orden de lectura no coincide con el ordinal.

| ID | Caso | Resultado |
|---|---|---|
| V27 | V20 con covarianza .03 | Varianza .19, no .13 |
| V28 | Escalar P por sd=2 y N por sd=4 | Contraste en incrementos originales invariante con pesos delta/sd |
| V29 | P+N+U=1 e intercepto | Detectar diseño singular antes de inferencia |
| V30 | Titulares con proporciones 1/2 y 0/100 | Media .25 y razón agrupada 1/102; no confundir funciones |
| V31 | Una empresa de fecha A termina etiqueta tras frontera | Purgar fecha A completa conforme a política, sin afectar fechas válidas |
| V32 | Plan con plan_sha256 incluido | Hash payload reproducible excluyendo campo propio; hash de archivo independiente |
| V33 | Dos filas fuente exactas y una noticia canónica | Procedencia de ambas, una contribución y conteos separados |
| V34 | Matriz de confusión [[2,0,0],[0,1,0],[0,1,0]] | F1 por clase 1,2/3,0; macro=5/9 |
| V35 | MAE base2 y texto1.5; luego base0 | Mejora .5/relativa .25; relativa NULL con base0 |
| V36 | Fecha sin hora y titular publicado tras cierre | No asumir disponibilidad al cierre ni adelantar entrada sin D05 |

Resultado: identidades principales correctas; omisiones/ambigüedades anteriores corregidas y condiciones añadidas. Se puede implementar infraestructura y auditoría; no se certifica cerrada la parte inferencial hasta resolver D08/D10 y verificar datos. Mantener la resolución progresiva decidida por el usuario.

Fuentes primarias contrastadas: [contrastes lineales statsmodels](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.RegressionResults.t_test.html), [macro F1 scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.f1_score.html), [Ridge scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Ridge.html) y documentación CSV de 15.25. Las definiciones algebraicas anteriores se derivan de sus fórmulas, no de resultados empíricos.


#### 15.26.11 Casos de aceptación añadidos en T025

| ID | Caso | Resultado exigido |
|---|---|---|
| V53 | Calendario y medición en revisiones sucesivas; intento de ampliar un padre que dejó de estar activo | Cadena e insumos explícitos; E_REVISION_STALE ante padre obsoleto; sin mezclar ramas |
| V54 | Dos procesos intentan publicar; interrupción antes y después del commit | Solo un escritor. Antes del commit se conserva la revisión anterior; después se reconstruye el estado desde el registro si los productos son íntegros |
| V55 | Evaluación final compatible; evaluación piloto, incompleta o con medición distinta | Solo la evaluación final íntegra y compatible habilita el análisis oficial |
| V56 | Hueco sin filas y sin evidencia de ausencia real | Visible como unknown con clave de intervalo; simulación conserva los recuentos por fila y muestra el efecto por intervalo |
| V57 | Instante conocido antes de la apertura, justo al corte y después del cierre | Sin D05 se bloquea la asignación definitiva. Con una regla de prueba, verificar cada frontera y que ninguna apertura preceda a disponibilidad |
| V58 | Fecha sin hora en festivo y dos publicaciones asignadas a la misma apertura | Con calendario de prueba, usar la primera apertura posterior al fin del día local; agregar ambas en una unidad empresa–sesión |
| V59 | Informe con varias incidencias distribuidas entre tickers, fuentes y años | Mostrar cada tipo una sola vez con el total auditado, recomendación y alternativas; guardar la elección por tipo para todas sus filas; la consulta de filas separada solo inspecciona y pagina evidencia |

| V60 | Ticker ausente, titular con un alias verificado, titular ambiguo con dos empresas, alias sin evidencia, o asignación manual | Ofrecer las cuatro decisiones globales; solo candidato único validado puede resolverse; ambigüedad y asignación manual sin evidencia quedan pendientes; conservar sin ticker permite titulares pero no join a precios; exclusión afecta solo al panel empresarial; conservar fila original, ticker observado y procedencia |
| V61 | Titulares “A compra B”, “A supera a B”, “proveedor de A afectado por decisión de B”, alias ambiguos y titular sin contexto | Separar entidades detectadas de papel semántico; registrar sujeto/actor/contraparte/comparación/indeterminado con evidencia; ni diccionario ni LLM asignan automáticamente por sí solos; casos inciertos quedan sin vínculo o para revisión humana; evaluar modelo con muestra adjudicada y métricas por papel antes de habilitarlo |
| V62 | Conversión de Yahoo JSON.XZ a siete CSV, 169 campos comunes, NaN y 51.272 declarados vs 70.974 contados | Verificar hashes/tamaños fuente y salida; contar todos los objetos; documentar que 51.272 coincide con listas de un ticker y no resolver la diferencia sin evidencia; registrar zona temporal ausente; serializar listas/objetos como JSON en celdas y normalizar no finitos a NULL; conservar huellas comprimidas en procedencia y marcar el resultado como exploratorio, no auditoría |
| V63 | Instalación limpia con ocho CSV planos en `datos/` y sin artefactos piloto | La interfaz abre `datos/`, reconoce FNSPID y carga su configuración; otros CSV parten como muestra; nuevas descargas CSV se publican planas con metadatos de procedencia; no se sobrescribe un archivo distinto y el FNSPID conserva su SHA256 |
| V64 | Abrir el selector, elegir FNSPID, elegir otro CSV, cancelar | Se abre directamente el diálogo de archivos; FNSPID carga mapeo/alcance conocido, otro archivo entra como muestra revisable, cancelar preserva el estado anterior |

#### 15.26.12 Preparación para FinBERT y plan de calidad (T135)

El botón «Preparar datos» evalúa el borrador guardado de una auditoría completa, aplica sus mitigaciones y normaliza el resultado de esa evaluación. Si supera el control de calidad, publica una revisión DuckDB. «Aplicar sentimiento» lee el puntero de publicación y verifica las huellas del manifiesto y la base antes de puntuar la revisión elegida. Impacto y operaciones manuales quedan disponibles para inspección. La ausencia de base activa se comunica en pantalla.

Plan de calidad y estado de cada comprobación:

1. Reconciliar cobertura por noticia y por asignación. La medición muestra titulares aptos, vacíos y noticias sin vínculo aceptado. Excluir vacíos de la entrada del modelo. La revisión muestral activa tiene 20.000 noticias, 17.842 titulares aptos y 2.158 sin vínculo aceptado. No se detectaron titulares vacíos. Propuesta pendiente de contrato: persistir una puntuación por titular válido, incluidos los titulares sin vínculo, y derivar su relación con empresas por separado.
2. Verificar limpieza conservadora y deduplicación exacta. Mantener texto original y copia normalizada, conservar negaciones, números y puntuación. Pasaron las pruebas de HTML, duplicados exactos y procedencia. Auditar repeticiones aproximadas antes de convertirlas en exclusiones.
3. Evaluar idioma y truncamiento. FinBERT registra truncamiento por resultado y rechaza probabilidades inválidas en la revisión calculada. Incorporar un diagnóstico de idioma con categoría indeterminada y calibrarlo con titulares etiquetados antes de filtrar.
4. Validar una muestra estratificada de vínculos, con adjudicación humana y tasas de error por método. La revisión activa aporta 3.136 asignaciones de catálogo, 613 de Qwen y 14.093 de ticker de origen. Registrar homónimos, vigencia histórica y vínculos a contrapartes. Estas cifras describen cobertura, no exactitud.
5. Validar sentimiento con etiquetas humanas independientes del precio. Interpretar FinBERT como polaridad del titular. En titulares con varias empresas, comprobar por separado si existe evidencia para atribuir polaridad específica a cada una antes de usar esa variable en el panel.

Validación técnica: recorrido sintético desde decisiones guardadas hasta una base publicada en raíz aislada, resolución por el puntero, recuentos de cobertura y callbacks. Los recuentos reales se verificaron en solo lectura. Las comprobaciones humanas, el control de idioma y el nuevo contrato de persistencia quedan pendientes.

#### 15.26.13 Control automatizado de calidad para FinBERT (T136)

El usuario descarta la revisión humana como requisito operativo del preprocesamiento. La medición puntúa una vez cada titular válido en la revisión activa y guarda una fila en sentiment_titles por noticia y medición, incluso sin empresa. Las asignaciones aceptadas conservan la proyección compatible en sentiment. La consulta informa la distribución por titular en nuevas mediciones y puede leer mediciones anteriores. La exportación incluye los titulares no vinculados con columnas empresariales vacías. Los titulares vacíos no reciben puntuación.

Cada medición valida el recuento de titulares aptos, la etiqueta y las probabilidades. Conserva el truncamiento e informa indicios de idioma por escritura y palabras funcionales, con categoría indeterminada y sin exclusión automática. Los recuentos por método y los desacuerdos entre ticker observado e inferido sirven de diagnóstico empresarial. Un desacuerdo puede reflejar un vínculo alternativo legítimo. Se mantienen los controles de procedencia, deduplicación exacta y limpieza conservadora de la preparación. Los solapamientos editoriales probables se conservan como aviso.

El informe automático comprueba cobertura y consistencia técnica. La exactitud semántica de los vínculos, la validez del idioma inferido y la precisión de FinBERT quedan sin estimación empírica independiente. FinBERT mide polaridad global del titular. La proyección a varias empresas no mide polaridad específica por empresa. La política operativa de esta sección sustituye la revisión humana propuesta en los puntos 4 y 5 de 15.26.12 para este flujo. Cualquier modificación del protocolo académico de evaluación del estudio se documenta en su etapa correspondiente.

T141 (18 de noviembre de 2026). Revisión integral del software con dos lecturas independientes y correcciones verificadas. Estado técnico: el recorrido P01–P11 está implementado y comprobado con datos sintéticos y con las suites internas, incluidas las regresiones nuevas de ventanas canónicas, lectura de medición guardada y asignación temporal sin `company_id`. Las etapas científicas escriben solo sobre copias de trabajo: `_exigir_copia_trabajo` impide modificar la revisión publicada. La interfaz expone anotación y adjudicación, bloquea «Preparar datos» cuando el gate de calidad está cerrado y distingue cancelación de error. No se ha ejecutado el estudio real, no se ha publicado revisión y no se han tomado decisiones científicas nuevas. P11/Ridge sigue condicional; D08–D11, método principal, escalas de agregación, estimador e inferencia, población, periodo, referencia de mercado y precio ajustado permanecen pendientes. Ver T141 de `DIARIO_IA.md` para el detalle de hallazgos, comprobaciones y deuda menor documentada.


T142 (19 de noviembre de 2026). Auditoría de completitud solicitada por el usuario. Se matiza la afirmación de T141 «P01–P11 implementado»: existen funciones para esas etapas, pero no cumplen aún todo el contrato vigente. P08 no implementa preparación/importación de tandas verificadas ni evaluación macro F1/matriz/acuerdo; su exigencia humana deberá reconciliarse con la decisión T136 de no exigir revisión humana. P09 fija medias y cobertura complete sin resolver D08 ni verificar cobertura. P10 ejecuta OLS clásico y contraste sin covarianza, sin bloqueo por D10 ni evaluación compatible; no constituye inferencia oficial conforme a 15.22/15.26. P11 fija lambda=1 y carece de selección en validación y comparación de tres variantes. P12 no acredita cobertura completa V01–V58 ni recorrido real final. Verificación fresca: contratos, auditoria, tratamientos, duckdb, limpieza e integracion superadas; fuente falla con E_PUBLISH al publicar el CSV sintético (causa no diagnosticada, puede depender del entorno). Sintaxis y callbacks UI correctos; aviso de fuente gráfica de CustomTkinter. Revisión sin cambios de código ni ejecución del estudio real. No se considera completa la implementación.


#### 15.26.14 P08: medición y evaluación sin revisión obligatoria (T143)

Implementado en los dos archivos existentes. `evaluar_mediciones` genera `evaluacion_mediciones.json` por titular: cobertura, titulares aptos sin puntuación, etiquetas, indicios de idioma, truncamiento, probabilidades/frecuencias finitas, proyección a asignaciones aceptadas y desacuerdos sobre claves comunes. Conserva mediciones, escalas nativas, reglas, código y huellas. El desacuerdo entre métodos es acuerdo descriptivo, no precisión frente a verdad; sin referencia, `predictive_performance=null` y `reference_evaluation=not_measured`. No se mezclan frecuencias léxicas con probabilidades FinBERT.

Ruta opcional: `preparar_anotacion` crea manifiesto y plantilla ciega, con muestreo hash por asignación (semilla explícita), empresa/titular/protocolo, sin predicciones ni precios. Registra reservas en `annotation_batch_items` de la copia de trabajo, excluyendo por noticia los ítems de la fase opuesta, incluso antes de importar etiquetas. La separación piloto/final se garantiza dentro de esa copia y sus descendientes que conserven las reservas; no se acredita frente a copias divergentes no reconciliadas. Importación transaccional: verifica huella del manifiesto y plantilla, población, fase, reserva, claves, evaluador, etiquetas, duplicados y omisiones; no sobrescribe y publica `importacion_referencias.json` con huella del CSV. `evaluar_anotaciones` valida la integridad de las mediciones/proyecciones, exige dos evaluadores declarados, conserva el acuerdo de etiquetas originales y requiere adjudicar desacuerdos. Publica `evaluacion_referencia.json` con referencias, mediciones seleccionadas y huellas de etiquetas/adjudicaciones. Pilotos, referencias incompletas o predicciones corruptas quedan `blocked`, sin métricas finales.

Convenciones implementativas explícitas de la IA: orden fijo positive/negative/neutral; macro F1 sobre las tres clases, F1=0 para denominador cero y soportes/clases ausentes visibles; muestra vacía produce métricas null. Acuerdo observado, no umbral de aceptación ni kappa implícitos. Referencia por asignación noticia–empresa; el modelo puntúa el titular y proyecta el resultado, lo que no equivale a sentimiento específico por empresa. Estos valores son convenciones reproducibles de la herramienta, no decisiones de validación científica preespecificadas por el usuario.

Diccionario: lectura validada de CSV Loughran–McDonald o formato word/sentiment, rechazo de recurso vacío, indicadores no finitos y palabras en ambas polaridades. `measurement_id` incluye SHA256 del recurso y del código; manifiesto con origen/recurso/salida. Sin titular o sin tokens léxicos: `not_scored`, motivo explícito y valores null; nunca neutral por defecto. La regla de etiqueta compara recuentos positivos/negativos; no aplica negación y lo declara exploratorio pendiente de D07. El usuario debe aportar el recurso real; las pruebas usan un léxico sintético.

FinBERT: revisión de Hugging Face resuelta a commit (o huella de archivos para modelo local), tokenizador fijado a esa revisión, máximo 512 tokens, clases por nombre validado, caché exacta del texto puntuado y expansión a noticias/empresas. Arranque con lote pequeño, reducción acotada ante OOM y alternativa CPU registrada; la GPU/OOM real no se ha probado en T143. No se ocultan fallos como neutral.

Interfaz: Modelos → Evaluar mediciones; preparación, importación y evaluación de referencias son opcionales. CLI: `evaluar-mediciones`, `preparar-anotacion`, `importar-anotaciones`, `evaluar-anotaciones`, todos con `--salida`; sentimiento admite `--revision-modelo`. Las escrituras de referencias requieren copia de trabajo; la guarda también rechaza revisiones publicadas inactivas y registros de publicación en raíces aisladas. P09–P11 no se amplían.

Verificación T143: suite nueva `medicion` superada, con V15/V16/V17/V34 y regresiones de separación de fases e integridad. Modelo BERT diminuto creado localmente con semilla torch 42, etiquetas permutadas y pesos aleatorios: lotes 1 y 4 equivalentes, truncamiento registrado, caché de texto comprobada y fuente inalterada. No es una prueba de desempeño de ProsusAI/finbert. Pruebas con Python 3.14.7, DuckDB 2.0.0, torch 2.11.0 y transformers 4.57.6 desde el entorno uv ya disponible, sin instalar dependencias. También se probó durante el desarrollo con torch 2.15.0/transformers 5.23.0 del venv auxiliar; se distingue ese entorno del declarado. Compilación/sintaxis, callbacks UI y ruff E9/F63/F7/F82/F841/B023 correctos. Resultado global: contratos, auditoria, tratamientos, duckdb, limpieza, medicion e integracion superadas; fuente falla con E_PUBLISH. Un enlace duro mínimo independiente reproduce PermissionError/WinError 5 en este entorno; no se ha verificado esa suite fuera de la restricción de enlaces. `uv run --offline` no pudo escribir su caché del sandbox; se ejecutó directamente el Python del entorno uv existente. No hay estudio real, pesos reales de FinBERT ejecutados, publicación de revisión ni prueba de capacidad sobre 13 millones de noticias; D07 científico, P09–P12 y desempeño empírico no se dan por cerrados.


#### 15.26.15 P09–P12 y propuesta pendiente de aprobación (T144)

**Petición y decisión del usuario:** completar agregación/cobertura, covarianza/gates, Ridge opcional y acreditación. Al preguntar por los pendientes científicos y recursos, el usuario eligió «Preparar propuesta metodológica para aprobar» e «Investigar fuentes públicas y proponer adquisición». Por tanto, no se han aprobado D04/D06/D07/D08/D10/D11 ni se ha autorizado un estudio oficial, compras o cambios de política basados en resultados. La propuesta concreta está en `maestro §16.1`; las tres plantillas en `pruebas/T144/propuesta/` mantienen `confirmed=false`, y población/identificadores materiales pendientes. No son configuración aceptada del estudio.

**P09 implementado como opciones explícitas:** `construir_panel(..., config=...)` exige población, periodo, revisiones de mapeo/precios/cobertura, política de ajuste y agregación. Media por titular o razón agrupada de términos (esta última solo LM), mapa `aggregate_membership`, rejilla empresa–sesión y estados distintos para `complete`, `no_news`, `unknown`, `gap`, `score_gap` y `temporal_gap`. La cobertura completa solo viene de evidencia declarada con procedencia, importable mediante CSV y revisión; no se deduce de presencia ni de ausencia de noticias. `observed_news_only` permite un análisis condicionado a titulares observados manteniendo cobertura unknown y etiqueta `eligible_observed`; no transforma sesiones vacías desconocidas en ceros. Asignaciones temporales pendientes o faltantes no se convierten en no_news. Configuración, medición, precios, evidencia, calendario, entrada y resultados tienen snapshots verificables; cambios invalidan descendientes. Los retornos usan extremos de XNYS reales: una cotización ausente no desplaza la sesión veinte. Apertura/cierre deben ser finitos, positivos y tener política de ajuste compatible; importación transaccional conserva la versión previa ante error/cancelación.

**P10 implementado como opciones explícitas:** OLS con intercepto y efectos de empresa opcionales, control opcional `news_count`, covarianza clásica, HC1, agrupada por empresa o agrupada en empresa/sesión. No se sustituye silenciosamente otro estimador, benchmark o control solicitado no soportado. SVD verifica rango; pseudoinversa del diseño de rango completo evita invertir ecuaciones normales mal condicionadas. Se conservan matriz, claves, nombres de coeficientes y covarianza completa. Contraste `c'β` con varianza `c'Vc`, alternativas explícitas, multiplicidad/alpha configurados, claves comunes entre horizontes, diagnóstico de soporte/simplex y signos esperados. Covarianza inválida, contraste sin varianza positiva, pocos grupos, panel modificado, revisión obsoleta o metodología ausente bloquean antes de publicar resultados. Referencia asintótica normal explícita, sin garantía por mero número de grupos. La ruta de referencia humana continúa opcional por T136; si se aporta, un gate verifica fase final, población/protocolo, medición y predicciones. No hay p-valores oficiales con una configuración sin confirmar.

**P11 implementado, sigue opcional:** tres variantes exactas del alcance: referencia sin polaridad, referencia+LM y referencia+FinBERT, sobre mismas claves/objetivos. Se exigen ambos paneles compatibles y D11 explícita. Cortes por fechas completas, purga de fechas cuando una etiqueta termina en o tras la primera apertura del siguiente conjunto, escalado solo entrenamiento, intercepto sin penalizar, lambda escogido por MAE de validación por variante, desempate menor lambda y reajuste opcional con supervivientes de entrenamiento+validación. Prueba no modifica selección. Informe con modelos, transformaciones, claves, pérdidas, predicciones, mejoras absolutas y relativas (null si MAE base cero). Las variantes y parámetros de la propuesta no se han activado sobre datos reales.

**Publicación e integridad:** padre físico activo comprobado bajo `BEGIN IMMEDIATE`, raíz aislada soportada, E_REVISION_STALE ante otra rama/población y E_DATABASE_LOCKED al competidor. Se verifican tablas fuera de alcance, manifests y hashes; etapas calendar/measurement/panel producen hijas inmutables. Cancelación tras mover pero antes de commit elimina el staging movido y conserva el padre; una interrupción de notificación después del commit se recupera consultando el puntero y sus hashes. Se corrigió la guarda previa, que comparaba la carpeta registrada con el fichero: ahora añade `datos.duckdb` y rechaza padres activos e inactivos. La revisión operativa real `6590e47fe09d43fda149c96d03161918` se comprobó en lectura con su huella; no se publicó ni alteró en esta intervención.

**P12, evidencia fresca y límites:** 11 suites y tres grupos adicionales de aceptación superados fuera del sandbox, con Python 3.14.7, DuckDB 2.0.0, torch 2.11.0, transformers 4.57.6, exchange-calendars 4.11.3 y NumPy 2.5.5. NumPy se declara inline en ambos puntos de entrada; no se instalaron dependencias nuevas. Compilación, callbacks UI y Ruff E9/F63/F7/F82/F841/B023 correctos. La suite fuente que fallaba en T142/T143 pasa fuera del sandbox; un segundo proceso real verifica exclusión del escritor. Aceptación final: **48/58 acreditados, 10 parciales, 0 sin prueba asignada**. Informe conservado en `pruebas/T144/aceptacion_entrega/aceptacion_V01_V58.json` y `.md`, con hash del código y resultado por caso. Los parciales V10/V23/V24/V33/V37/V41/V42/V50/V52/V58 no cuentan como aprobados. Entre ellos hay reuso, interfaz/tiempo local y contratos antiguos sobre procedencia/exclusiones que difieren de la política limpia T117–T119; no se modificó esa política para hacerlos pasar ni se certificaron por inferencia. V07 ahora comprueba original por SHA256 antes de cargar; V05/V48 prueban bloqueo de publicación por auditoría incompleta; V09/V38 devuelven E_PLAN_STALE. V56 publica efecto de los tratamientos por intervalo conservando unknown, con hashes y denominadores, sin imputar ausencia.

**Corrección de recurso descubierta al investigar:** la página oficial LM explica que un año negativo representa retirada de categoría. El lector ahora admite ese entero como inactivo (>0 activa), en lugar de rechazar el recurso; se reprodujo el fallo y se verificó el arreglo con fixture. No se ha descargado el CSV real.

**Propuesta para aprobar, no método aceptado:** 2010–2019, regla de selección de 50 empresas históricamente identificables antes de mirar resultados, FinBERT principal y LM de robustez, media por titular, cobertura observada sin inventar ceros; efectos de empresa y covarianza empresa/sesión con mínimo operativo de 30 grupos por dimensión, contraste bilateral/incrementos de 0,01 y Bonferroni sobre tres horizontes. Ridge 2010–2015/2016–2017/2018–2019 con grid 0,01/0,1/1/10/100 y referencia de volumen de noticias. Alcance retrospectivo y limitaciones de información histórica explícitos. Solo la aprobación posterior puede convertir estas propuestas en decisiones.

**Fuentes consultadas y adquisición propuesta:** Notre Dame SRAF, `https://sraf.nd.edu/loughranmcdonald-master-dictionary/` (CSV 1993–2025, actualización marzo de 2026, uso académico gratuito); documentación oficial de yfinance/Yahoo para OHLC/cierre ajustado/eventos y ajuste coherente; documentación de Alpha Vantage, cuyo DAILY_ADJUSTED aparece como Premium. Propuesta de piloto gratuito con tres símbolos verificados y SPY, conservando brutos y huellas; alternativa de pago no contratada. El enlace CSV LM falló con 503 en el servicio de búsqueda; consultar su página no equivale a descargarlo ni validar acceso de Yahoo. No se adquirieron diccionario ni precios, no hubo inferencia real nueva, ni se ejecutó el recorrido científico real completo. P12 y el software global siguen abiertos.


#### 15.26.16 Revisión integral e2e y correcciones (T145)

19 de noviembre de 2026. Petición del usuario: «puedes revisar todo el codigo e2e». Revisión del backend/frontend, sus fronteras y pruebas, con tres revisores por responsabilidad y reproducción sintética. Se corrigieron: VOLUME_SPIKE indebidamente considerado fecha inválida; importación de sesiones sin transacción/claves verificadas; consulta/exportación sin selección de medición y pérdida de not_scored; pérdida de anotación source_ticker ante abstención/error de Qwen; cola de consultas sin cancelación; retorno de ruta ajena tras publicación concurrente; huella de cobertura tomada después de leer; noticias fuera del periodo que invalidaban toda la empresa; pertenencia de noticias ausente del snapshot; doble clic de paginación y callback del diccionario sin ruta/id. Las correcciones preservan método y política vigente, y no aprueban la propuesta T144.

Validación final fresca: doce suites y tres grupos adicionales superados, compilación de ambos archivos, Ruff E9/F63/F7/F82/F841/B023 y callbacks UI correctos. Informe ligado al código en pruebas/T145/entrega/aceptacion_V01_V58.json y .md: 48/58 aprobados, diez parciales (V10/V23/V24/V33/V37/V41/V42/V50/V52/V58). El incremento de pruebas no convierte esos parciales en aprobados. Fuera del sandbox se verificaron enlaces duros y concurrencia real entre procesos; los demás datos son sintéticos y modelos de prueba diminutos/simulados. No hay recorrido científico real nuevo ni revisión operativa activada, descargas o cambios de metodología.

Límites pendientes: el importador de sesiones no recalcula la primera apertura posterior de cada fila de CSV manual; detener la cola Qwen no interrumpe instantáneamente transportes ya activos ni acredita un tope real de tiempo; no se hizo revisión visual interactiva. La propuesta metodológica y adquisición siguen pendientes de aprobación. Detalle y evidencia en maestro §16.2 y diario T145. Software global y P12 no se declaran completos.


#### 15.26.17 Revisión multiagente de código y lógica (T147)

19 de noviembre de 2026. El usuario pidió «usa varios agentes para revisar el codigo y la logica». Tres revisiones independientes de datos/trazabilidad, lógica científica y UI/CLI, más coordinación e integración. Se reprodujeron y corrigieron: respaldo source_ticker perdido con empresa multiclase, exceso de candidatas o titular largo (y contadores); referencia final obsoleta tras añadir adjudicación/anotación; proyecciones LM con recuentos/frecuencias incompatibles y falta de cotejo de token_count/truncamiento; precios innecesarios que descartaban objetivos disponibles; detalle y controles de una auditoría anterior; presentación de frecuencias LM como probabilidades y fallo con valores NULL heredados.

Cada objetivo conserva su fórmula y utiliza solo sus extremos necesarios: r1 requiere O_s/C_s; r20 requiere O_s/C_fin; tramo requiere C_s/C_fin, con ajuste compatible. Falta de apertura en la sesión veinte no invalida sus objetivos. La referencia suministrada al análisis se bloquea si cambia el registro de anotaciones/adjudicaciones de esa tanda (mismo algoritmo de hash que la evaluación). La integridad de frecuencias/conteos se verifica también antes de agregar. Estas correcciones no seleccionan metodología nueva ni aprueban la propuesta T144.

Validación final: doce suites y tres grupos adicionales en verde con código estable; compilación, Ruff E9/F63/F7/F82/F841/B023 y callbacks correctos. Aceptación 48/58 y diez parciales, sin elevarlos a aprobados. Informe de aceptación con SHA del código en pruebas/T147/entrega/; informe narrativo maestro §16.3. Una ejecución intermedia rechazó simulación por cambio concurrente del código y se repitió; la guarda de obsolescencia sigue activa. No hubo descarga, inferencia real, publicación operativa, commit o push de los cambios nuevos. Persisten los límites T145 y el bloqueo del recorrido científico por metodología/recursos. No se declara completo el software ni se certifica ausencia de otros errores.


#### 15.26.18 Superrevisión en tres pasadas y seis lentes (T148)

20 de noviembre de 2026. El usuario pidió «puedes revisar el codigo con @superrevision». Tres revisiones independientes de corrección científica, interfaz/integración y suites/documentación, más re-revisión del diff y verificación final. Se corrigió la aprobación incondicional de V39: ahora solo se acredita si pasa la suite `ciencia`, que comprueba el bloqueo de objetivos, panel y Ridge sin configuración confirmada. La cancelación durante la fase SQLite de `simular_impacto` se reclasifica como `E_CANCELLED` y limpia el manejador de progreso; la carga inicial demueve la revisión anterior a `retained` dentro de la misma transacción; el reintento Qwen usa una sola construcción de propuesta y reemplazo atómico del fichero, con regresión de primer fallo y segundo éxito. En la interfaz se reguló «Revisar impacto», se movió el borrado de estado a los caminos de éxito, se registraron los errores de lectura de mediciones, se validaron y centraron los diálogos en la carpeta de revisiones publicadas y se sustituyó el identificador libre por el selector real de medición.

La re-revisión del diff no encontró defectos de corrección de datos y añadió un residual de interfaz: una preparación exitosa no refrescaba los controles; se corrigió con `refresh_controls()` y una regresión que comprueba el orden limpiar → mostrar → refrescar. La aceptación vuelve a 48/58 con diez parciales y `status=incomplete`; V39 figura como acreditado únicamente por `ciencia`. Doce suites, tres grupos de aceptación, compilación, `--verificar-ui`, Ruff, JSON estricto y huella de la sección 15 quedan en verde. No se aprobaron decisiones metodológicas: la propuesta T144 continúa pendiente, no se ejecutó el estudio real ni se publicó revisión operativa, y no hubo commit/push. Persisten los límites T145 y T147, la escala histórica T043 no expuesta en el informe y la rama inalcanzable de `known_records()` como deuda menor. Detalle, severidades y puntuaciones en maestro §16.4 y en el diario T148. No se declara completo el software ni se certifica ausencia de otros errores.

#### 15.26.19 Validación y publicación del calendario XNYS (T149–T150)

21 de noviembre de 2026. T149 reprodujo dos defectos. Un CSV podía asignar una noticia a una apertura incompatible con D05, y la ruta de exportación/importación dejaba vacía la tabla `sessions` que exige la publicación hija `calendar`.

T150 aplica D05 al importar. Usa la disponibilidad de la noticia en DuckDB y el mismo calendario XNYS que el exportador. Acepta únicamente la primera apertura estrictamente posterior. Si el CSV incluye la disponibilidad o la apertura, también verifica esos instantes. El exportador escribe ambos instantes en UTC. El importador materializa en la misma transacción el mapeo y las sesiones correspondientes, con apertura, cierre y versión del calendario. Error o cancelación conservan los datos anteriores.

El panel verifica de nuevo la regla para los mapeos del periodo que agrega. Para revisar productos anteriores, volver a importar las sesiones y reconstruir el panel en una copia de trabajo. La prueba de publicación usa ahora el CSV generado por el exportador y acredita la secuencia desde la carga inicial hasta la revisión hija en una raíz aislada. D05 conserva la decisión ya aprobada. La propuesta metodológica T144 y el recorrido científico real siguen pendientes.

#### 15.26.20 Superrevisión en tres pasadas y seis lentes (T151)

21 de noviembre de 2026. El usuario pidió «@superrevision» y continuó con «sigue». Los tres revisores automáticos iniciales fallaron por límite de uso gratuito, por lo que la Pasada 1 se ejecutó manualmente y la Pasada 2 contó con un revisor independiente cuando el límite se liberó. La línea base estaba en verde: compilación, doce suites, callbacks de interfaz, Ruff y huella de la sección 15 coherente con el JSON 0.1.113.

Sin hallazgos críticos. La re-revisión confirmó la equivalencia entre la validación D05 del importador y el chequeo del panel, y añadió cinco residuales menores. Se corrigió que la etapa `calendar` solo exigiera filas en `sessions`: ahora exige también `news_sessions`, con regresión que publica sin mapeos y espera `E_DATA_PENDING`. El panel distingue el caso sin disponibilidad temporal (`published_at`) del incompatible con D05 y añade una guarda explícita contra el envoltura del índice cero. Se añadieron dos casos negativos para la verificación de `availability_utc`/`open_utc` en la importación.

El hallazgo de severidad media —la disponibilidad de toda la tabla `news` materializada en memoria, del orden de 1 GB adicional a escala de 13M filas— queda como deuda justificada: es de la misma clase que `por_noticia` en la misma función, la importación a escala real sigue pendiente de la aprobación T144 y el sustituto por unión SQL se programará entonces. Validación final: compilación, doce suites y tres grupos de aceptación, callbacks de interfaz, Ruff y diff limpios; aceptación 48/58 con diez parciales y `status=incomplete` (código 2 diseñado), V39 acreditado por `ciencia`; huella del backend `8ac679c4…`. No hubo descargas, inferencia real, publicación operativa ni cambios en bases de datos. Detalle y puntuaciones en maestro §16.5 y en el diario T151. La propuesta metodológica T144 y el recorrido científico real siguen pendientes.

#### 15.26.21 Superrevisión en tres pasadas y seis lentes (T152)

21 de noviembre de 2026. El usuario pidió una nueva pasada con `@superrevision` sobre el estado vigente (T150+T151 sin commit). El revisor automático profundo falló por límite de uso gratuito; la revisión se ejecutó manualmente en las tres pasadas. No se modificó código.

Se verificó la coherencia de la regla D05 entre exportador, importador y panel (bisect sobre aperturas, igualdad con apertura, festivos, instantes redundantes y guarda de índice cero), la transacción atómica de la importación de sesiones, la guarda de la etapa `calendar` (`sessions` + `news_sessions`) y la regresión de publicación sin mapeos, así como los callbacks de la interfaz. No se identificaron hallazgos nuevos verificables; se mantienen las deudas justificadas ya registradas (memoria de `availability`/`por_noticia` a escala 13M, T151; `known_records()` y escala T043, T148).

Validación final: compilación, doce suites y tres grupos de aceptación, callbacks de interfaz, Ruff y `git diff --check` limpios; aceptación `52ed5d1b…` 48/58 con diez parciales y `status=incomplete` (código 2 diseñado), V39 acreditado por `ciencia`. Sin descargas, inferencia real, publicación operativa ni cambios en bases de datos. Detalle y puntuaciones en maestro §16.6 y en el diario T152. La propuesta metodológica T144 y el recorrido científico real siguen pendientes.

#### 15.26.22 Estado operativo y calendario en la muestra real (T153)

22 de noviembre de 2026. T150–T152 constan en `main` (`13ade90`). El puntero operativo identifica `6590e47f…`, cuya huella coincide con el manifiesto. La base contiene 20.000 noticias con disponibilidad temporal y las tablas de mediciones, calendario, precios y panel están vacías. SQLite conserva otra revisión marcada `active` sin que la señale el puntero. Se consultó en solo lectura.

Sobre esta muestra se exportaron 20.000 asignaciones D05 en 2.624 sesiones XNYS con exchange-calendars 4.11.3, en `pruebas/T153/calendario_muestra/`. Se verificaron la unicidad, el orden estricto disponibilidad–apertura y las huellas de entrada y salida. No se importaron sesiones ni se publicó una revisión. Pasaron `integracion` y el grupo de aceptación de datos. El cambio local preexistente de V50 pasa el grupo, pero sus aserciones solo verifican la clasificación de fechas y no comprueban la asignación de sesiones ni la conservación de instantes. La matriz completa publicada en T152 sigue como referencia (48/58); T144 espera aprobación antes del piloto de adquisición y del estudio.

#### 15.26.23 Aprobación de T144 y piloto de adquisición (T154)

22 de noviembre de 2026. El usuario respondió «si, adelante» a la petición de aprobar T144 tal como está, incluido el piloto gratuito. Quedan aprobadas las reglas de D04, D06, D07, D08, D10 y el ejercicio opcional D11 conforme a `maestro §16.1`. D05 conserva su aprobación anterior. Se mantienen 2010–2019, selección de 50 empresas por el procedimiento aprobado, FinBERT principal, LM de robustez y cobertura condicionada a noticias observadas. Las plantillas históricas de T144 conservan su estado original. La lista de 50 empresas y las revisiones concretas de los insumos se congelarán antes de estimar resultados.

Los precios piloto de AAPL, MSFT, JNJ y SPY se adquirieron de Yahoo Finance con yfinance 1.8.0. Las tres acciones se identificaron con el catálogo histórico local y SPY se trató como referencia descriptiva. Cada símbolo tiene 2.578 sesiones XNYS sin huecos entre el 1 de diciembre de 2009 y el 28 de febrero de 2020. Se conservaron las respuestas JSON, los CSV con OHLC, cierre ajustado y eventos, y derivados que aplican `Adj Close / Close` a todo el OHLC. El cotejo comprobó fechas, moneda, símbolo, unicidad, precios positivos y finitos y coherencia OHLC. Este piloto solo acredita las cuatro series examinadas.

El CSV de LM 1993–2025 se obtuvo exportando la hoja oficial de Notre Dame porque el enlace al CSV directo devolvió un aviso de cuota. La exportación de 6.408.841 bytes contiene 86.553 palabras únicas (347 positivas y 2.345 negativas activas), con SHA256 `147cb24a1687ccde60363a0fa29c62be4097debcc698c01a83e51bb8a176dbb3`. El backend puntuó 20.000 titulares y 17.846 vínculos aceptados en un producto aislado. Los insumos, productos y manifiestos están en `pruebas/T154/piloto/`. Pendientes la selección histórica definitiva, sus precios, la medición FinBERT, la comprobación a escala real y el recorrido científico completo. Sin compras, estimación de asociaciones ni cambios en bases operativas.

#### 15.26.24 Revisión de extremo a extremo y pruebas reales acotadas (T155)

22 de noviembre de 2026. La exportación D05 ahora emite las noticias con disponibilidad conocida y cuenta aparte las que no pueden asignarse. Si ninguna tiene disponibilidad, se mantiene el bloqueo. Se verificaron importación sin asignar las omitidas, instantes UTC de offsets DST y rechazo de inferir instantes para horas sin zona. La interfaz permite crear una copia de trabajo desde la base activa verificada, importar calendario y precios en una copia, indicar la revisión de precios y medir con FinBERT sobre la base seleccionada con la revisión de T144 como valor inicial. CLI añade `asignar-sesiones`, `importar-sesiones`, `importar-precios` y `sentimiento-diccionario`. El informe de aceptación distingue el alcance sintético del recorrido real, sin arrastrar estados antiguos de metodología o adquisición.

En una copia real aislada de T154 se exportaron 20.000 mapeos, se materializaron 17.846 vínculos temporales y se cargaron 7.734 precios de AAPL/MSFT/JNJ. Los derivados de T154 se convirtieron explícitamente al contrato `instrument_id,session,open,close,adjustment_policy` usando los identificadores SEC de los vínculos aceptados. El panel tuvo 7.548 filas empresa–sesión y los tres retornos se verificaron de forma independiente contra los extremos de precios. D10 bloqueó la inferencia con solo tres empresas (mínimo aprobado de treinta). En otra submuestra, FinBERT revisado `0bc2ac10…` funcionó en CPU en modo sin conexión para 32 titulares y 32 vínculos. Los cuatro comandos añadidos se ejecutaron encadenados sobre otra submuestra de 12 noticias. Productos en `pruebas/T155/`.

Validación final: doce suites y tres grupos de aceptación superados, 49/58 acreditados y nueve parciales (estado `incomplete`, salida 2), callbacks, inicialización de ventana y visibilidad de sus controles de calendario, compilación y Ruff. La comprobación de adquisición se ejecutó fuera del sandbox por la restricción de enlaces duros. El piloto usa tres empresas y conversiones verificadas para ellas; sigue pendiente comprobar el flujo a escala del estudio con la población congelada y los precios correspondientes. El puntero y la huella de la base operativa se conservaron.

#### 15.26.25 Prueba de extremo a extremo con 20.000 registros reales (T156)

22 de noviembre de 2026. Se repitió el flujo desde `20000.csv` (`583107d5…`) con semilla 42 y las seis reglas del plan previo de la misma muestra. Se auditaron e interpretaron 20.000 registros, sin rechazos, exclusiones ni consolidaciones. Se modificaron 39 titulares. Qwen3-1.7B en CUDA evaluó 897 casos; quedaron 19.888 vínculos aceptados (16.133 por ticker de origen, 3.136 de catálogo y 619 de Qwen) y 112 noticias sin vínculo. Se publicaron cuatro revisiones encadenadas en una raíz aislada (carga, calendario, mediciones y panel); la revisión operativa y su huella se conservaron.

D05 exportó 20.000 asignaciones válidas en 2.624 sesiones XNYS y se materializaron 19.888 vínculos temporales. FinBERT `0bc2ac10…` en RTX 5070 Ti, con torch 2.11.0+cu128, y el diccionario LM 1993–2025 puntuaron los 20.000 titulares y proyectaron 19.888 vínculos cada uno, sin truncamientos, filas inválidas ni errores de proyección. FinBERT produjo 5.438 positivos, 10.288 neutros y 4.274 negativos; LM produjo 1.750 positivos, 15.444 neutros y 2.806 negativos. Discreparon en 7.872 de 20.000 etiquetas (39,36 %). Sin referencia independiente, no se estimó precisión.

Se importaron 7.734 precios previamente verificados de AAPL, MSFT y JNJ. Hubo 7.548 filas empresa–sesión por método en 2010–2019, 45 elegibles con noticias observadas; sus retornos se cotejaron contra los precios de ambos extremos, sin faltantes ni discrepancias en el panel. D10 bloqueó ambos métodos por no alcanzar el mínimo de 30 empresas. El ensayo Ridge de `r_1` usó 27 filas de entrenamiento, 10 de validación y ocho de prueba, sin fechas purgadas. MAE de prueba en puntos porcentuales: 0,7899 para la referencia, 0,7989 para referencia + LM y 0,7636 para referencia + FinBERT. La mejora relativa de FinBERT fue 3,33 % en esas ocho observaciones. Son resultados del piloto de ingeniería y no validan la capacidad predictiva en la población definitiva. Evidencia en `pruebas/T156/resultado.json`.

#### 15.26.26 Correlaciones y predicción con 30 empresas en la muestra (T157)

22 de noviembre de 2026. Se reutilizaron los 20.000 registros y las dos mediciones de T156 en una copia aislada. Para esta prueba se fijaron las 30 primeras empresas verificables por CIK y símbolo único en el catálogo histórico, ordenadas por titulares canónicos asignados a sesiones de 2010–2019 y con desempate por ID estable. La selección solo consideró identidad y disponibilidad de precios, antes de calcular correlaciones o pérdidas. Se exigió al menos el 95 % de las sesiones previstas. Se excluyeron ACN (domicilio irlandés), AAL (continuidad no verificada alrededor de la reorganización), ABBV (cobertura) y ABMD (serie indisponible). Los 30 símbolos seleccionados tienen 2.578 sesiones utilizables cada uno. Se guardaron 77.340 pares de apertura y cierre ajustados, con las respuestas originales de Yahoo, OHLC y sus huellas. Esta población piloto no cambia la selección de 50 empresas de T144.

Las correlaciones de Pearson y Spearman se calcularon sobre las mismas 1491 filas empresa–sesión con noticias observadas y los tres retornos disponibles, en 1080 fechas. Pearson para polaridad neta, en orden r_1, r_20, r_1_20: finbert -0.0146, 0.0313, 0.0277. loughran_mcdonald -0.0263, -0.0133, -0.0191. Se mantuvieron los parámetros y el mínimo de D10. Resultado D10: finbert: La covarianza no es simétrica semidefinida positiva.. loughran_mcdonald: La covarianza no es simétrica semidefinida positiva..

Ridge para r_1 con cortes aprobados y 809, 334 y 348 observaciones de entrenamiento, validación y prueba, respectivamente. MAE de prueba: referencia 1.3427 pp, +LM 1.3465 pp, +FinBERT 1.3425 pp. Los resultados son exploratorios y dependen de esta muestra inicial y de los vínculos y precios observados. Evidencia en `pruebas/T157/resultado.json` y selección en `pruebas/T157/seleccion_30.json`.

#### 15.26.27 Revisión integral con ECC (T158)

23 de noviembre de 2026. Se revisaron código, interfaz, pruebas, trazabilidad de datos y metodología de T144 sobre `main` `6dad7da`. T157 se reprodujo en modo lectura. La covarianza bidimensional de D10 es indefinida en los seis ajustes, con rango 33 en cada diseño y varianza positiva para el contraste específico. La reconstrucción independiente coincide con el backend. El bloqueo observado se mantiene según el protocolo aprobado. Los dos métodos tienen las mismas 1.491 claves elegibles. El recálculo de los 77.340 pares de precios y de los tres retornos de las dos rejillas de 75.480 filas cuadró. La diferencia de MAE de Ridge con FinBERT respecto a la referencia es de 0,000111 puntos porcentuales en las 348 observaciones de prueba.

Tres reproducciones sintéticas verificaron que publicar una etapa `measurement` con metadatos y cero puntuaciones activa la revisión, que un CSV de solo cabecera vacía el mapeo o la revisión de precios, y que una fecha sin hora válida queda excluida antes de D05. En T088 figuran cero casos con reloj ausente. Quedan abiertos los defectos, la ejecución a escala de calendario, medición y panel, la población histórica y la definición de respuesta ante el bloqueo D10. La auditoría conserva las decisiones metodológicas aprobadas en T154.

Doce suites y tres grupos de aceptación superados. La suite `fuente` dio `E_PUBLISH` con `WinError 5` al probar enlaces duros dentro del sandbox y pasó al repetirla fuera. Aceptación fresca 49/58, nueve parciales, salida 2. Sintaxis, Ruff con los selectores históricos y callbacks de interfaz correctos. Se verificaron el SHA256 del FNSPID original y las huellas de la revisión operativa en modo lectura. Informe en `maestro §16.7` y evidencia local en `pruebas/T158/`. La intervención se limitó a la revisión, el informe y su trazabilidad documental.

#### 15.26.28 Capacidad predictiva: solución robusta y sencilla (T159)

23 de noviembre de 2026. El usuario pidió explorar alternativas de estimadores para la relación precio-noticias, priorizó capacidad predictiva y confirmó: «adelante con esa solucion registra todo en diario y documento maestro». Se registra la siguiente especificación, alineada con D11 y sin ejecutar resultados empíricos.

**Diseño**

- **Objetivo**: `r_1` (retorno simple de apertura de entrada a cierre de la sesión de entrada). `r_20` y `r_1_20` quedan fuera de esta primera pasada por solapamiento temporal.
- **Modelos**: (A) referencia sin sentimiento: `r_1 ~ intercepto + news_count` (+ efectos fijos de empresa si la configuración aprobada los incluye); (B) referencia + sentimiento: añade `P` y `N` del mismo método de medición. LM y FinBERT se evalúan por separado, con las mismas claves.
- **Estimador**: Ridge. Grid pequeño de lambda predefinido; selección por MAE en validación. Escalado ajustado solo con entrenamiento; intercepto sin penalizar. Reajuste en entrenamiento+validación antes de prueba, con purga temporal según D11.
- **Split temporal fijo**: entrenamiento 2010–2015, validación 2016–2017, prueba 2018–2019 (coherente con D11). Sin split aleatorio. La prueba queda intocable hasta el final.
- **Métricas**: MAE en prueba (principal); acierto direccional en prueba (complementario); mejora absoluta y relativa frente a referencia. Mejora relativa `NULL` si MAE de referencia es cero. Misma muestra para todos los modelos.
- **Reglas**: solo features disponibles antes de la apertura; sin leakage; sin normalización con datos de test/validación; sin selección de modelo por resultado de test; no comparar magnitudes LM/FinBERT como equivalentes; no interpretar como causalidad.

**Estado**: especificación registrada, pendiente de ejecución sobre panel definitivo congelado y de aprobación/confirmación operativa de la configuración concreta cuando se disponga de los insumos T144. No se generan resultados ni se modifica la revisión activa.

#### 15.26.29 D10: ajuste PSD documentado para covarianza two-way (T160)

23 de noviembre de 2026. El usuario pidió «adelante con los cambios, resuelve d10» y confirmó la recomendación de aplicar la opción B: ajuste PSD documentado con diagnósticos, manteniendo bloqueo estricto cuando se configure `none`.

**Diagnóstico (copia temporal de `pruebas/T157/analisis.duckdb`, solo lectura)**: en los 6 ajustes del piloto (FinBERT/LM × `r_1`,`r_20`,`r_1_20`, n=1491, k=33, rank 33, 30 empresas, 1080 fechas) los componentes `V_firm`, `V_time` y `V_firm_time` son PSD; `V_final = V_firm + V_time - V_firm_time` tiene 15–17 autovalores negativos (min entre -2.34e-5 y -1.98e-4). `clusters_both==n`, por lo que `V_firm_time` coincide numéricamente con HC1 (max abs diff 3.39e-21 en `r_1`). El contraste `c'Vc` fue positivo en los casos inspeccionados. La causa es la propiedad de muestra finita del estimador CGM (resta de matrices PSD), no un bug ni ruido de flotante.

**Cambio implementado en `backend.py`**: nuevo `ajustar_covarianza_psd` (recorte de autovalores a 0 y resimetrización); `contraste_lineal` acepta `covariance_adjustment` (`none` por defecto, preserva el bloqueo; `clip_eigenvalues_to_zero` aplica ajuste); `analizar_asociaciones` valida el campo, lo registra por objetivo y convierte la no-PSD en `E_MATRIX_SINGULAR` solo cuando el ajuste está en `none`. La plantilla `p10_config.json` incluye `covariance_adjustment: clip_eigenvalues_to_zero` como borrador explícito. El informe guarda `covariance_adjustment` con min/max autovalores, negativos y `max_absolute_adjustment`.

**Límites**: el ajuste PSD es una corrección numérica de muestra finita, no elimina la dependencia por ventanas solapadas ni sustituye una decisión metodológica sobre el estimador definitivo. Se recomienda sensibilidad con alternativas (p.ej. cluster empresa + HAC temporal) antes del panel definitivo. Sin ejecución sobre datos reales en esta intervención; 12 suites y Ruff en verde.

#### 15.26.30 Revisión matemática de D10 y del estado del TFM (T161)

23 de noviembre de 2026. La CLI completó los seis ajustes del piloto T157 con `clip_eigenvalues_to_zero`. Con `none` y con el campo omitido devolvió `E_MATRIX_SINGULAR` en ambos métodos. Se cotejaron las claves y el diseño, y se reprodujeron por QR la covarianza CGM, el recorte espectral y el contraste de Bonferroni. La covarianza original tiene 15–17 autovalores negativos, con mínimo global `−2,10145 × 10⁻⁴` en LM `r_1_20` (precisión del diagnóstico de T160). El recorte conservó la estimación puntual y aumentó la varianza del contraste entre 0,00393 % y 8,5067 % en la parametrización publicada. Todos los p-valores ajustados del piloto quedaron por encima de 0,05.

El campo principal `covariance` del JSON conserva la matriz original; la matriz usada por el contraste figura bajo `covariance_adjustment`. El error estándar de FinBERT `r_1` varía de `2,036 × 10⁻⁵` a `2,186 × 10⁻⁵` al cambiar la empresa omitida en los efectos fijos. Una reconstrucción con efectos fijos absorbidos, manteniendo `k=33` en la corrección, reprodujo el bloque de pendientes, que resultó definido positivo en los seis ajustes. También se comprobó que el umbral absoluto `−10⁻¹⁰` puede admitir una matriz indefinida de escala pequeña. Se recomienda distinguir las matrices en la salida y valorar la absorción y una sensibilidad temporal preespecificada para el horizonte largo. La decisión T160 y la metodología de T144 se conservan.

Pasaron doce suites internas y tres grupos de aceptación. `fuente` pasó fuera del sandbox tras `WinError 5` de enlaces duros dentro. La matriz fresca quedó en 49/58 con nueve parciales. Compilación, Ruff con selectores históricos y callbacks de interfaz superados. Se reprodujeron en copias los defectos de T158 de importaciones vacías, publicación sin puntuaciones y fecha sin hora, y se confirmó que el acierto direccional de T159 sigue pendiente en Ridge. Huellas operativas comprobadas en modo lectura. Informe `maestro §16.8`, evidencia local `pruebas/T161/`. El trabajo fue de revisión y documentación técnica sobre el piloto. Sigue pendiente el recorrido definitivo de las 50 empresas.

#### 15.26.31 Superrevisión con correcciones de integridad y de salida (T162)

23 de noviembre de 2026. El usuario pidió «revisa el proyecto con @superrevision» y autorizó el alcance «informe + corregir fallos técnicos claros». Se aplicaron tres pasadas y seis lentes sobre `main` `9f4efd9`, con tres revisores independientes, sin tocar la revisión operativa ni las bases de pruebas.

Correcciones aplicadas en `backend.py`: (1) los importadores de sesiones y precios validan la cabecera y la primera fila antes de borrar, con lo que un CSV sin datos ya no sustituye una revisión real por cero filas; (2) la publicación de la etapa `measurement` exige puntuaciones `ok`/`scored` para cada `measurement_id` declarado y devuelve `E_DATA_PENDING` si faltan, conservando el padre activo; (3) D10 publica `covariance_original`, `covariance_effective` y `covariance_contract`, y `contraste_lineal` incluye siempre la matriz efectiva, con invariante verificado en `ciencia` (`cᵀ V_efectiva c` reproduce la varianza); (4) el contraste se bloquea si la estimación o la varianza no son finitas; (5) una sesión solo se registra si la noticia tiene asignación empresarial aceptada; (6) el cierre de FinBERT ya no silencia `duckdb.Error`; (7) `e2e` e `integracion` ya no aceptan retornos ausentes como éxito; (8) Ridge publica `directional_accuracy_test` por variante conforme a T159. En `.gitignore` se excluyeron logs, bases y registros operativos; en el maestro se retiró una referencia obsoleta a la versión 0.1.29 del JSON.

La lógica matemática de D10 no cambió: siguen vigentes la proyección PSD de T160 y la verificación independiente de T161. Quedan como propuestas no aplicadas, por requerir decisión del usuario o del tutor: tolerancia relativa a la escala para la PSD, parametrización de efectos fijos y absorción alternativa, regla de disponibilidad para fechas sin hora (V58), sensibilidad temporal con HAC, intervalos de confianza explícitos y acumulación de covarianza en una sola pasada. Tampoco se abordaron la deuda de tamaño de funciones/anotaciones ni la acreditación individual de los casos V.

Verificación: Ruff con los selectores históricos, compilación Python 3.14.7 y las doce suites internas en verde; matriz V01–V58 fresca 49/58 con nueve parciales y salida 2. Sin cobertura de líneas ni tipado estático medidos. Informe completo en `maestro §16.9`. La población definitiva y el recorrido científico a escala siguen pendientes.

#### 15.26.32 Sensibilidad de la covarianza y regla de inferencia preespecificada (T163)

23 de noviembre de 2026. Tras la pregunta sobre si una muestra mayor eliminaría los autovalores negativos, el usuario aprobó «adelante con tus recomendaciones». Se reconstruyeron los seis diseños del piloto T157 desde `matriz_analisis.json` y se repitió la covarianza CGM al 100 %, 75 % y 50 % de las filas, con 30, 20 y 10 empresas, y reescalando la matriz por `1e-12`, `1` y `1e12` (semilla 42, sin escritura en la base). Los negativos persisten en todos los escenarios con la parametrización original: de 17 a 12 al reducir filas a la mitad y de 17 a 5 al quedar 10 empresas; no son monotónicos. Con tolerancia absoluta `−1e-10`, el caso reescalado `1e-12` declara cero negativos; con tolerancia relativa `1e-10 · max|λ|` se detectan los mismos 15–17 en las tres escalas. El bloque `P`, `N`, `news_count` con efectos absorbidos y `k=33` es definido positivo en los seis ajustes (mínimo entre `1,79e−08` y `1,74e−06`).

Regla aprobada y preespecificada antes del panel definitivo: contraste principal con efectos de empresa absorbidos, two-way y sin recorte (bloqueo explícito si no hay PSD); sensibilidad A con diseño dummy y recorte PSD documentado; sensibilidad B con `cluster_firm_hac` y `hac_lags=5`; diagnóstico obligatorio de autovalores, escala, tolerancia, varianzas original y efectiva, empresa omitida y huella del diseño. No se seleccionará variante por su resultado.

Cambios en `backend.py`: tolerancia relativa y comprobación de simetría por escala; `fixed_effects="absorb_company"` con media por empresa y corrección `k` completa mediante `correction_k`; estimador `cluster_firm_hac` con pesos de Bartlett y rezagos configurables; `psd_diagnostics` en la salida y regresión `_verificar_covarianza_t163()`. La plantilla `p10_config.json` propone la nueva regla sin confirmar.

Ejecución sobre T157 con la regla aprobada (FinBERT, tres horizontes, sin mutar la base): los seis ajustes terminaron con cero autovalores negativos; p de Bonferroni 0,864809 en `r_1` y 1,000000 en `r_20`/`r_1_20`, sin rechazo. La HAC duplicó aproximadamente la varianza de `r_1`. Evidencia y configuraciones en `pruebas/T163/`; informe `maestro §16.10`. Ruff, compilación y doce suites en verde; aceptación 49/58 con nueve parciales. Resultados exploratorios: la población de 50 empresas, los intervalos explícitos y el recorrido a escala siguen pendientes.

#### 15.26.33 Revisión metodológica de la regla D10 (T164)

23 de noviembre de 2026. El usuario pidió una revisión metodológica de la explicación y de la regla aprobada en T163. Se verificó que el contraste implementado es `0,01(β_P + β_N)`, la suma de coeficientes prescrita en la sección 8, y que absorber efectos de empresa conserva el estimando: los coeficientes son idénticos a ocho decimales a los del modelo con dummies, y la varianza del contraste coincide con el bloque `P`/`N` de la matriz original sin recortar (`3,97e−10` en FinBERT `r_1`, frente a `4,30e−10` con dummies y recorte). El cambio de incertidumbre procede del recorte del espacio completo, no de la absorción. Se recalculó `pruebas/T163/sensibilidad_covarianza.json`, que en T163 había usado por error pesos `(+0,01, −0,01)`; los autovalores y las conclusiones no cambiaron.

Se corrigió la longitud de rezagos del estimador HAC: `hac_lags=5` no cubre el solapamiento de unas veinte sesiones que motivaba esta sensibilidad, por lo que se fija `hac_lags_long=20` para `r_20` y `r_1_20` y se conservan 5 para `r_1`. El valor efectivo se publica por objetivo. Sobre el piloto, los p-valores ajustados siguen en 1,000000 con 5, 20 y 40 rezagos; la varianza de `r_20` aumenta alrededor de un 20 % al pasar a 20 rezagos. Se registran las siguientes condiciones de interpretación: la regla se preespecificó para el panel definitivo **después** de los pilotos T161–T163; mantener `k=33` tras absorber es conservador porque el estimando sigue siendo el modelo de 33 parámetros; la lectura de la suma como asimetría exige los signos esperados, que el informe publica en `expected_signs` (en FinBERT `r_1` ambos coeficientes son negativos); el contraste principal determina la conclusión y las sensibilidades solo califican la robustez; la tolerancia PSD es una convención numérica cuyo diagnóstico se publica; y la desmedia por empresa es exclusiva de la inferencia D10, sin uso en la predicción Ridge.

Quedan dos tareas metodológicas pendientes antes de la entrega definitiva: cotejar el estimador HAC con una implementación canónica de Driscoll–Kraay sobre un DGP sintético y añadir una sensibilidad con críticos `t(G−1)` o bootstrap wild de clúster, dada la cautela que exigen 50 grupos. Informe `maestro §16.11`. Ruff, compilación y doce suites en verde; aceptación 49/58. Sin cambios en bases operativas ni en la base del piloto.

#### 15.26.34 Cierre metodológico: cotejo HAC y críticos por clúster (T165)

23 de noviembre de 2026. El usuario aprobó «adelante» para resolver los dos hallazgos abiertos de T164. Se generaron tres DGP sintéticos con efectos de empresa, residuos AR(1) y choque común por fecha, y se comparó el HAC del backend con `linearmodels 7.1` (`PanelOLS`, kernel de Bartlett). Los coeficientes coinciden dentro de `3,3e−16` y la relación entre covarianzas es constante elemento a elemento en cada diseño (desviación máxima `7,8e−13`): `cov_backend = cov_DK × [G/(G−1)] × [(n−1)/n]`. El factor adicional es la corrección conservadora de muestra finita ya usada por los estimadores agrupados del backend, y se documenta para que la entrega definitiva declare la escala empleada. Evidencia en `pruebas/T165/dk_comparacion.json`.

Se implementaron `_betacf` y `_beta_incompleta_regularizada` para obtener la distribución `t` sin añadir SciPy a las dependencias del software; `_p_t_bilateral` coincide con `scipy.stats.t` a doce decimales en cinco valores de contraste. `contraste_lineal` acepta `reference_distribution="t_clusters"` con `df_clusters = min(G_empresa, G_fecha) − 1`, y la nueva plantilla `p10_t_config.json` ofrece esta sensibilidad C sin modificar el contraste principal. Sobre el piloto FinBERT, los p ajustados con `t(29)` son 0,891100 en `r_1` y 1,000000 en los horizontes largos: ninguna variante rechaza simetría.

Con esto quedan cubiertas las tres sensibilidades declaradas y los diagnósticos de trazabilidad. La regla está lista para la población definitiva, que sigue pendiente junto con los intervalos explícitos, la fecha sin hora y el recorrido a escala. Informe `maestro §16.12`.

#### 15.26.35 Revisión con Superpowers (T166)

24 de noviembre de 2026. Sobre `273dc7e` se reprodujo que HAC calcula los rezagos en el orden de primera aparición de las fechas, que el panel no balanceado entrega por empresa. El cotejo de T165 cubría diseños balanceados. En FinBERT del piloto T157, reordenar las 1.080 fechas observadas reduce la varianza HAC de `r_20` de 2,8588580e−8 a 2,5929808e−8, y los tres p ajustados siguen en 1. La distancia entre observaciones cuando faltan sesiones XNYS en todas las empresas necesita tratamiento explícito para interpretar los rezagos como sesiones. Se mantienen el contraste principal y las decisiones científicas aprobadas.

En bases aisladas se reprodujeron una publicación que omite cotizaciones confirmadas en el WAL de DuckDB, la aceptación de puntuaciones huérfanas y el rechazo de puntuación válida por titular sin empresa, importaciones que borran una revisión al producir cero filas, y modificaciones del panel que sobreviven a una cancelación tardía. Ridge admite fechas fuera del periodo de T159 con configuraciones incompatibles y, para los horizontes largos que ofrece el software, la disponibilidad de etiquetas de prueba puede cambiar qué filas se purgan en validación. Detalle, reproducciones y correcciones pendientes en `maestro §16.13`.

Compilan ambos archivos, Ruff supera los selectores históricos y pasan los callbacks de interfaz. Matriz fresca con 49/58 y nueve parciales. Pasan once suites internas y tres grupos en el sandbox y la suite `fuente` pasa al repetirla fuera, tras reproducir la restricción de enlaces duros. Se actualiza el estado técnico sin modificar código ni bases operativas. Pendientes el cierre de incidencias, la población definitiva y la ejecución científica a escala.

#### 15.26.36 Corrección de los hallazgos de T166 (T167)

24 de noviembre de 2026. D10 aplica el núcleo de Bartlett sobre sesiones XNYS en orden cronológico cuando el panel declara ese calendario. Las sesiones sin filas elegibles aportan un vector nulo al cálculo de rezagos. Se publica la unidad temporal efectiva. Los 5 y 20 rezagos y la corrección de muestra finita se mantienen. Las configuraciones sintéticas que carecen de calendario usan fechas observadas en orden cronológico. Un contraste bloqueado por la covarianza guarda el espectro, la varianza original, la huella del diseño y la matriz original. Los resultados numéricos no finitos se guardan como nulos con motivo de bloqueo. La CLI conserva la salida 2 y lista los objetivos que quedaron por ejecutar. Los informes identifican la distribución de referencia aplicada.

La copia física de DuckDB para preparar, puntuar o publicar exige un origen legible bajo bloqueo compartido y libre de WAL pendiente. Si hay transacciones pendientes de recuperar, hay que abrir y cerrar limpiamente la copia de trabajo antes de repetir. La publicación valida la relación entre puntuaciones, noticias y asignaciones aceptadas, admite puntuación por titular sin empresa y verifica las huellas de cada panel antes de activarlo. Las importaciones preservan la revisión anterior ante cero filas útiles, filas truncadas o colisión con un informe existente. El panel toma sus insumos y calcula sus huellas dentro de la misma transacción. Cobertura y panel reservan y preparan un informe provisional, lo retiran al revertir y lo publican después del commit. Un cierre abrupto puede dejar la copia provisional. Si el movimiento final falla con el commit confirmado, se devuelve su ruta con un aviso. Cobertura identifica el CSV fuente y la base receptora. El informe de panel identifica los insumos lógicos y el producto con sus huellas.

Ridge calcula la primera apertura posterior a cada corte desde el calendario del panel. D11 verifica para el propósito `study` el objetivo `r_1`, los cortes de 2015 y 2017, las fechas de entrada de 2010–2019, el baseline con intercepto y `news_count`, el escalado, el reajuste y la compatibilidad de las mediciones y revisiones de panel. La plantilla admite declarar la revisión de decisión del panel. Las ejecuciones sintéticas conservan el soporte para horizontes largos. La interfaz identifica correctamente los diálogos multimétodo.

Se verificaron sobre el piloto T157 las sensibilidades HAC de FinBERT y el Ridge a una sesión en modo lectura. La varianza de `r_20` es 2,4535433e−8 con la rejilla XNYS completa. Los tres p ajustados de HAC siguen en 1. Ridge reproduce las predicciones y el MAE archivados sobre 348 observaciones de prueba. La población definitiva, V58, los intervalos explícitos y la ejecución a escala se mantienen pendientes.

Pasaron las doce suites y los tres grupos adicionales de aceptación, compilación, Ruff con los selectores históricos y callbacks de interfaz. La matriz sigue en 49/58 acreditados y nueve parciales, con estado `incomplete` y salida 2. Evidencia local en `pruebas/T167/`.

#### 15.26.37 Inicio del recorrido con FNSPID completo (T168)

24 de noviembre de 2026. Se inició la simulación de tratamientos sobre una copia aislada de T088 con los 13.057.514 registros auditados, usando el borrador existente y las reglas vigentes de T119 y D05. Se verificó de nuevo la huella del CSV original. En el índice, 10.198.884 filas tienen fecha civil de 2010–2019 y 3.039.840 de ellas contienen ticker en origen. Estos recuentos preceden a la deduplicación, la resolución de empresa y la asignación XNYS, por lo que no determinan el orden de selección.

El vínculo empresarial limita cada lote a 2.000 filas y 256 consultas Qwen. Los reintentos se resuelven antes de publicar el lote en el fichero provisional, que solo se renombra tras completar todas las filas. Las tablas temporales de la simulación usan almacenamiento en disco. Se comprobó el arranque real de Qwen con CUDA, pasaron tratamiento e integración y se verificó el orden y la huella de un caso sintético mixto de 600 filas que cruza la frontera de lote.

Los artefactos de esta intervención quedan en `pruebas/T168/`. Pendientes el resultado del control de calidad, la publicación aislada en DuckDB, el calendario del corpus, la verificación y congelación de las 50 empresas y los precios, y el análisis definitivo con su interpretación. Los resultados de T157 siguen siendo los del piloto.

#### 15.26.38 Verificación anticipada de cotizaciones piloto (T169)

24 de noviembre de 2026. Mientras continúa T168, se cotejaron 43 instrumentos o intentos de adquisición archivados en T154 y T157. Hay 37 series de acciones con 2.578 sesiones XNYS reutilizables si sus empresas resultan elegibles, además de SPY como referencia descriptiva. Dos series tienen cobertura menor al 95 %, dos conservan el descarte piloto por identidad o continuidad y una adquisición carece de serie. La población de 50 se fijará con la clasificación de T168 y las pruebas de identidad e instrumento.

Se verificaron las huellas de los originales y sus CSV. Las 30 series canónicas de T157 se reprodujeron desde los CSV de entonces. AAPL, JNJ, MSFT y SPY tienen OHLC coincidente entre CSV y JSON, con diferencias de cierre ajustado de hasta 0,000214 USD. El derivado T169 usa los JSON originales para reconstruir apertura y cierre con el mismo factor, y conserva ambas huellas y el diagnóstico. Se importaron y verificaron las 97.964 filas en una DuckDB aislada. Inventario, ficha y derivado en `pruebas/T169/`.

#### 15.26.39 Normalización completa y verificación de los productos (T170)

24 de noviembre de 2026. T168 completó la vinculación de FNSPID y la simulación sobre 13.057.514 registros. Se separaron 15.421 copias exactas y se excluyeron 53 registros únicos por calidad. El control de calidad quedó superado y la normalización publicó 13.042.040 registros admitidos. Los resultados intermedios están guardados en `pruebas/T168/`. El primer intento de carga recibió la ruta del informe en lugar de la carpeta de normalización. Se corrigió el lanzador local y se reinició la carga en un contexto nuevo, reutilizando los productos guardados. La clasificación definitiva y el análisis siguen pendientes. T170 verifica el recorrido en curso antes del apagado normal solicitado.

25 de noviembre de 2026. Se publicó y verificó la revisión DuckDB aislada `d5f4f21690c848999577a33368948427` con 13.042.040 noticias y 3.752.275 vínculos empresariales. Se usó el lanzador local de inserción por lotes tras reproducir los valores de todas las tablas del piloto de 20.000 filas. Se completó el mapeo XNYS y se guardó la clasificación 2010–2019 de 7.037 identificadores de empresa y 7.083 pares empresa–instrumento. Se verificaron los recuentos y las huellas de ambas bases, la exportación XNYS y las clasificaciones. Resultado en `pruebas/T168/resultado_preparacion_verificado.json`. Quedan pendientes la verificación y selección de las 50 empresas, las cotizaciones faltantes y el análisis definitivo.

#### 15.26.40 Cierre reproducible de la población del estudio (T171)

25 de noviembre de 2026. El comando `cerrar-poblacion` usa el manifiesto y las dos clasificaciones T168, verifica sus huellas y la de la base con calendario, y mantiene el orden por noticias canónicas con desempate por ID. Recalcula la cobertura XNYS de 2.578 sesiones entre diciembre de 2009 y febrero de 2020 desde precios con apertura y cierre positivos y finitos, ajuste aprobado y procedencia. Distingue expedientes pendientes, descartes justificados y candidatas elegibles. Cualquier pendiente anterior al corte bloquea el cierre. Un expediente de cobertura insuficiente solo se descarta si se declara terminada la verificación de precios. Se publica un informe incluso si faltan candidatas. Al reunir 50 elegibles sin pendientes anteriores, el backend guarda en conjunto el manifiesto congelado, el CSV de precios de esas 50 más SPY y el informe de decisión. El lanzador de análisis permite especificar el manifiesto mediante `--poblacion`.

Entrada: `uv run software/backend.py cerrar-poblacion ranking_manifest.json --evidencia expedientes.json --precios cotizaciones.csv --insumos insumos_preliminares.json --salida carpeta_nueva`. El JSON de expedientes contiene un objeto `companies` por ID de la clasificación. Cada entrada declara `identity_status` (verified, rejected o pending), `ticker`, `domicile` (US para admitir) e `instrument_kind` (common_stock para admitir), y conserva `identity_evidence` como referencias `path` y `sha256` a fuentes archivadas. Un rechazo de identidad declara `reason`. Las identidades con varios tickers requieren `continuity_evidence`; un ID `orig:*` requiere reconciliarse con una identidad histórica antes de ser elegible. Para precios se declara `price_status` (complete, unavailable o pending) y `price_evidence` con las referencias a los originales o al intento documentado. Las filas de precios válidas vinculan `source_ref` con el SHA-256 archivado. `--insumos` proporciona LM, FinBERT y el original de SPY con sus huellas. Los archivos relativos de cada expediente se resuelven desde su propio manifiesto.

El software verifica estructura, coherencia y huellas de la evidencia local. La comprobación documental de domicilio, clase y continuidad aporta los dictámenes del expediente. En una prueba sintética se comprobó el umbral inclusivo del 95 %, la exclusión al 90 % aunque el expediente declarase cobertura completa, el bloqueo con una candidata anterior pendiente, el rechazo de una clasificación alterada y la importación de los precios congelados. Se ejecutó la CLI contra T168 y T169 con el expediente todavía vacío: 7.037 revisadas, ninguna elegible acreditada y cierre bloqueado con informe. Quedan incorporar la evidencia histórica y las cotizaciones faltantes, congelar la población real y ejecutar el análisis.

#### 15.26.41 Selección definitiva desde cotizaciones originales (T172)

25 de noviembre de 2026. `cerrar-poblacion` admite ahora un manifiesto JSON de originales diarios Yahoo además del CSV canónico T171. El backend verifica los archivos y su símbolo de proveedor, la moneda USD, la frecuencia diaria y el tipo de instrumento. Convierte fechas con la zona de mercado y calcula apertura y cierre con el mismo factor `Adj Close / Close`. Un símbolo de proveedor distinto de los candidatos de la clasificación requiere un archivo que documente la correspondencia. Los expedientes históricos siguen aportando los dictámenes de identidad, clase, domicilio y continuidad exigidos por D04. Los fallos de descarga no acreditan indisponibilidad definitiva. Los originales Yahoo archivados permiten acreditar la fase de precios desde las filas calculadas, sin declarar a mano el porcentaje de cobertura ni preparar un CSV previo.

Con `--precios originales.json`, el objeto contiene `window: ["2009-12-01", "2020-02-28"]` y `series` por ID de empresa o `SPY`. Cada serie indica `symbol`, `path`, `sha256` y, si procede, `symbol_evidence` con referencias archivadas. Cada revisión completa conserva los originales y la procedencia en el informe, y el lanzador local exige que la población congelada conserve su huella y las 50 elegibles exactas del informe. Sigue disponible la entrada CSV de T171.

El ensayo real de T172 leyó 70 originales compatibles por símbolo, incluido SPY. De las primeras 50 candidatas, 42 tienen cotizaciones que alcanzan el mínimo de cobertura en este ensayo. Se archivaron 44 respuestas de 50 peticiones a Yahoo, seis siguieron pendientes y se reutilizaron originales T169. La consulta de prueba de informes de EDGAR devolvió 403 para el archivo consultado, aunque la API de presentaciones de la SEC respondió. El expediente histórico real sigue pendiente. Salida 2 con informe para 7.037 candidatas y sin lista congelada. La suite de población comprobó que el modo de originales selecciona las mismas 50 del caso sintético T171, aplica el factor a apertura y cierre y rechaza un manifiesto de cierre alterado.

#### 15.26.42 Cierre empírico de la población FNSPID (T173)

25 de noviembre de 2026. Se aplicó el selector T172 a la clasificación real de los 7.037 identificadores de T168, en orden de noticias canónicas. Se prepararon 65 expedientes y 76 originales de entrada, incluido SPY. Los expedientes conservan fichas con fuentes primarias, copias de presentaciones SEC cuando estuvieron disponibles y evidencia de cambios de símbolo. La comprobación histórica usa el domicilio durante el periodo y documenta las reorganizaciones que afectan a la continuidad del instrumento. Para BK, GPS y BLL se recuperó la ventana completa con BNY, GAP y BALL, respectivamente. Se conserva la evidencia del proveedor y de los cambios de ticker.

El selector cerró sin bloqueos después de 61 candidatas. Las 50 elegibles tienen 2.578 sesiones utilizables cada una en la ventana de precios del 1 de diciembre de 2009 al 28 de febrero de 2020, igual que SPY. El corte quedó en DUK, puesto 61. Las once exclusiones se motivan en el informe. Para JWN se constató que Yahoo no proporcionó la serie de la ventana en ambos hosts y se adjuntó la comunicación oficial de retirada de cotización de 2025. El dictamen de disponibilidad se refiere al proveedor del estudio. En AVGO se aplicó el requisito al tramo de la acción estadounidense desde abril de 2018. Para BKR se respetó la distinción entre el instrumento emitido en 2017 y la serie anterior BHI que recoge su 10-K.

La población, el informe y las 131.478 cotizaciones ajustadas quedaron guardados en `pruebas/T173/cierre-validado/`. Se verificó el manifiesto con el lector del backend, se cotejaron las huellas de los insumos y se comprobó que las 51 series tienen las mismas fechas y apertura y cierre positivos. La selección depende de la disponibilidad de precios históricos. Queda pendiente ejecutar el análisis definitivo de sentimiento con LM y FinBERT, construir el panel y estimar los modelos.

#### 15.26.43 Revisión de lógica, matemáticas y respaldo documental (T174)

25 de noviembre de 2026. Revisión del árbol de trabajo sobre `aa7215a`, incluidos los cambios locales T168–T173, con tres revisores independientes y comprobaciones de coordinación. Informe en `maestro §16.14`; evidencia en `pruebas/T174/`. No se cambió el software de producción ni se alteraron las bases reales.

Hallazgos pendientes: (1) la protección de inmutabilidad compara las rutas absolutas del registro y permite modificar una revisión publicada tras copiar la raíz; reproducción sintética con inserción de precio y cambio de SHA256; (2) el cierre histórico T173 requiere reacreditación: el preparador marca `verified` tras contrastar snapshots actuales y crear fichas propias con URL; cinco elegibles llevan informes de 2019 y BLK aporta un PDF de reorganización de 2024, mientras 118 intentos de informes adicionales siguen `pending`; los casos AVGO, BKR y CI ilustran referencias sin el original histórico en su evidencia; (3) base, precios y LM del manifiesto congelado apuntan a rutas C: inexistentes, aunque los archivos están en D:; (4) el filtro `common` de D10 no intersecta los métodos: la consulta real ejecutada en memoria con un `score_gap` LM produce once filas LM y doce FinBERT; (5) el selector acepta SPY con una sola fila en un calendario de veinte sesiones. El SPY real T173 está completo. La revisión no demuestra que los hechos históricos afirmados sean falsos, sino que su acreditación local es insuficiente. Se conserva el cierre T173 sin certificarlo como población históricamente validada hasta resolver esta limitación y repetir los dictámenes que cambien.

Comprobaciones favorables: OLS con covarianza bidimensional y Ridge coinciden con fórmulas independientes; t con grados 1 y 2 coincide con expresiones cerradas. Las 131.478 filas de precios, 2.578 por cada uno de los 51 instrumentos, se reproducen desde los JSON originales con cero diferencias de apertura ajustada, cierre y referencia de origen, y cero huellas incorrectas. Esto no certifica externamente la exactitud del proveedor. Pasaron doce suites —incluida población—, los tres grupos de aceptación, callbacks, Ruff y análisis sintáctico. `fuente` falló en el sandbox con `E_PUBLISH`; no se repitió fuera ni se concluye un defecto de producción. No se regeneró la matriz V01–V58 completa ni se acreditaron sus parciales históricos. El intento matemático en disco quedó interrumpido; la comprobación pertinente se completó en memoria tras el rechazo automático de su ejecución escalada. El estudio definitivo y la precisión contra etiquetas independientes siguen pendientes.

#### 15.26.44 Acreditación histórica y correcciones de continuidad (T175)

Petición del 25 de noviembre y continuación del 26 de noviembre de 2026. Se implementó la política `archived_passages_v1`: el selector exige una evaluación explícita del periodo con originales PDF/HTML, procedencia, huellas, localizadores y pasajes presentes en el documento original. Identidad, instrumento, domicilio y continuidad se distinguen de una ficha generada; los descartes también requieren identidad y causa documentadas. El lector vuelve a verificar los expedientes y originales. Se añadieron pypdf 7.1.0 y cryptography 50.0.2 a los metadatos inline de ambos puntos de entrada para extracción y PDF cifrado; dependencias auxiliares de adquisición aisladas en pruebas/T175/deps, sin instalación persistente del proyecto.

La ejecución real parcial en `pruebas/T175/cierre-parcial/` quedó bloqueada. Entre las primeras 61 candidatas: una elegible documentalmente en esa ejecución (CI), siete excluidas y 53 pendientes; esto no significa que las pendientes sean inelegibles, sino que sus nuevos expedientes aún no se han integrado/completado. T173 permanece intacta como antecedente. El inventario parcial de población contiene 40 documentos para 45 empresas, además de originales y expedientes de casos especiales y tempranos. Descargas fallidas 403/404/429 quedaron registradas y no se consideraron adquisiciones. La investigación por tres agentes se interrumpió por límite de uso; sus resultados parciales se conservaron. No se presenta el cierre histórico como final ni se ejecutó el estudio científico.

En la continuación se corrigió la protección de inmutabilidad tras traslado: la guarda comprueba también la revisión respecto a la ubicación actual del registro. SPY requiere al menos el 95 % de sesiones utilizables y su cobertura se publica. D10 intersecta claves entre mediciones y horizontes; para el estudio exige dos paneles compatibles LM y FinBERT, registra sus IDs y bloquea ambigüedades. El lanzador construye ambos paneles antes de analizar. Los nuevos insumos del cierre parcial usan rutas D: sin reescribir los manifiestos antiguos; la población definitiva con rutas actualizadas sigue pendiente del cierre histórico.

Comprobaciones ejecutadas: regresiones de fichas propias, citas inventadas, periodos actuales insuficientes, página PDF incorrecta y originales alterados; suite población, comparación LM/FinBERT en memoria (11 claves comunes frente al caso anterior 11/12), bloqueo de SPY 1/20 y protección de una revisión trasladada. Suite ciencia superada tras el cambio D10; integración y callbacks superados durante T175 antes de las correcciones posteriores de traslado/SPY/D10. La revisión independiente final, la validación global final y la integración documental completa siguen pendientes. Sin cambios de datos reales, commit ni push.

Nota posterior del 26 de noviembre, T175. La revisión independiente de las correcciones confirmó las reproducciones de traslado y muestra común; detectó una discrepancia menor entre cierre y lector con SHA256 en mayúsculas. Se corrigió la comparación y la referencia devuelta, y la suite población pasó con una nueva regresión de cierre/lectura en ese caso. Publicación y e2e pasaron tras las correcciones principales; los expedientes históricos siguen en integración. Los agentes de investigación pudieron reanudarse al estar nuevamente disponibles, sin tratar como completas sus entregas interrumpidas.

##### Bloqueantes actuales y posibles soluciones (T175, estado de trabajo)

Registro anadido el 26 de noviembre de 2026 a peticion del usuario (resumen operativo). No sustituye al maestro ni al diario; es un estado de trabajo para priorizar el cierre.

Bloqueantes principales:
- Poblacion/cierre no validado definitivamente: tanda parcial referida en T175 con 1 elegible documental, 7 excluidas y 53 pendientes de integrar/acreditar; T173 se conserva sin certificacion historica completa hasta reacreditacion documental.
- Reproducibilidad de manifiestos/rutas: manifiestos congelados con rutas de otra maquina provocaron fallos; se requiere resolucion portable y verificacion de huellas antes de ejecutar el estudio.
- Guardas tras traslado/copia: T174 documento riesgo de escritura sobre revisiones publicadas tras copiar el arbol; T175 reporta correcciones y pruebas en el ambito descrito. Mantener pruebas/repros reproducibles como parte del cierre operativo.
- Comparabilidad D10 y cobertura SPY: T175 indica ajustes/probados (muestra comun entre LM y FinBERT, cobertura SPY en reglas descritas), con poblacion definitiva, revision/validacion global y analisis pendientes.
- Regresion/calidad: validacion repartida en `pruebas/` y suites citadas en documentos; conviene una puerta automatizada minima para invariantes criticos.
- Cierre cientifico: pendientes poblacion definitiva, validacion global, analisis definitivo e integracion documental completa de las correcciones recientes.

Posibles soluciones (prioridad):
1. Checklist de acreditacion documental por empresa (fuente primaria, pasajes localizados, campos clave) y distincion explicita entre "seleccion tecnica" y "acreditado".
2. Manifiestos portables (rutas relativas o resolucion documentada) con verificacion de `sha256` y validacion previa obligatoria.
3. Pruebas/repros de traslado que rechacen escrituras sobre revisiones mal registradas y procedimiento oficial de copia/movimiento documentado.
4. Interseccion de muestras congelada para comparaciones entre metodos con artefactos de perdidas publicadas.
5. Criterios explicitos de cobertura SPY (umbral/extremos) con tests sinteticos y sobre datos reales congelados.
6. Conjunto minimo de tests "gate" para invariantes criticos, con registro en diario/maestro.
7. Checklist final antes del analisis: poblacion acreditada, manifiestos validados, guards probados, muestras/coberturas verificadas, entorno/deps congelados.

Referencia operativa: `maestro §16.15` y `maestro §16.14`.

#### 15.26.45 Criterio de cierre preespecificado y prevalidador (T176)

26 de noviembre de 2026. El usuario aceptó la opción A: mantener la regla vigente sin rebajar la evidencia. Cada candidata pendiente se resuelve por orden de clasificación como elegible —identidad, instrumento, domicilio y continuidad acreditados con originales y pasajes— o como descarte documentado —identidad y causa—. No se omiten pendientes, no se reduce el número de 50 empresas y no se aceptan fichas propias ni fotografías actuales como prueba del periodo. La regla queda fijada antes de examinar asociaciones bursátiles; la decisión de incluir o excluir no puede apoyarse en resultados del análisis.

Se creó `maestro §16.16` con el esquema exacto del JSON de expedientes, plantillas de inclusión y descarte, reglas de lectura, códigos de error y tabla de seguimiento. Se añadió además el subcomando `verificar-expedientes` en `software/backend.py`, que reutiliza `_validar_expediente_historico` y comprueba expedientes, originales, huellas, evidencia de identidad, domicilio, clase de instrumento, ticker histórico y continuidad sin abrir DuckDB ni consultar precios. Su informe distingue `ready_to_include`, `ready_to_exclude` y `pending` por candidata, con los motivos exactos de cada caso. No comprueba cobertura XNYS, suficiencia de 50 empresas, SPY ni compatibilidad de paneles: esos controles continúan en `cerrar-poblacion`.

Comprobaciones: desarrollo con TDD; suite `poblacion` en verde, incluidas regresiones de pasaje inventado, SHA256 en mayúsculas, ausencia de evidencia de identidad, domicilio vacío y expediente no objeto; smoke real de la CLI con un expediente sintético; `py_compile` de los dos archivos y `ruff check --select E9,F63,F7,F82` sin hallazgos. Las once suites ejecutables con `duckdb` siguen en verde. `medicion` no pudo ejecutarse en la primera pasada por falta de `transformers` y `publicacion` reproducía en macOS una divergencia de rutas `/var/folders` frente a `/private/var/folders` en el propio verificador; ambos puntos se trataron en 15.26.46. No se han resuelto las 53 pendientes reales ni se ha ejecutado el estudio; T173 sigue como antecedente no reacreditado. Sin commit ni push.

#### 15.26.46 Verificación local completa de las comprobaciones disponibles (T176)

26 de noviembre de 2026. Se corrigió el verificador de `publicacion`: `TemporaryDirectory` se resuelve ahora a `Path(temporary).resolve()` antes de comparar rutas, porque en macOS `/var/folders` es un enlace a `/private/var/folders` y el parche que simula la cancelación entre `move` y `commit` no disparaba. El cambio afecta solo a la prueba; `publicar_revision_cientifica` no se modificó. La suite pasó.

Para `medicion` se instaló `transformers==4.57.6` únicamente en el entorno aislado temporal, sin cambiar los metadatos PEP 723 ni instalar dependencias en el proyecto. La importación arrastraba TensorFlow del sistema, compilado contra NumPy 1.x, por lo que la suite se ejecutó con `USE_TF=0 TRANSFORMERS_NO_TF=1`; el modelo diminuto es local y con semilla 42, sin descarga ni pretensión de calidad predictiva. La suite pasó.

Resultado final en esta copia: trece suites en verde —`contratos`, `fuente`, `auditoria`, `tratamientos`, `duckdb`, `limpieza`, `medicion`, `ciencia`, `ridge`, `publicacion`, `e2e`, `integracion` y `poblacion`—. La ejecución fresca de `aceptacion` generó la matriz `output/runs/a7dc6ace…/aceptacion_V01_V58.json` con 49 `passed`, 9 `partial` y 0 `not_verified`; el código de salida 2 es el comportamiento previsto mientras queden parciales. Los nueve parciales son limitaciones ya documentadas de verificación visual/manual, trazabilidad completa de procedencias, idempotencia entre identificadores de ejecución distintos y normalización de fecha sin hora desde el origen. `py_compile` y `ruff check --select E9,F63,F7,F82` siguen sin hallazgos. No existen expedientes reales en esta copia, por lo que la población y el análisis científico siguen pendientes. Sin commit ni push.

#### 15.26.47 Resolución de las 53 candidatas y nuevo cierre documental (T177)

26 de noviembre de 2026. Petición literal: «vamos a resolver las 53 candidatas». Se integraron los originales históricos locales de T175, se localizaron y archivaron los documentos faltantes y se redactaron 53 dictámenes con fuentes identificadas, SHA256, páginas/secciones y pasajes reproducibles por el validador vigente. Se mantuvieron la opción A, el orden de clasificación y el requisito de 50 empresas. La coincidencia de identidad fiscal, jurisdicción y clase en los originales extremos fundamenta una inferencia explícita de continuidad; los cambios societarios se documentan adicionalmente. No se examinaron asociaciones bursátiles del estudio para elegir candidatas. Los intentos HTTP fallidos y las páginas de navegación quedaron diferenciados de los originales utilizados. Se inspeccionaron visualmente 18 páginas de casos especiales, portadas con logotipos y formularios conjuntos.

El prevalidador sobre las primeras 61 candidatas registra 52 documentaciones de inclusión, nueve descartes documentales y cero pendientes; las 53 pendientes previas están resueltas. Nordstrom tiene identidad y acción histórica acreditadas, pero el cierre la excluye por falta de serie en Yahoo: se archivaron respuestas 404 semánticas de ambos hosts, con «No data found, symbol may be delisted», y se conserva el comunicado primario de retirada de 2025. El dictamen se limita a ese proveedor y fecha, no a la inexistencia universal de precios. FB se descarta por la IPO de mayo de 2012 declarada en el original histórico; EWJ por su identificación como ETF en el informe anual de iShares de 2014.

BLK se acredita mediante los formularios de 2010 y 2019 del emisor histórico; el documento de 2024 se usa únicamente para reconciliar el catálogo posterior con el canje automático de una acción por una. CMCSA se mantiene como clase A elegida, distinta de CMCSK antes del canje documentado de diciembre de 2015. BHI/BHGE/BKR se reconcilian con el original regulatorio y comunicado de 2010, el 10-K 2016, la consumación de 2017 y el 10-K 2019: canje de una acción por una más dividendo especial de 17,50 USD, declaración expresa de predecessor issuer y cambio de BHGE a BKR en octubre de 2019. El dividendo de 17,50 USD consta el 5 de julio de 2017 en el JSON original Yahoo verificado. Este dictamen corrige la exclusión provisional T173 por ruptura no reconciliada del instrumento; no atribuye la constitución del nuevo emisor al antiguo.

El selector completo guardó `pruebas/T177/cierre-validado/` con estado complete, sin bloqueos: 60 candidatas revisadas, diez excluidas y 50 elegibles, con corte en LLY, puesto 60. Respecto de T173 entra BKR y sale DUK por el corte; DUK conserva expediente documental completo y no se declara inelegible. Se verificó `leer_poblacion_definitiva`, que reprodujo los dictámenes y sus originales, y se comprobaron las 131.478 filas de 51 series, con 2.578 sesiones comunes cada una, apertura/cierre positivos y ausencia de duplicados. SPY tiene cobertura completa. Los manifiestos nuevos usan rutas D: resolubles en este entorno; los cierres anteriores no se reescriben.

Entorno del cierre: Python 3.14.7, DuckDB 2.0.0, pypdf 7.1.0 y exchange-calendars 4.11.3 en entorno temporal uv; el intento offline no encontró pypdf en caché y se preparó el entorno sin instalación persistente del proyecto. El prevalidador previo se ejecutó con Python 3.11 y pypdf 7.1.0. No se modificaron los dos archivos de producción, las bases reales ni los originales T173/T175; no se ejecutaron mediciones LM/FinBERT o análisis definitivo ni se repitieron suites globales de software. Informe trazable en `maestro §16.17`, dictámenes, fuentes y controles en `pruebas/T177/`. La revisión humana independiente de estos dictámenes, la validación del recorrido científico completo y el análisis siguen pendientes. Sin commit ni push.

#### 15.26.48 Validación del recorrido con el cierre T177 (T178)

27 de noviembre de 2026. Validación técnica nueva: trece suites y tres grupos de aceptación superados, callbacks sin ventana, AST y Ruff histórico correctos. El lector reprodujo T177 y se cotejaron las huellas de base de 19,75 GB, precios, LM y FinBERT. CSV: 131.478 precios positivos/finitos, 51 series con 2.578 fechas comunes, sin duplicados.

Recorrido aislado completado con 3.977 titulares reales de las 50 empresas y diez años: calendario XNYS, importación de precios, FinBERT y LM, evaluación, dos paneles de 125.800 filas, D10 principal y tres sensibilidades por método, y Ridge con las tres variantes T159. Muestra determinista sin usar sentimiento ni retornos; 498 pares empresa-año en los meses seleccionados, sin rellenar ausencias. Muestra común D10 de 3719 claves. Etapas bloqueadas: {}. Retornos y OLS contrastados independientemente; MAE y acierto direccional reproducidos, claves Ridge disjuntas y guardas de publicación comprobadas con la muestra. Publicación transaccional cubierta por la suite sintética, sin activación operativa de resultados de muestra. No se interpreta esta muestra como resultado del estudio ni precisión frente a etiquetas humanas. Informe `maestro §16.18`, evidencia en `pruebas/T178/`.

No se modificó el software de producción ni las bases reales. Python 3.14.7 y torch 2.11.0+cpu: el entorno no usa la RTX 5070 Ti. Preparar y verificar CUDA antes del corpus completo; memoria a 13M y recorrido definitivo no acreditados por esta muestra. Revisión humana independiente, ejecución definitiva e interpretación pendientes. Sin nueva matriz V01–V58 completa, revisión visual, commit ni push.

#### 15.26.49 Entorno CUDA preparado para la ejecución completa (T179)

27 de noviembre de 2026. Se corrige la resolución de dependencias que permitía reutilizar torch CPU. Los metadatos PEP 723 de backend y frontend fijan `torch==2.11.0+cu128` en Windows y conservan `torch==2.11.0` fuera de Windows, con fuente oficial cu128 exclusiva de torch. uv preparó los entornos aislados; sin instalar dependencias persistentes del proyecto ni cambiar el controlador. Índices oficiales y wheel CPython 3.14/Windows comprobados; se conserva CUDA 12.8 de T010.

Verificados Python 3.14.7, torch 2.11.0+cu128, runtime 12.8, RTX 5070 Ti, capacidad 12.0 y arquitectura sm_120, controlador 621.40. Operación matricial real y FinBERT congelado en cuda:0. Lotes 4/32/64/128 sobre 128 titulares, sin cambios de etiqueta frente a CPU. El camino real del backend puntuó los 3.977 titulares T178 en una copia T179, en 17.33 s totales, sin adaptaciones ni alternativa CPU; cero etiquetas distintas respecto de T178 y diferencia máxima de probabilidad 8.5234642e-06. Guarda de publicación correcta, sin activación operativa. Contratos, medición, callbacks, Ruff histórico, AST y TOML superados; no se repitieron suites ajenas al cambio de dependencias.

Lanzador local T168 preparado con metadatos CUDA, cierre T177 por defecto y guarda previa; `--verificar-entorno` probado sin iniciar el estudio. Informe `maestro §16.19`, evidencia local en `pruebas/T179/`. CUDA queda preparada; RAM del camino completo a 13M, ejecución definitiva y revisión humana siguen pendientes. Sin cambio de lógica científica, pesos o cierres anteriores. Las nuevas mediciones tienen otro ID por el SHA256 de código completo modificado. Sin commit ni push.

#### 15.26.50 Comprobación de RAM e inicio del recorrido completo (T180)

27 de noviembre de 2026. Petición de comprobar RAM e iniciar la ejecución. Con 31,06 GiB físicos y aproximadamente 20,1 GiB disponibles, se perfilaron 100.000 noticias reales por reservoir (semilla 42). El camino FinBERT sobre 13.042.040 titulares estima 11,34 GiB de estructuras Python, sin cachés/modelo/temporales/sobrecarga; no es una garantía ni medición de pico completo. Se liberan dos listas `rows` ya consumidas en FinBERT/LM, sin cambiar cálculos. Lanzador aislado T180 con límite DuckDB de 2.000 MB y cuatro hilos, temporales en disco, admisión con estimación × 1,30 + 3 GiB y monitor cada diez segundos; guarda de cancelación cooperativa si la RAM disponible cae por debajo de 1 GiB. No limita de forma dura la RAM Python ni interrumpe inmediatamente consultas en curso.

Contratos, medición, ciencia y Ridge superados con ese presupuesto; AST y Ruff histórico correctos. Se inicia el estudio con cierre T177, CUDA T179 y configuraciones científicas vigentes, en segundo plano desde 2026-11-27T10:24:48.809597+01:00; PID Python inicial 21564. Estado al registrar: running, etapa preflight; consultar el estado vivo en pruebas/T180/ejecucion.json. Se conservan insumos anteriores y código capturado por SHA256 y copia, con Git sucio documentado. Informe `maestro §16.20`, productos en `pruebas/T180/estudio/`, progreso/RAM/logs en T180. No se afirma estudio terminado ni cabida a escala ya acreditada; validación final, revisión humana e interpretación pendientes. Sin commit ni push.

#### 15.26.51 Titulares no puntuables y reinicio del estudio (T181)

27 de noviembre de 2026. T180 abortó a las 10:58 Europe/Madrid con 3.680.199/13.042.040 noticias porque un texto producía cero tokens de contenido. No fue un bloqueo de RAM y no quedó medición final. El error no persistió el ID del primer elemento; se identificaron cinco originales que reproducen la condición, compuestos exclusivamente de DEL U+007F, sin vínculos aceptados, con ordinales 4.593.676, 4.599.403, 5.760.503, 6.355.716 y 6.621.680. Tokenizador congelado: todos dan cero IDs sin tokens especiales. La búsqueda por clase Unicode no equivale a tokenizar exhaustivamente el corpus.

Backend integra la política `zero_content_tokens_v1`: noticias conservadas, sin etiqueta ni probabilidad artificial; registro por noticia/medición en `sentiment_unscored_titles`, motivo `title_zero_content_tokens`, cero tokens y SHA256 del texto fuente. Proyecciones empresariales hipotéticas con status not_scored y campos de puntuación nulos. Lotes vacíos de contenido no llaman al modelo; lotes mixtos, cache, progreso y reintentos se mantienen. Consulta, CSV, frontend, cobertura y publicación incorporan el estado, comprueban trazabilidad y distinguen ausencias no explicadas. Compatible con bases antiguas; nueva tabla como extensión de medición permitida en publicación. El panel conserva score_gap y D10 la muestra común; no cambia T177 ni el tratamiento científico de las entradas válidas.

Regresión roja/verde; trece suites, tres grupos complementarios, callbacks, AST y Ruff histórico superados. Prueba real CUDA con 3.982 titulares: 3.977 puntuados y cinco no puntuables con procedencia, exportación completa y cero errores de proyección. Dos paneles con las mismas 3.719 claves comunes de T178; etiquetas y probabilidades normales iguales a T179. Detalles y limitaciones en `maestro §16.21` y pruebas/T181/.

Intento nuevo iniciado de cero el 2026-11-27T11:47:28.994791+01:00, PID Python inicial 11636, con T177, CUDA y guardas RAM de T180; estado al registrar running, etapa preflight. Estado vivo en pruebas/T181/ejecucion.json, productos en pruebas/T181/estudio/. T180 y originales se conservan; estudio definitivo/revisión pendientes, sin nueva matriz V01–V58 completa, commit ni push.

#### 15.26.52 Seguimiento resistente a bloqueos Windows y nuevo intento (T182)

27 de noviembre de 2026. T181 abortó a las 12:12 Europe/Madrid, con 583.298 titulares, por WinError 5 al reemplazar ejecucion.json desde el callback de progreso. No fue un fallo de inferencia ni RAM. Se conserva el intento fallido. El módulo local de recursos T182 limita instantáneas a una por segundo, reintenta escrituras acotadamente y evita propagar fallos de telemetría al cálculo; guarda en memoria el avance y registra avisos/errores. La guarda de RAM precede al registro y no depende de que este se pueda escribir.

Regresión roja/verde, bloqueo real con handle Windows, recuperación posterior y estrés de 300 actualizaciones/4.620 lecturas concurrentes: cero JSON corruptos, 245 errores tolerados. Sin cambios en los dos archivos de producción ni repetición de sus suites T181. Estudio reiniciado de cero en T182 desde 2026-11-27T11:16:16.183202+00:00 UTC, PID inicial 14624; estado vivo en pruebas/T182/ejecucion.json. Se conserva CUDA, T177 y la configuración científica. Informe maestro §16.22; seguimiento solicitado cada quince minutos en el chat activo, sin automatización de este trabajo concreto. Resultado definitivo y revisión pendientes, sin commit ni push.

#### 15.26.53 Fallo al confirmar la transacción FinBERT en T182

28 de noviembre de 2026.

Resultado del intento (28 de noviembre de 2026). El proceso falló a las 2026-11-28T04:42:12.858727+00:00 UTC, durante `finbert`, después de completar la inferencia de 13.042.040 noticias. El `commit` de la transacción de `sentiment_titles` alcanzó el límite interno DuckDB de 1,8 GiB y no pudo fijar un bloque de 256 KiB (`TransactionContext Error`). No fue falta de RAM física: quedaban 9.200.435.200 bytes disponibles (~8,57 GiB); el pico residente del proceso fue 11.785.355.264 bytes. La excepción se originó en `_puntuar_copia_finbert` (`software/backend.py:2434`).

La etapa FinBERT no cerró ni generó manifiesto o resultado global; LM, paneles y análisis no comenzaron. Se conserva el estado `failed`, traceback, logs e intento T182. No se certifican puntuaciones guardadas de esta transacción. La base de precios local permanece conservada. Hubo además dos errores de telemetría WinError 5, pero el estado final se escribió y el estudio se detuvo por el límite DuckDB. Sin cambios de código ni nuevo intento. El fallo quedó documentado antes del apagado del equipo solicitado por el usuario, cinco minutos después. Informe ampliado en `maestro §16.22`; ejecución definitiva y revisión independiente pendientes.

#### 15.26.54 Recuperación FinBERT y carga masiva (T183)

28 de noviembre de 2026. Autorizado un temporal recuperable y escritura más rápida tras T182. FinBERT conserva un archivo finbert-<measurement_id>.sqlite en la carpeta de salida, fuera de la copia DuckDB descartable. Guarda por texto exacto recortado, revisión inmutable del modelo, alcance y SHA256 de código; cada lote se confirma con SQLite synchronous=FULL. Los textos sin tokens se guardan como no puntuables. Al repetir con la misma carpeta y código/modelo, se recuperan los lotes confirmados y solo se infieren los pendientes; un cambio de texto no reutiliza su puntuación. forzar descarta la caché de esa medición. El temporal se conserva tras éxito o fallo; no representa una medición publicada.

La carga usa CSV y COPY de DuckDB por bloques de 10.000 noticias en vez de INSERT por fila, confirmando cada tabla del bloque en la copia provisional. Si falla la carga se descarta esa copia y se reconstruye desde el temporal; los avances de carga DuckDB no se reanudan directamente. La publicación y validaciones finales continúan siendo obligatorias. El progreso distingue recuperación, inferencia, guardado y validación. No cambia el límite de memoria del lanzador. Persisten las estructuras completas de noticias/resultados en RAM: su reducción a streaming queda pendiente. SQLite por lote añade coste de durabilidad; la mejora de velocidad a 13M no está medida.

Suite medicion superada con modelo diminuto local, incluidos no puntuables, carga masiva e interrupción deliberada durante guardado seguida de recuperación con forward del modelo prohibido y comparación de probabilidades. No se reinició el estudio completo. T182 no tenía este temporal y su inferencia perdida no se recupera. Para reanudar, repetir la operación con la misma carpeta de salida; si ya existe sentimiento.duckdb completo se mantiene el rechazo de sobrescritura. Revisión científica independiente y ejecución definitiva pendientes.

#### 15.26.55 Nuevo recorrido completo T184

28 de noviembre de 2026. Petición de repetir e2e con el corpus completo. Iniciado intento aislado en pruebas/T184 a 2026-11-28T09:03:30.945772+00:00 UTC, PID Python 18368, con código T183 capturado, cierre T177, 13.042.040 noticias y 50 empresas. CUDA verificada de nuevo: torch 2.11.0+cu128, runtime 12.8 y RTX 5070 Ti con operación real. RAM inicial disponible 18090323968 bytes frente a admisión de 19050245918 bytes; disco D con aproximadamente 2.885 GiB libres. Mantiene presupuesto DuckDB 2GB decimales y cuatro hilos, guarda de RAM y telemetría resistente T182. Temporal recuperable T183 en carpeta de etapa finbert. Estado al registrar running/preflight; no acredita finalización ni rendimiento a escala. Estado vivo y logs en pruebas/T184; intentos anteriores conservados. Resultado, validación final y revisión independiente pendientes.

28 de noviembre de 2026. T184 terminó a las 10:32:31 UTC (11:32:31 Europe/Madrid), status failed/E_CANCELLED, con 1.218.352/13.042.040 noticias. La guarda de RAM activó cancelación al caer la disponibilidad a 532.787.200 bytes (508 MiB); no se atribuye a DuckDB. Pico residente 10.924.535.808 bytes. Temporal SQLite conservado, tamaño observado 93.872.128 bytes; comprobación de integridad en curso. No hay medición final ni análisis. No se relanza automáticamente; investigar consumo global de memoria antes de reanudar con la caché T183. Seguimiento cambiado a treinta minutos por petición literal «revisalo cada 30 minutos»; fallo comunicado al detectarlo. Se conserva autorización previa de apagado tras registrar fallo y esperar cinco minutos.

#### 15.26.56 FinBERT con memoria acotada y recuperación T184 (T185)

28 de noviembre de 2026. Autorizada mejora de memoria y continuación desde T184. FinBERT lee news con cursor independiente y fetchmany(10000); resuelve asignaciones del bloque, recupera o infiere sus textos, confirma la caché SQLite y carga CSV/COPY antes del bloque siguiente. Diccionarios de noticias, textos y resultados se limitan al bloque; el cómputo de textos únicos usa tabla temporal SQLite. La fila measurements se añade tras completar todos los bloques. Se mantienen revisión del modelo, tokenización/truncamiento a 512, etiquetas y política de no puntuables. La identidad de medición nueva refleja el SHA256 de código nuevo.

Suite medicion superada dos veces durante el cambio, con modelo diminuto local, no puntuables, comparación de probabilidades y recuperación tras interrupción con inferencia prohibida. No es una medición de pico RAM a escala completa. Las etapas posteriores, incluido LM, conservan su implementación previa y pueden requerir mejoras adicionales.

Caché T184 validada mediante quick_check y lectura de todas sus puntuaciones (probabilidades finitas, suma, etiqueta, longitud y tipos); copia trazada a la identidad nueva en pruebas/T185/estudio/finbert. Original T184 intacto; migracion_cache.json registra origen, SHA256, códigos antiguo/nuevo, modelo/revisión y compatibilidad explícita. Se reutiliza la base de precios T184 por huella, evitando repetir su importación. El lanzador T185 conserva preflight T177 y CUDA, añade registros de procesos de mayor memoria y mantiene cancelación cooperativa bajo 1 GiB disponible; admisión inicial 8 GiB para FinBERT por bloques, presupuesto DuckDB de 2GB decimales y cuatro hilos. La admisión no garantiza cabida de las etapas posteriores. Arranque T185 observado a 2026-11-28T12:30:12.998384+00:00 UTC (13:30 Europe/Madrid), PID 1044, running/preflight, con 14909767680 bytes de RAM disponible. Caché migrada con 351.516 textos únicos y huella de origen deefd06acf8377b530993488407500d824a4877e149e99b29d7791f0106094ed. El contador nuevo recorre también noticias recuperadas; no representa únicamente inferencia nueva. Estado vivo pruebas/T185/ejecucion.json. Código capturado en pruebas/T185/codigo. Resultado final y pico real de memoria pendientes.




29 de noviembre de 2026. Reanudación solicitada tras la pausa manual de la noche anterior. T185 quedó pausado en 7.230.000/13.042.040; la caché SQLite recuperable permaneció en la misma carpeta y sin diario pendiente. No se completó entonces la comprobación SQLite quick_check. Al reanudar, CUDA se verificó (torch 2.11.0+cu128, runtime 12.8, RTX 5070 Ti) y la admisión observó 18.412.384.256 bytes disponibles. El primer relanzamiento falló en preflight porque el lanzador intentó volver a crear plantillas científicas ya existentes; no cambió la base ni la caché. Se ajustó solo el lanzador local T185 para reutilizar las cuatro plantillas existentes completas y rechazar conjuntos incompletos; las decisiones no se sobrescriben. Nuevo lanzador capturado en pruebas/T185/codigo, SHA256 e84b... actualizado en ejecucion.json. Segundo relanzamiento iniciado 09:17 Europe/Madrid; a las 09:23 estaba en etapa finbert, aún cargando, sin nuevo contador. RAM disponible observada 17.400.360.960 bytes. La puntuación recuperable sigue ligada al backend/modelo verificados; las etapas posteriores y el resultado final siguen pendientes.

#### 15.26.57 Reanudación del recorrido T185

#### 15.26.58 Diagnóstico de RAM y continuación (T187)

29 de noviembre de 2026. T187: análisis de cancelación RAM y continuación solicitados. Telemetría procesos.jsonl identifica node PID 872: 27.564.224.512 bytes residentes y 105.965.256.704 bytes privados en el episodio 11:14–11:15 UTC; RAM libre mínima observada 123.097.088 bytes. Tras desaparecer node, RAM libre vuelve a 27,6 GB; la cancelación cooperativa ya estaba activada. No consta la aplicación padre ni se atribuye el consumo a FinBERT. Proceso externo ausente al comprobar inventario elevado. Se conservan fallo/logs y caché SQLite; último bloque DuckDB registrado 7.650.000, contador 7.654.018. Reanudado mismo T185 a 12:59:15 UTC (13:59 Europe/Madrid), PID 13684, running/preflight, 24.104.591.360 bytes disponibles. Backend, modelo y guarda permanecen; resultado pendiente.

#### 15.26.59 Presupuesto DuckDB y relanzamiento (T188)

29 de noviembre de 2026. T188, petición literal «arreglalo y volvemos a lanzarlo». El intento previo falló a 16:03 UTC en COPY FinBERT con 8.340.000 noticias y límite DuckDB de 1,8 GiB agotado; había 20.721.758.208 bytes físicos disponibles. Último bloque completo registrado 8.330.000; caché SQLite conservada. Se modifica únicamente recursos.py local T185: límite explícito 6GiB, dos hilos, preservación del orden mantenida y admisión inicial elevada de 8 a 12 GiB disponibles; guarda global bajo 1 GiB conservada. Backend/modelo sin cambio, misma caché y carpeta. Versión previa de recursos conservada en codigo/recursos_pre_T188.py y fallo/logs archivados. Relanzamiento observado a 16:50:59 UTC (17:50 Europe/Madrid), PID 25352, running/preflight; configuración real consultada y aserción superada: 6.0 GiB y dos hilos. RAM libre 22.719.307.776 bytes. CUDA/preflight y resultado a escala pendientes; aumentar el presupuesto evita el techo anterior pero no certifica finalización.

#### 15.26.60 Recuperación directa de DuckDB (T189)

29 de noviembre de 2026. T189, peticiones «para el proceso y hacemos los ajustes para poder reanudar rapido» y «adelante con los ajustes». T185 detenido a petición del usuario con caché SQLite conservada. FinBERT usa ahora una copia DuckDB persistente sentimiento_parcial.duckdb y un manifiesto de identidad ligado a fuente, huella de código, modelo, revisión, alcance y lote. Cada bloque de hasta 10.000 noticias escribe las tres tablas de sentimiento y finbert_progress en una sola transacción DuckDB; el cursor ordenado por rowid continúa después del último rowid confirmado. La caché SQLite de puntuaciones y la tabla seen se conservan; la copia previa T185 no se puede recuperar porque vivía en un directorio temporal. Se migraron 5.836.173 puntuaciones únicas desde la caché T185 al nuevo ID 3b7e4115… mediante backup SQLite; quick_check del destino devolvió ok. Original preservado y trazabilidad en pruebas/T185/migracion_cache_T189.json. La suite medicion pasó con interrupción deliberada tras confirmar un bloque, lectura de finbert_progress, reanudación sin inferencia repetida y comparación de puntuaciones. El primer arranque con este código debe construir la copia persistente una vez desde la base fuente y la caché; después la recuperación evita reconstruir bloques ya confirmados. Ejecución completa sigue pausada; rendimiento y escala real de este mecanismo pendientes.



#### 15.26.61 Revisión y primer arranque recuperable (T191)

29 de noviembre de 2026. T191, petición literal «revisa los cambios y adelante con el primer arranque». Se revisaron el punto DuckDB, el origen congelado, la identidad de código y la caché migrada: SHA256 backend 1da106cd75820310ddb5ddffd1e672b9726b416ee3da3b59aa031be4289f568f, ID de medición 3b7e4115664d0966de9803550a5c9f572d7e41ec04383bbf519ee09a99c11475, 5.836.173 puntuaciones únicas. No existía copia parcial previa de este código; se capturó el backend en pruebas/T185/codigo. La suite medicion de T189 había superado interrupción y reanudación; git diff --check y compilación Python correctos. Primer arranque a 2026-11-29T17:57:23.874111+00:00 UTC (18:57 Europe/Madrid), PID 26844, CUDA torch 2.11.0+cu128/RTX 5070 Ti verificada, DuckDB 6.0 GiB y dos hilos, 21.511.966.720 bytes RAM libres. La primera copia persistente se creó en sentimiento_parcial.duckdb y sentimiento_parcial.json; el primer bloque de 10.000 noticias quedó confirmado y registrado a las 19:14 Europe/Madrid. El proceso continúa en FinBERT; el primer arranque reconstruye desde la caché SQLite y la recuperación directa desde DuckDB se aplicará a interrupciones posteriores. Resultado final, pico RAM y etapas posteriores pendientes.
#### 15.26.62 Bloqueo SQLite, recuperación y cancelación de apagado (T192)

30 de noviembre de 2026. T185 se detuvo a las 09:41 Europe/Madrid al confirmar una transacción de la caché SQLite (`database is locked`), con 11.140.000 de 13.042.040 noticias confirmadas atómicamente en `sentimiento_parcial.duckdb`; `finbert_progress` registraba `last_rowid=11139999`, 3.643.233 asignaciones y cinco titulares no puntuables. Quedaban aproximadamente 20,9 GB de RAM libres; no fue agotamiento de memoria. La caché SQLite de esta medición pasó `PRAGMA quick_check(1)` con resultado `ok` y conserva 7.988.255 textos en `scores` y `seen`. Se cambió su modo de diario de `delete` a `wal` con el proceso detenido para reducir bloqueos de escritura por lectores; el backend y la identidad de medición permanecen iguales. T185 se relanzó a las 09:56 Europe/Madrid, CUDA verificada, en comprobación inicial. La orden de apagar el PC al finalizar o fallar fue cancelada por el usuario; no hay apagado programado. La recuperación del cursor en el proceso nuevo y las etapas posteriores siguen pendientes de observación.

#### 15.26.63 Limpieza autorizada y traslado al SSD (T193)

30 de noviembre de 2026. Petición del usuario: «adelante con el borrado, la detencion controlada, el traslado del proyecto al ssd». La cancelación cooperativa de T185 se solicitó mediante CPython 3.14 `sys.remote_exec`, activando exclusivamente `recursos.cancel`; las bases cerraron y el lanzador registró `E_CANCELLED`. DuckDB conserva 11.320.000 noticias confirmadas, `last_rowid=11319999`, 3.654.188 asignaciones y cinco titulares no puntuables. El contador en memoria llegó a 11.324.497; el bloque no confirmado se retomará desde el punto persistente. Código backend SHA256 `1da106cd…`, modelo y medición `3b7e4115…` se conservan.

Se autoriza eliminar exclusivamente las bases de precios de T180/T181/T182 y los temporales abandonados `tmpdxfga4l_`/`tmpf5vvjenp` de T185, preservando logs, configuraciones, evidencia, cachés y T184, que es fuente activa. La comparación física inicial detectó SHA256 distintos entre T180 y T184 y bloqueó el borrado; el contraste lógico por tablas queda trazado en `auditoria_bases_T193.json`. Estado de limpieza: `complete`; bytes eliminados: 98953991515. No se elimina ningún otro archivo grande.

Destino autorizado: `C:\Users\hugoo\Desktop\TFM`. La copia conserva el proyecto completo restante y Git, calcula SHA256 por archivo durante la lectura y verifica nuevamente todos los archivos del destino. Estado: `copy_verified`; bytes de copia: 227797915187. El original del externo queda conservado después de la limpieza expresamente autorizada.

La adaptación local del lanzador resuelve las rutas de insumos en el SSD. Los cierres originales T177 no se reescriben: se generan manifiestos derivados con rutas locales y sellos recalculados, se reproduce la validación histórica completa y se mantiene el payload original como identidad científica. El manifiesto parcial FinBERT solo actualiza ruta y fingerprint físico tras verificar SHA256 de fuente y copia; se conserva su versión anterior. El backend permanece idéntico. El monitor local incorpora cancelación cooperativa con menos de 8 GiB libres en el SSD, además de la guarda RAM anterior. Preparación: `prepared`. Reanudación verificada: `running_verified`. No se programa apagado; resultado completo del estudio y revisión humana pendientes.

Evidencias operativas en `pruebas/T185/`: `cancelacion_T193.json`, `limpieza_T193.json`, `auditoria_bases_T193.json`, `traslado_T193_archivos.jsonl`, `traslado_T193_estado.json`, `preparacion_ssd_T193.json` y `reanudacion_ssd_T193.json` según etapa. Sin commit ni push.

#### 15.26.64 Seguimiento periódico y entrega de resultados (T194)

30 de noviembre de 2026. El usuario solicita seguimiento cada tres horas y una entrega que reúna todos los resultados y el flujo completo seguido para obtenerlos. Se crea el seguimiento local del chat `comprobar-tfm-y-preparar-resultados` (activo, intervalo tres horas), con proyecto activo en `C:\Users\hugoo\Desktop\TFM`. El encargo persistente está en `pruebas/T185/ENCARGO_RESULTADOS_Y_SEGUIMIENTO.md` y el registro en `seguimiento_T194.json`. Al detectar finalización se cotejarán estado, `resultado.json` y manifiestos; se entregarán `RESULTADOS_TFM.md` y `RESULTADOS_TFM.docx` equivalentes, con tablas, diagnósticos, interpretación prudente, flujo reproducible, versiones, huellas, decisiones y enlaces a los resultados detallados conservados. Tras una entrega verificada se pausará el seguimiento para evitar duplicados. En caso de fallo o bloqueo se informará del estado real sin certificar éxito completo.

FinBERT consta terminado mediante su manifiesto `complete`, CUDA: 13.042.040 noticias recorridas, cinco no puntuables, 9.525.950 textos únicos y 3.752.275 asignaciones. El estado observado al registrar es `running/lm` a 2026-11-30T14:32:37.147349+00:00; las etapas restantes y la interpretación final están pendientes. El contador final heredado de FinBERT no es progreso de LM. No se cambia el cálculo, no se abren bases con escritor ni se programa apagado. La entrega y el aviso final quedan pendientes de una ejecución futura del seguimiento; esta intervención no declara entregado el informe.

#### 15.26.65 Contador de LM sin reinicio (T195)

30 de noviembre de 2026. Petición literal: «podemos poner un contador de avance sin interrumpir el proceso?». Se añade un observador externo a LM sin reiniciar T185, sin abrir otra conexión a la base activa ni modificar los archivos de backend/recursos o los datos científicos. El PID del cálculo sigue siendo 13192 y el SHA256 del backend sigue en `1da106cd75820310ddb5ddffd1e672b9726b416ee3da3b59aa031be4289f568f`. CPython 3.14 `sys.remote_exec` ejecuta un observador protegido que lee el marco activo de `aplicar_sentimiento_diccionario`; durante la escritura de titulares obtiene el ordinal por iteración de claves, sin copiar el diccionario, y durante las asignaciones lee `inserted + unscored`. Solo escribe telemetría y actualiza campos de progreso de `recursos.state`; cualquier error del observador queda capturado separadamente.

El monitor independiente muestrea cada 60 segundos y termina cuando cambia el PID, la ejecución deja de estar activa o sale de LM. Evidencias: `pruebas/T185/lm_avance.json`, `monitor_lm_T195.json`, `monitor_lm_T195.pid` y `prueba_contador_T195.json`; guiones `observar_lm_T195.py`, `monitor_lm_T195.py` e `instalar_contador_T195.py`. Las pruebas con marcos sintéticos verificaron ambas fases (2/5 titulares y 4/6 asignaciones), antes de solicitar una muestra real. La primera muestra real informó 5.134.661/12.315.931 titulares escritos (41,6912 %), con un coste observado de 253,64 ms. El valor cuenta como mínimo las filas anteriores a la actual; la incertidumbre es una fila. No se afirma impacto nulo: el muestreo ocupa brevemente el hilo principal, con un coste pequeño medido en esa primera muestra.

Los 12.315.931 son los titulares puntuables por LM que el bucle ya había preparado, no el total del corpus (13.042.040). Después queda la escritura de asignaciones empresariales; el porcentaje y la estimación de tiempo son por fase y no representan el porcentaje global del estudio. Una velocidad y ETA se calculan solo con al menos dos muestras de la misma fase; una ETA inicial no certifica el tiempo total de LM. Snapshot al registrar: 5153010/12315931, fase `escritura_titulares`, a 2026-11-30T20:38:18.132929+00:00. El seguimiento cada tres horas de T194 y la entrega final permanecen activos; no se programa apagado ni se hace commit/push.

#### 15.26.66 LM por bloques y recuperación del avance (T196)

30 de noviembre de 2026. Petición literal: «podemos hacer que sea por bloques, que se pueda recuperar el avance deteniendo el proceso con seguridad?». Se confirmó el cuello de botella de LM: inserciones individuales con autocommit. La salida vivía en `TemporaryDirectory` y la escritura de titulares no consultaba la cancelación, por lo que activar el evento sin más no habría detenido pronto el bucle y una salida normal habría eliminado el temporal.

La parada autorizada se probó primero en un marco sintético: preservación del contexto temporal específico, cierre de la conexión y cancelación antes del siguiente SQL. Después se aplicó al PID 13192 con CPython 3.14, conservando el temporal LM antes de activar la cancelación y haciendo que la siguiente llamada consultase el evento. El cierre registró `E_CANCELLED`. La base cerrada contiene exactamente **5.704.870 titulares LM y cero asignaciones LM**. Se validaron probabilidades, etiquetas, tokens y ausencia de valores inválidos en todas esas filas; 200 titulares reales reprodujeron exactamente las puntuaciones originales. La fuente FinBERT mantuvo SHA256 `a9aeb6a8efc3b538384277ff17c7e862dc9c691e75665bd477bbf379c8aa7ccd` y la base LM previa a la adopción tenía SHA256 `37b16670e56865894f8778f988c346e96b27d55dff6dc9ad5580121c0b7391da`. Esta última se trasladó mediante rename a `estudio/lm/diccionario_parcial.duckdb`, sin copiar 23 GB ni perder las filas confirmadas.

`aplicar_sentimiento_diccionario` conserva las reglas, el diccionario y la tokenización anterior. Procesa noticias por bloques de 10.000 con cursor por rowid y anti-join para reutilizar las puntuaciones existentes, sin asumir que las filas heredadas forman un prefijo. Escribe CSV/COPY y `lm_progress` en una sola transacción: datos y cursor se confirman juntos o se revierten juntos. La segunda fase usa claves `(news_id,company_id)` estables para las asignaciones aceptadas distintas y recalcula sus recuentos léxicos desde los originales, exigiendo que reproduzcan las puntuaciones guardadas. Se conservan el tratamiento de no puntuables, las probabilidades, el idioma y las reglas de etiquetas. La cancelación se consulta entre bloques; la base y la identidad parciales sobreviven a interrupciones. La publicación final solo se certifica con manifiesto completo.

La adopción mantiene el ID LM original `b4a6b0558659e56eb51defae590e50c65c2794cb428974c7ff3851dac0daa4db` y su código productor `1da106cd…`, porque no cambia la medición. La implementación de almacenamiento nueva se identifica separadamente con `storage_code_sha256=955f4647af74e554b4c5bd4b6f43f0bb519d473f27a188953d278fde94e4a49d`; el manifiesto parcial comprueba fuente, fingerprint, diccionario, código actual y origen. Se conserva el objetivo original de 12.315.931 titulares puntuables. FinBERT no se recalcula: el lanzador verifica su manifiesto completo, fuente, modelo, ID y huella de salida antes de reutilizarlo. Versiones anteriores de backend, frontend, lanzador y recursos quedan en `pruebas/T185/codigo/T196/`.

Pruebas: se observó primero fallar la regresión de recuperación con la implementación antigua; cuatro pruebas posteriores superadas cubren interrupción/reanudación en ambas fases, diccionario cambiado rechazado, adopción del ID antiguo sin duplicados, equivalencia exacta de tablas respecto de la función anterior, idempotencia final y rollback entre COPY y cursor. Suites `contratos` y `medicion` superadas y sintaxis compilada. Evidencias y guiones en `pruebas/T196/`, más `preservacion_T196.json` y `migracion_LM_T196.json` en T185. El control externo T195 terminó al detenerse el PID anterior; ahora el progreso es nativo por bloque confirmado y se publica en `ejecucion.json` y `lm_avance.json`. La fase de titulares cuenta 13.042.040 noticias (incluye las no puntuables) y después cambia a asignaciones; no es porcentaje global del estudio.

Reanudación observada en el SSD: PID 19380, `running/lm`, snapshot 2026-11-30T21:40:17.032762+00:00, avance `LM · titulares procesados · 10,334,870/13,042,040`. El resultado definitivo del estudio y su revisión siguen pendientes hasta comprobar los manifiestos finales. Continúan el seguimiento T194 cada tres horas y el encargo de resultados; sin apagado, commit ni push.

#### 15.26.67 Diagnóstico de interrupción por apagado (T197)

1 de diciembre de 2026. Diagnóstico de T185 tras observar ausencia del PID 19380 y estado obsoleto running/lm-t. Windows System, evento User32 1074 de las 03:22:54 Europe/Madrid, registra un apagado iniciado por C:\Windows\system32\wbem\wmiprvse.exe en nombre del usuario (código 0x80070015). EventLog 6006 confirma cierre a las 03:23:00; siguiente arranque del sistema a las 08:06:36. La última muestra del estudio es 03:22:47, etapa lm-t, con 18.433.441.792 bytes de RAM disponibles. La causa inmediata de la interrupción es el apagado del equipo; no se ha identificado la aplicación que lo solicitó mediante WMI. Las consultas elevadas a WMI-Activity/Operational y TaskScheduler/Operational no aportaron eventos en el intervalo consultado ni tareas actuales con las acciones de apagado buscadas; esto no acredita que nunca hubiera una orden programada.

Manifiestos observados complete: FinBERT (13.042.040 noticias, cinco titulares no puntuables), LM (12.315.931 titulares puntuados, 3.752.270 asignaciones puntuadas y cinco no puntuables), evaluación de mediciones y ambos paneles. Existen siete análisis de asociaciones con status complete y los tres horizontes: finbert-principal, finbert-recorte, finbert-hac, finbert-t, lm-principal, lm-recorte y lm-hac. Se recalculó SHA256 de cada una de sus siete matrices y todas coinciden con matrix_ref.sha256. Esto verifica los artefactos indicados; no constituye una nueva validación científica ni una auditoría integral de las bases DuckDB. El contador nativo de 3.752.275 asignaciones confirmadas incluye puntuables y no puntuables y no equivale al número de asignaciones LM puntuadas.

No se encontró salida lm-t, Ridge ni estudio/resultado.json. Quedan la sensibilidad lm-t, Ridge y el cierre/entrega final. No se relanza el proceso en esta intervención de diagnóstico. Se preservan las bases, configuraciones, resultados, logs y ejecucion.json originales; no se cambian código, método, datos ni decisiones científicas. El estado running del registro original es histórico y no acredita proceso vivo. Evidencia resumida en pruebas/T197/diagnostico.json. Sin commit, push ni apagado.

#### 15.26.68 Reanudación de lm-t, Ridge y cierre (T198)

1 de diciembre de 2026. Petición literal: «relanza el estudio para completarlo». Reanudación autorizada de T185 tras el apagado diagnosticado en T197. Se prepara el guion local pruebas/T185/reanudar_T198.py para continuar exclusivamente con la sensibilidad lm-t, Ridge y resultado.json, mediante las funciones científicas existentes. No cambia software/backend.py, las configuraciones metodológicas ni la población. FinBERT, LM, evaluación, paneles y los siete análisis terminados se reutilizan sin recalcularse.

Validación previa con uv run --offline --script reanudar_T198.py --validar superada: backend T196 SHA256 955f4647af74e554b4c5bd4b6f43f0bb519d473f27a188953d278fde94e4a49d; población congelada original ce10d486e004fc2a8ee89c34450292ccc4f0a3c47758df0b556d6aef9167f7b6; manifiestos de mediciones/evaluación/paneles complete; siete análisis con tres horizontes y matrices SHA256 correctas. La base científica actual reproduce la huella común 25b62e4547bef1e7f141250551b9a9c75e830673bf410d9908aa462eb785ca13 registrada por los siete análisis; se abre solo en lectura y se comprueban 13.042.040 noticias y ambos paneles. Esta huella actual corresponde a la base tras construir paneles y no se confunde con la huella anterior del manifiesto LM. La configuración t se exige igual a la principal salvo reference_distribution=t_clusters. No se repite inferencia ni puntuación de sentimiento.

Se preservan ejecucion.json y lm_avance.json previos en pruebas/T198 con sufijo .pre_T198 y todos los logs históricos. Nuevos logs: reanudacion_T198.log y reanudacion_T198_error.log. Inicio observado 2026-12-01T07:34:14.784401+00:00, PID Python 20992, estado running/lm-t. Lanzador uv PID 19044. Se mantienen presupuesto DuckDB de 6 GiB/dos hilos y guardas originales: cancelación bajo 1 GiB RAM o 8 GiB de disco libre, e inhibición de suspensión mediante SetThreadExecutionState. No se programa apagado ni se cambian tareas de Windows.

El guion vuelve a verificar huellas al arrancar y, al terminar, comprueba preservación de la base y de los catorce archivos de los siete análisis (informes/matrices), conserva bloqueos científicos explícitos y escribe estudio/resultado.json y pruebas/T198/resultado.json. La ejecución sigue pendiente de finalizar; no se certifica todavía lm-t, Ridge ni entrega. No se ejecutan suites de producción porque no se modifica código científico; se ejecutó el modo de validación operacional completo. Sin commit ni push.

#### 15.26.69 Cierre T198 y consolidación de resultados (T199)

1 de diciembre de 2026. Cierre técnico observado en T198: status complete, stage finalizado, updated_at 2026-12-01T08:12:01.492805+00:00 (09:12:01 Madrid), blocked vacío. Las ocho asociaciones (dos métodos por cuatro ajustes), sus 24 contrastes y Ridge están complete. Se extraen y consolidan los artefactos existentes, sin repetir inferencia, ajustar modelos nuevos ni cambiar decisiones científicas.

Se recalculan SHA256 de 38 fuentes, incluidas las ocho matrices y la base científica final (25b62e4547bef1e7f141250551b9a9c75e830673bf410d9908aa462eb785ca13). Se verifica equivalencia exacta de las 24 filas del CSV de asociaciones respecto de sus JSON, usando coefficient_names para localizar pendientes e interceptos. Los documentos se generan desde una misma estructura de contenido; Word tiene 14 páginas, 13 tablas y 38 enlaces nativos a fuentes. Se renderiza mediante Microsoft Word en segundo plano, exportación PDF y pypdfium2; las 14 páginas se inspeccionan visualmente y se corrigen encabezados, alineación y saltos de página. No se modifican las bases ni los resultados originales.

Entrega en ambas copias del proyecto: RESULTADOS_TFM.md, RESULTADOS_TFM.docx y anexos RESULTADOS_TFM_FUENTES.csv, RESULTADOS_TFM_ASOCIACIONES.csv y RESULTADOS_TFM_DATOS.json. El informe enlaza los originales y reúne resultados, configuraciones, diagnósticos, población, flujo reproducible y cronología. El original FNSPID se cita por la huella histórica de datos/procedencia.json, sin afirmar una nueva verificación del fichero completo. La automatización de seguimiento encontrada ya figura PAUSED; no se crea ni modifica una automatización.

Límites técnicos y de interpretación preservados: la evaluación registra 726.109 titulares LM como unscored_eligible_titles y unexplained_eligible_titles (5,57 % del corpus); no se recodifican como neutrales ni se da su causa por resuelta. La cobertura de noticias es unknown en las 125.800 filas de cada panel; no hay referencia humana para precisión/F1 ni contraste de significación de la mejora predictiva. El cierre computacional no equivale a validación científica exhaustiva. La reconciliación de LM, revisión humana independiente e interpretación/autoría académica siguen pendientes. Sin apagado, commit ni push.

#### 15.26.70 Entrega técnica y evidencias para GitHub (T200)

1 de diciembre de 2026. A petición expresa del usuario se prepara la publicación en el repositorio existente hugoonaindia/TFM del diario de IA, maestro, especificaciones, software utilizado y resultados, con una limpieza selectiva. El usuario excluye después la versión redactada del TFE: «no, la version redactada no». No se publica ningún borrador de redacción. Los dos duplicados de la raíz se eliminan tras verificar igualdad exacta con las copias de Documentacion_teorica, conservadas localmente y excluidas de Git. Se eliminan tmp, la caché Ruff y el bytecode de software; las bases, datos, modelos y pruebas locales se conservan. Inventario en evidencias/LIMPIEZA_T200.json.

El backend de D: coincide byte a byte con el del SSD y con code_sha256 de los resultados T196–T199: 955f4647af74e554b4c5bd4b6f43f0bb519d473f27a188953d278fde94e4a49d. No se modifica la lógica científica ni se recalculan modelos. Git conserva los bytes exactos del código y de las evidencias sin normalizar sus finales de línea. Se verifican nuevamente las 37 fuentes publicables del inventario T199; los ficheros grandes se comprimen en gzip sin pérdida y las matrices idénticas se deduplican por SHA256. La base S38, de 25.012.482.048 bytes, queda local; T200 verifica existencia y tamaño y conserva la SHA256 calculada en T199, sin afirmar una nueva lectura integral. El manifiesto portable relaciona las 38 fuentes con sus rutas de publicación y las rutas históricas originales.

Se incorporan los ocho informes de asociaciones, las cuatro matrices únicas que respaldan los ocho análisis, Ridge, configuraciones, población y revisión T177, precios congelados, expedientes y verificaciones compactas, procedencia de datos, catálogo y los lanzadores con sus auxiliares exactos. El archivo completo de originales, corpus, bases y modelos sigue siendo necesario para repetir desde adquisición e inferencia; el repositorio no se presenta como reproducción autosuficiente de esas etapas. Los lanzadores históricos requieren restaurar su árbol e insumos y no se ejecutan directamente sobre el archivo publicado. Las 24 filas del CSV y los resultados existentes se conservan.

README.md orienta la entrega. El Markdown de resultados usa enlaces relativos a las fuentes publicadas; los originales Markdown/CSV y la verificación T199 se archivan como evidencia, y el Word conserva sus bytes y enlaces locales históricos. Contratos y medicion superados mediante uv --offline con el entorno local; el primer intento de contratos quedó limitado por permisos de caché en sandbox y se repitió correctamente fuera de él. El conector GitHub devolvió 404; Git con el remoto configurado sí consulta main, que coincide con db4b83b10da9d636ca906b31be578eee0eedddbe. La publicación se hará por avance normal, sin forzar ni reescribir el historial. Persisten los límites de LM, cobertura desconocida y revisión humana descritos en T199.

#### 15.26.71 Consolidación local en D:\proyectos\TFM (T201)

1 de diciembre de 2026. Petición del usuario: «mueve la carpeta local a d: proyectos». Se consolida el proyecto activo en D:\proyectos\TFM integrando los archivos de C:\Users\hugoo\Desktop\TFM. La raíz de D: conserva el repositorio publicado en fe748d1a1257c1c726394f581c5400d23d08ce7b. No había procesos del estudio activos en la comprobación previa; los procesos Python y llama.cpp observados pertenecían a otros servicios.

Se verifican 6843 archivos del origen mediante SHA256; se copian 69 archivos nuevos/actualizados y se preservan 16 variantes en pruebas/T201. Para los archivos versionados prevalece la entrega publicada T200 de D:, conservando las variantes del origen aparte; para los productos locales actualizados se copia la versión del SSD y se conserva la variante previa de D:. El repositorio anterior del SSD y sus herramientas locales se archivan en un ZIP comprobado por CRC. El inventario por archivo y su SHA256 están en pruebas/T201/archivos_verificados.jsonl; estado y controles en pruebas/T201/avance.json.

Solo después de la copia y verificación se retira la carpeta física del Escritorio. Se deja una unión de directorio de compatibilidad desde la ruta histórica C:\Users\hugoo\Desktop\TFM hacia D:\proyectos\TFM: los datos residen en D: y los enlaces absolutos históricos de Word/manifiestos siguen resolviéndose. No se cambian los bytes de las bases, matrices ni código científico, no se recalculan modelos y no se modifica GitHub. Cachés, temporales y el duplicado de borrador de la raíz del origen se omiten conforme a la limpieza T200. Los datos, modelos, resultados y pruebas técnicas quedan conservados. T201 registra un traslado local, no una nueva validación científica ni una solución de las limitaciones T199.

Incidencias operativas resueltas: Windows bloqueó momentáneamente la sustitución del registro de avance tras 730 archivos; se añadieron reintentos y se reanudó desde el inventario SHA256 ya confirmado. El control previo de retirada detectó una interpretación regional errónea de la fecha de inicio en PowerShell; se corrigió la conversión y se repitió satisfactoriamente antes de retirar ningún archivo. La comprobación final descarta archivos nuevos, cambios de tamaño o escrituras posteriores al inicio en el origen.

## Biblioteca local de artículos

Se han descargado ocho textos de las referencias recomendadas en `Documentacion_teorica/Bibliografia/`. `Documentacion_teorica/Bibliografia/LEEME.md` identifica las fuentes y las versiones de trabajo; `Documentacion_teorica/Bibliografia/manifest.json` contiene tamaños, páginas y huellas SHA256. Algunos manuscritos son anteriores al artículo publicado. Son documentos de lectura, no datos empíricos del estudio. Esta gestión bibliográfica no se añade al diario técnico, conforme al alcance solicitado.


Actualización bibliográfica · 9 de noviembre de 2026: se incorporan las referencias de Tetlock (2011), Bask, Forsberg y Östling (2024), y Loughran y McDonald (2020). Los dos primeros PDF están descargados en `Documentacion_teorica/Bibliografia/`; el tercero queda enlazado y pendiente de descarga por bloqueo HTTP 403 del editor. La biblioteca contiene ahora diez PDF y una referencia adicional sin PDF. Fuentes y estados en `Documentacion_teorica/Bibliografia/LEEME.md` y `manifest.json`. Las dos nuevas descargas se han comprobado por firma PDF, tamaño y SHA256; lectura y revisión visual pendientes. No cambia la especificación técnica ni se genera entrada en el diario técnico por esta gestión bibliográfica.


9 de noviembre de 2026: incorporado el catálogo de los 31 enlaces visibles en Related Research Data de Heston y Sinha, en `Documentacion_teorica/Bibliografia/Heston_Sinha_Related_Research_Data.md` y `.json`. Son publicaciones enlazadas por Scholix/OpenAIRE; no se han identificado como datasets. Cinco cuentan con copias locales relacionadas y 26 quedan pendientes de PDF. No modifica datos ni método del estudio.

## 16 Anexos técnicos consolidados (T144–T182)

Nota de organización (T190, 29 de noviembre de 2026). Esta sección incorpora íntegramente los veintidós informes técnicos que antes circulaban como archivos sueltos en la raíz de `TFM/` y que se han eliminado tras su consolidación. Cada anexo conserva el texto original, con los encabezados desplazados dos niveles para encajar en el maestro. Los prompts disponibles, herramientas, versiones y decisiones humanas de estas intervenciones se registran en `DIARIO_IA.md`, entradas T144–T182. Las citas a los antiguos nombres de archivo en secciones anteriores del maestro y en otros documentos ya apuntan a estos anexos.

### 16.0 Correspondencia de archivos consolidados

| Archivo anterior | Anexo | Entrada del diario |
|---|---|---|
| `PROPUESTA_METODOLOGICA_T144.md` | [16.1 · Propuesta metodológica y de adquisición (T144)](DOCUMENTO_MAESTRO.md#informe-T144) | T144 |
| `REVISION_E2E_T145.md` | [16.2 · Revisión integral e2e (T145)](DOCUMENTO_MAESTRO.md#informe-T145) | T145 |
| `REVISION_MULTIAGENTE_T147.md` | [16.3 · Revisión multiagente de código y lógica (T147)](DOCUMENTO_MAESTRO.md#informe-T147) | T147 |
| `REVISION_SUPERREVISION_T148.md` | [16.4 · Superrevisión: tres pasadas y seis lentes (T148)](DOCUMENTO_MAESTRO.md#informe-T148) | T148 |
| `REVISION_SUPERREVISION_T151.md` | [16.5 · Superrevisión: tres pasadas y seis lentes (T151)](DOCUMENTO_MAESTRO.md#informe-T151) | T151 |
| `REVISION_SUPERREVISION_T152.md` | [16.6 · Superrevisión: tres pasadas y seis lentes (T152)](DOCUMENTO_MAESTRO.md#informe-T152) | T152 |
| `REVISION_ECC_T158.md` | [16.7 · Revisión integral con ECC (T158)](DOCUMENTO_MAESTRO.md#informe-T158) | T158 |
| `REVISION_D10_T161.md` | [16.8 · Revisión del TFM y de la covarianza D10 (T161)](DOCUMENTO_MAESTRO.md#informe-T161) | T161 |
| `REVISION_SUPERREVISION_T162.md` | [16.9 · Superrevisión con correcciones técnicas (T162)](DOCUMENTO_MAESTRO.md#informe-T162) | T162 |
| `REVISION_D10_T163.md` | [16.10 · Sensibilidad de la covarianza D10 y regla de inferencia (T163)](DOCUMENTO_MAESTRO.md#informe-T163) | T163 |
| `REVISION_METODOLOGICA_T164.md` | [16.11 · Revisión metodológica de la regla D10 (T164)](DOCUMENTO_MAESTRO.md#informe-T164) | T164 |
| `REVISION_T165_HAC_Y_CRITICOS.md` | [16.12 · Cierre de los dos hallazgos pendientes de T164 (T165)](DOCUMENTO_MAESTRO.md#informe-T165) | T165 |
| `REVISION_SUPERPOWERS_T166.md` | [16.13 · Revisión técnica con Superpowers (T166)](DOCUMENTO_MAESTRO.md#informe-T166) | T166 |
| `REVISION_INTEGRAL_T174.md` | [16.14 · Revisión del proyecto, lógica, matemáticas y respaldo documental (T174)](DOCUMENTO_MAESTRO.md#informe-T174) | T174 |
| `RESUMEN_ESTADO_T175.md` | [16.15 · Resumen de estado del proyecto (T175)](DOCUMENTO_MAESTRO.md#informe-T175) | T175 |
| `GUIA_EXPEDIENTES_T176.md` | [16.16 · Guía de expedientes históricos para el cierre de la población (T176)](DOCUMENTO_MAESTRO.md#informe-T176) | T176 |
| `RESOLUCION_CANDIDATAS_T177.md` | [16.17 · Resolución de candidatas y cierre de población (T177)](DOCUMENTO_MAESTRO.md#informe-T177) | T177 |
| `VALIDACION_RECORRIDO_T178.md` | [16.18 · Validación del recorrido científico (T178)](DOCUMENTO_MAESTRO.md#informe-T178) | T178 |
| `PREPARACION_CUDA_T179.md` | [16.19 · Preparación de CUDA (T179)](DOCUMENTO_MAESTRO.md#informe-T179) | T179 |
| `INICIO_ESTUDIO_T180.md` | [16.20 · Comprobación de RAM e inicio del estudio (T180)](DOCUMENTO_MAESTRO.md#informe-T180) | T180 |
| `CORRECCION_NO_PUNTUABLES_T181.md` | [16.21 · Titulares sin tokens: identificación y tratamiento (T181)](DOCUMENTO_MAESTRO.md#informe-T181) | T181 |
| `SEGUIMIENTO_ROBUSTO_T182.md` | [16.22 · Seguimiento robusto en Windows (T182)](DOCUMENTO_MAESTRO.md#informe-T182) | T182 |

<a id="informe-T144"></a>
### 16.1 Propuesta metodológica y de adquisición (T144)

### Propuesta metodológica y de adquisición · T144

**Estado vigente desde el 22 de noviembre de 2026.** El usuario aprobó esta propuesta y el piloto gratuito en T154. El maestro 15.26.23 recoge la decisión y los resultados del piloto. El resto conserva el texto de la propuesta inicial.

19 de noviembre de 2026. **Pendiente de aprobación del usuario.** Este documento responde a la petición de preparar una propuesta; no registra sus opciones como decisiones aceptadas ni autoriza compras. El maestro sigue siendo la fuente principal. Las configuraciones de ejemplo mantienen `confirmed: false`.

#### Qué se propone estudiar

Una asociación retrospectiva entre sentimiento de titulares financieros y rendimientos posteriores. FinBERT será el método principal, elegido antes de observar resultados; Loughran–McDonald será una comprobación de robustez con su escala propia. No se interpretarán asociaciones como causalidad ni el ejercicio Ridge como una estrategia históricamente ejecutable: las versiones actuales de ambos recursos pueden contener información lingüística posterior al periodo estudiado.

La muestra de 20.000 noticias existente sirve para verificar ingeniería. Sus fechas observadas abarcan abril de 2009 a junio de 2020; son registros iniciales del archivo, no una muestra representativa. No se usarán sus resultados para escoger la metodología.

#### D04/D06: población, precios y calendario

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

#### D07/D08: medición, agregación y cobertura

- FinBERT: checkpoint `ProsusAI/finbert`, revisión local identificada `0bc2ac10dda6929bcb1f77ccc43c7ec5c424f031`, comprobando pesos y tokenizador antes de su ejecución. Titulares, máximo 512 tokens, truncamiento registrado y una puntuación por texto realmente procesado; proyección posterior a vínculos aceptados. Esa proyección no equivale a sentimiento específico de cada empresa cuando un titular menciona varias.
- Loughran–McDonald: versión oficial **1993–2025**, publicada en marzo de 2026, con archivo y SHA256 congelados. Baseline léxico sin negación, stemming ni selección de palabras mediante precios. Los años negativos de las columnas de categoría significan que el término fue retirado: solo valores **mayores que cero** activan una categoría.
- Agregación principal: **media por titular**, con el mismo conjunto de noticias y denominador para positiva y negativa. Una noticia canónica contribuye una sola vez por empresa–sesión. Conservar el mapa de pertenencia y el número de noticias. La razón agrupada de términos queda disponible como sensibilidad declarada, sin escogerla por significación.
- Población analítica principal: **sesiones con noticias observadas y puntuables**, no una afirmación de cobertura de todas las noticias existentes. Conservar `coverage_status=unknown` cuando no exista evidencia independiente de completitud, y admitir esas observaciones solo bajo la política explícita `observed_news_only`.
- Las sesiones vacías de cobertura desconocida quedan con indicadores `NULL`, no sentimiento cero. `no_news` y ceros de exposición solo se permiten con evidencia de cobertura completa. Los fallos de puntuación y la asignación temporal pendiente se distinguen de ausencia de noticias.
- Sin etiquetas independientes, macro F1 y precisión predictiva permanecerán **no medidas**. El acuerdo entre métodos no las sustituye. La referencia humana sigue siendo opcional conforme a T136/T143.

#### D10: asociación y contraste

Modelo propuesto por horizonte:

`retorno = efecto de empresa + beta_pos·P + beta_neg·N + gamma·n_noticias + error`

Se proponen efectos de empresa, control explícito por número de noticias y covarianza **agrupada en empresa y sesión de entrada**, con corrección de muestras finitas. Es una asociación condicionada a esas variables: la covarianza modifica la incertidumbre, no elimina factores omitidos de mercado, sector u otros.

- Exigir al menos **30 empresas y 30 fechas** efectivas para la aproximación normal agrupada. Es un umbral operativo propuesto, no garantía de validez o potencia. Si no se cumple, publicar descriptivos y mantener bloqueada la inferencia principal.
- Usar las mismas claves entre los tres horizontes al compararlos. Informar cobertura y exclusiones; no comparar coeficientes de muestras diferentes sin indicarlo.
- Incrementos propuestos: **un punto porcentual** en cada indicador nativo, `delta_pos = delta_neg = 0,01`. El contraste es `A = 0,01·beta_pos + 0,01·beta_neg`, con varianza **`c'Vc` completa**, incluida la covarianza cruzada. Informar soporte observado y extrapolación; no afirmar que toda combinación simultánea de incrementos sea factible dentro del simplex.
- Contraste bilateral de `A=0`, nivel familiar 5 %, con **Bonferroni sobre los tres horizontes del método principal**. Signo negativo con los signos de coeficientes esperados puede apoyar predominio negativo; no cambiar a una prueba unilateral después de ver resultados. El método léxico se informa como robustez, sin seleccionar el ganador por p-valor.
- No comparar directamente magnitudes entre probabilidades FinBERT y frecuencias léxicas. Diseños sin rango, covarianzas no válidas, muestras insuficientes, panel manipulado o decisiones sin confirmar quedan bloqueados.
- Para veinte sesiones persiste la posibilidad de dependencia entre empresas y ventanas vecinas que la agrupación estándar no describa completamente. Los contrastes de ese horizonte se presentarán con esa limitación; no se certifica de antemano una inferencia válida por elegir una biblioteca o superar un umbral de grupos.

#### D11: Ridge opcional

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

#### Adquisición propuesta

| Recurso | Fuente propuesta y comprobación | Alternativa / límite |
|---|---|---|
| LM 1993–2025 | [Notre Dame SRAF, fuente oficial](https://sraf.nd.edu/loughranmcdonald-master-dictionary/). Declara uso académico gratuito; enlaza CSV y documentación. Descargar original, guardar versión, tamaño, SHA256 y procedencia. | Se consultó la página; el CSV **no se ha descargado** en T144. Un intento de abrir su enlace mediante el servicio de búsqueda devolvió 503. |
| OHLC, cierre ajustado, splits/dividendos | [Documentación de yfinance](https://ranaroussi.github.io/yfinance/reference/yfinance.price_history.html) y [ajustes de precios](https://ranaroussi.github.io/yfinance/advanced/price_adjustment.html). Proponer Yahoo mediante una versión fijada de yfinance, conservando bruto y transformación explícita. Probar primero tres símbolos históricamente identificados y SPY. | Acceso, disponibilidad histórica, símbolos retirados y condiciones de uso deben verificarse en ese piloto; no se garantiza cobertura ni se ha descargado nada. [El proyecto explica las condiciones de uso de los datos](https://github.com/ranaroussi/yfinance). |
| Alternativa de precios | [API oficial Alpha Vantage](https://www.alphavantage.co/documentation/), `TIME_SERIES_DAILY_ADJUSTED`, con cierre ajustado y eventos corporativos. | El endpoint figura como **Premium**. No contratar ni pagar sin petición expresa; no se propone como descarga gratuita garantizada. |
| Benchmark | SPY, del mismo proveedor/revisión de los precios de acciones, con ventanas y ajustes idénticos. | Su uso inicial es descriptivo; no se añade silenciosamente a la matriz de predicción. |

No recomiendo mezclar proveedores para cubrir huecos sin una política previa de reconciliación. Cada original y cada derivado tendrá manifiesto; una descarga no acredita por sí sola exactitud ni compatibilidad histórica.

#### Qué significa aprobar esta propuesta

Autorizar estas reglas y el piloto gratuito de adquisición, sin compras. Después se materializarán la población y los identificadores reales, se auditarán cobertura/precios y se congelarán configuraciones antes de resultados. Si el piloto no cumple los criterios, se informará del bloqueo y se propondrá una alternativa; no se rebajarán umbrales ni se cambiará la metodología para obtener significación.

P12 no se considerará terminado hasta que la matriz V01–V58 esté acreditada o sus conflictos de contrato se resuelvan expresamente, y exista un recorrido real completo reproducible. La propuesta no convierte sus pendientes actuales en pruebas superadas.

<a id="informe-T145"></a>
### 16.2 Revisión integral e2e (T145)

### Revisión integral e2e · T145

19 de noviembre de 2026. Revisión de backend y frontend con tres revisores por responsabilidades, reproducción sintética y correcciones. No certifica ausencia de errores ni equivale a ejecutar el estudio real. La propuesta T144 sigue sin aprobar.

| Hallazgo corregido | Comprobación |
|---|---|
| VOLUME_SPIKE se trataba como fecha inválida y excluía noticias con timestamp válido | Dos titulares válidos conservados con marca de volumen; regresión falla antes y pasa después |
| Importación de sesiones borraba el mapeo antes de validar y aceptaba claves ajenas | Rollback tras más de 1.000 inserciones y ante cancelación; noticia/empresa aceptada verificadas |
| Consulta/exportación no permitía elegir entre LM y FinBERT | Selector en interfaz y measurement_id explícito en exportación |
| Exportación léxica perdía registros no puntuados o fallaba por recuentos | CSV conserva status/reason y valores vacíos para fallos; no se convierten en neutral |
| Qwen anulaba anotación de origen al abstenerse o fallar | 24 casos sintéticos conservan source_ticker; contadores no atribuyen respaldo al modelo |
| Cancelar Qwen seguía ejecutando la cola | Con un worker, se cancela después de una de 24 consultas sintéticas; trabajos pendientes no infieren |
| Publicación devolvía la ruta de otra revisión activada concurrentemente | Carrera reproducida: cada llamada devuelve y verifica su propio destino |
| Cobertura acreditaba el hash de un CSV cambiado después de leerlo | SHA previo y comprobación antes de commit; rollback preserva evidencia anterior |
| Noticia fuera del periodo podía convertir todo el panel en temporal_gap | Periodo delimitado por disponibilidad y calendario; noticia de 2021 no invalida enero de 2020 |
| Borrar aggregate_membership no invalidaba el panel | Pertenencia incluida en snapshot; manipulación bloqueada |
| Doble clic en paginación descartaba la consulta válida; diccionario ocultaba ruta e identificador | Regresiones headless de callbacks y navegación |

#### Validación final

- 12 suites y tres grupos adicionales de aceptación superados fuera del sandbox: datos, auditoría, tratamientos, DuckDB, limpieza, medición, ciencia, Ridge, publicación, nuevas regresiones e2e e integración.
- Compilación de los dos archivos, Ruff E9/F63/F7/F82/F841/B023 y frontend --verificar-ui correctos. Persiste aviso de fuente gráfica CustomTkinter.
- Pruebas con Python 3.14.7 y dependencias del entorno uv ya disponible. Modelos de prueba diminutos y Qwen simulado; sin inferencia real ni descargas.
- Informe final: `pruebas/T145/entrega/aceptacion_V01_V58.json` y `.md`, ligado al SHA256 del código. 48 aprobados/58, diez parciales; no se declara aceptación completa.

#### Pendientes materiales

- V10/V23/V24/V33/V37/V41/V42/V50/V52/V58 siguen parciales; incluyen contratos de procedencia/exclusión, reuso, interfaz visual y tiempo local.
- La importación de sesiones verifica claves y atomicidad, pero todavía no recalcula la primera apertura posterior de cada fila de un CSV manual. Debe usarse el producto del asignador; no se acredita una validación semántica completa de CSV editados.
- Cancelar la cola no interrumpe de inmediato una petición Qwen que ya está en transporte. La prueba no acredita un tope duro de tiempo real ni una recuperación con servidor físico.
- La revisión de interfaz fue automatizada y sin ventana interactiva; no hay revisión visual actual.
- El recorrido científico real permanece pendiente de aprobar metodología y adquirir/auditar LM, precios y benchmark. No se ejecutó ni activó ninguna revisión operativa real.

Se conservaron los cambios previos y la arquitectura de dos archivos; no se hicieron commits.

<a id="informe-T147"></a>
### 16.3 Revisión multiagente de código y lógica (T147)

### Revisión multiagente de código y lógica · T147

19 de noviembre de 2026. Petición: «usa varios agentes para revisar el codigo y la logica». Tres revisores con contextos independientes (datos/trazabilidad, lógica científica y UI/CLI), más coordinación e integración. Lectura inicial sin modificaciones; después se asignaron correcciones en ámbitos separados y se verificaron conjuntamente. Base Git b93ff28. La propuesta metodológica T144 continúa sin aprobar.

| Hallazgo confirmado y corregido | Evidencia sintética |
|---|---|
| El ticker de origen todavía se perdía con empresa multiclase, más de 16 candidatas o titular largo; contadores incompletos | Casos AAA/AAB, 17 candidatas, titular largo y ausencia de ticker; respaldo histórico único y contadores completos |
| Una adjudicación posterior podía habilitar un informe de referencia obsoleto | Evaluación inicialmente concordante, nueva adjudicación que cambia accuracy de 1 a 0 en el fixture; el gate antiguo aceptaba, ahora E_REVISION_STALE |
| Integridad aceptaba recuentos LM incompatibles con sus frecuencias; pooled_tokens podía cambiar | Proyección .5 con dos positivos/dos tokens: diagnóstico y construcción del panel bloquean; cotejo adicional de token_count y truncamiento |
| Objetivos largos exigían apertura de sesión veinte, innecesaria en sus fórmulas; r20 dependía indebidamente de C_s | Siete casos CSV de precios ausentes/ajustes; r1 usa O_s/C_s, r20 O_s/C_fin y tramo C_s/C_fin independientemente |
| Abrir otra auditoría conservaba detalle/callbacks anteriores y podía dejar controles deshabilitados | Regresiones headless: se cierra y reinicia el detalle, cambia token de generación y se refrescan controles |
| Presentación confundía frecuencias LM con probabilidades y fallaba con NULL heredados | Frecuencias/otros términos separados de probabilidades; ejemplos sin puntuación visibles como tales |

#### Comprobaciones

- Nuevas regresiones en suite e2e y callbacks, con fallos previos reproducidos y resultados verdes tras las correcciones. Las reproducciones y las cifras anteriores son sintéticas, no resultados del estudio.
- 12 suites y tres grupos adicionales de aceptación superados en ejecución final fuera del sandbox. Compilación, Ruff E9/F63/F7/F82/F841/B023 y frontend --verificar-ui correctos. Aviso gráfico de fuente CustomTkinter conocido.
- Informe final ligado al código en pruebas/T147/entrega/aceptacion_V01_V58.json y .md: 48 aprobados, 10 parciales, cero casos sin prueba asignada. No son 58 casos aprobados.
- Durante trabajo paralelo, una ejecución intermedia detectó E_PLAN_STALE porque el archivo de código cambió mientras se simulaba; se repitió con código estable y pasó. Esa guarda no se desactivó.

#### Límites

Siguen abiertos los casos parciales V10/V23/V24/V33/V37/V41/V42/V50/V52/V58 y los límites T145 (validación semántica completa de CSV manuales de sesiones, transporte Qwen ya activo y revisión visual interactiva). El recorrido real necesita metodología aprobada, LM y precios auditados. No se ejecutaron inferencias reales ni descargas ni publicaciones operativas. No se certifica ausencia de otros defectos, ni se cambian políticas científicas para hacer pasar casos.

Los cambios de esta revisión están guardados localmente, sin nuevo commit ni push.

<a id="informe-T148"></a>
### 16.4 Superrevisión: tres pasadas y seis lentes (T148)

### Superrevisión T148 · tres pasadas y seis lentes

Fecha: 20 de noviembre de 2026. Petición: «puedes revisar el codigo con @superrevision».
Alcance: revisión del código y la trazabilidad vigente (T147), sin ejecutar el estudio real ni mutar la revisión DuckDB publicada. Arquitectura respetada: solo `software/backend.py` y `software/frontend.py`, dependencias inline PEP 723. No se hicieron commits, pushes, descargas ni publicaciones operativas.

#### Línea base

- HEAD `b93ff28`; trabajo T123–T147 pendiente de versionar.
- `py_compile`, 12 suites internas, `frontend.py --verificar-ui` y Ruff `E9,F63,F7,F82,F841,B023`: verdes.
- JSON `0.1.111`/T147 y huella de sección 15 `56d9ea78…`: coherentes.

#### Pasada 1 · revisión profunda y fixes

Tres revisiones independientes de solo lectura: corrección científica de backend, interfaz/integración y suites/documentación. Se verificó cada hallazgo antes de aceptarlo.

| ID | Sev. | Lente | Ubicación | Evidencia | Impacto | Fix | Estado |
|---|---|---|---|---|---|---|---|
| REV-1-001 | 🔴 | Corrección / Tests | `backend.py:5949`, `6007-6016` | V39 se registraba `passed` de forma incondicional en el verificador de calendario; no dependía de `ciencia`. | Acreditación falsa de un caso de aceptación científica. | Eliminado el valor fijo; V39 se mapea a la suite `ciencia` con detalle propio. | Cerrado |
| REV-1-002 | ⚠ | Corrección | `backend.py:1368-1406` | El progress handler de SQLite aborta con `OperationalError: interrupted`; el código no llamaba a `check_cancelled`. | Cancelación informada como fallo de base, con semántica de salida incorrecta. | `try/except sqlite3.OperationalError` + `check_cancelled` + `finally: set_progress_handler(None, 0)`. | Cerrado |
| REV-1-003 | ⚠ | Corrección | `frontend.py:281`, `298-314`, `895-915` | «Revisar impacto» no se guardaba ni se regulaba; `open_impact()` simulaba sin auditoría y `reset_impact()` borraba el estado antes de fallar. | `AttributeError` y botones deshabilitados sin cause visible. | Botón `review_impact`, guarda temprana y borrado de estado solo en caminos de éxito. | Cerrado |
| REV-1-004 | ⚠ | Calidad / Corrección | `frontend.py:1319-1329` | `choose_measurement()` hacía E/S de DuckDB fuera de `start()`/`poll()` y sin manejo centralizado. | Excepción sin registro ni estado en la interfaz. | `try/except` con `status`, `log_operation` y `messagebox`; se conserva la lectura pequeña y de solo lectura en el hilo de UI. | Cerrado y justificado |
| REV-1-005 | ⚠ | Calidad | `frontend.py:983-1335` | Rutas de diálogo sin `is_file()`, sin `parent=self` y con `initialdir=RUNS` para bases publicadas. | Fallos tardíos y navegación manual hasta `output/bases/<revision>/`. | Helper `existing_file()` con validación, `parent` y `initial_db_dir()`; `asksaveasfilename` también con `parent`. | Cerrado |
| REV-1-006 | ⚠ | Tests / Corrección | `backend.py:914`, `1050-1087` | Reintento Qwen sin caso «primer fallo, segundo éxito»; construcción de `item` duplicada; reescritura truncada del fichero temporal. | Riesgo de doble conteo o fichero corrupto al reintentar. | Helper `proponer_item`, reemplazo atómico con `NamedTemporaryFile.replace` y regresión de primer fallo/segundo éxito. | Cerrado |
| REV-1-007 | ⚠ | Tests | `frontend.py:1476-1580` | `verificar_interfaz()` no cubría `refresh_controls`, guarda de impacto, error de `poll` ni `choose_measurement`. | Red de seguridad parcial. | Regresiones headless para esos caminos. | Cerrado |
| REV-1-008 | 🟢 | Corrección | `backend.py:1923` | Dos cargas iniciales dejaban dos filas `active` en el registro; el puntero sí era único. | Deriva de metadatos; sin impacto en ejecución. | Democión de la revisión anterior a `retained` en la misma transacción y aserción en la prueba de carga doble. | Cerrado |
| REV-1-009 | 🟢 | Calidad | `frontend.py:1025` | `run_panel`/`run_analysis`/`run_ridge` pedían un `measurement_id` libre frente al selector real. | ID inexistente o de otro sistema. | Uso de `choose_measurement(path)`. | Cerrado |
| REV-1-010 | 🟢 | Documentación | `backend.py:389-435`; maestro 15 T043 | Escala orientativa `IMPACT_LEVELS`/`clasificar_impacto` no se expone en el informe de impacto. | Deuda respecto a un estado histórico del maestro. | No se amplía el alcance: es estado T043, no criterio de aceptación vigente. | Justificado |
| REV-1-011 | 🟢 | Calidad | `frontend.py:334-338` | `known_records()` declara dos CSV como «Archivo completo», dejando inalcanzable la rama de muestra. | Código muerto y semántica confusa. | No se retira: ambos registros se auditan completos y no hay tercera muestra conocida. | Justificado |

#### Pasada 2 · re-revisión y residuales

Re-revisión de solo lectura sobre el diff con lentes de Corrección, Arquitectura/Calidad y Tests. Los hallazgos de la Pasada 1 se volvieron a comprobar en su ubicación final; no aparecieron defectos de corrección de datos. Se mantuvieron dos deudas menores justificadas (REV-1-010 y REV-1-011).

| ID | Sev. | Lente | Ubicación | Evidencia | Impacto | Fix | Estado |
|---|---|---|---|---|---|---|---|
| REV-2-001 | ⚠ | Corrección / Tests | `frontend.py:970-979`, `1532-1548` | Tras `preparar_datos` con éxito, `prepared()` limpiaba y mostraba el resultado, pero `show_load()` no refrescaba controles y `poll()` los refresca antes del callback `done`. La prueba capturaba solo la etiqueta de `start`, no el callback. | Botones `load_base`/`prepare_base` visualmente activos aunque sus guards los conviertieran en no-ops; ruta sin cobertura. | `self.refresh_controls()` al final de `prepared()` y regresión que invoca el `done` capturado y afirma `reset → load → refresh`. | Cerrado |

#### Pasada 3 · verificación final

- `py_compile` sobre ambos archivos: correcto.
- Doce suites: `contratos`, `fuente`, `auditoria`, `tratamientos`, `duckdb`, `limpieza`, `medicion`, `ciencia`, `ridge`, `publicacion`, `e2e`, `integracion`: verdes.
- Tres grupos de aceptación (`_verificar_aceptacion_datos`, `_verificar_aceptacion_tratamientos`, `_verificar_calendario_aceptacion`): verdes.
- `frontend.py --verificar-ui`: verde, incluidas las nuevas regresiones de impacto, error de `poll` y mediciones.
- Ruff `E9,F63,F7,F82,F841,B023`: limpio.
- Aceptación: 48/58 acreditados, 10 parciales, `status=incomplete` por diseño. V39 `passed` depende de que `ciencia` esté `passed`.
- JSON estricto sin claves duplicadas; versión `0.1.112`, intervención T148; huella de sección 15 recalculada y coherente.
- `git diff --check`: sin errores de contenido (solo aviso LF/CRLF del entorno). `software/` contiene únicamente los dos archivos de código.

#### Puntuación por lente

| Lente | Puntuación |
|---|---:|
| Arquitectura | 8.8 |
| Calidad de código | 8.6 |
| Corrección | 9.2 |
| Tests | 8.7 |
| DevOps | 8.2 |
| Documentación | 8.8 |
| **Promedio** | **8.7** |

Criterio de aprobación: promedio ≥ 8.0, cero hallazgos 🔴 abiertos, todos los ⚠ cerrados o justificados, suites y comprobaciones en verde.

#### Límites explícitos

No se certifica el recorrido científico real ni se elevan los diez parciales a aprobados. La propuesta metodológica T144 continúa sin aprobar; faltan LM real, precios/benchmark auditables, pesos FinBERT y segundo evaluador. Persisten el CSV manual de sesiones, las limitaciones del transporte Qwen y la revisión visual interactiva. No se declara completo el software ni se certifica ausencia de otros errores.

<a id="informe-T151"></a>
### 16.5 Superrevisión: tres pasadas y seis lentes (T151)

### Superrevisión T151 · tres pasadas y seis lentes

Fecha: 21 de noviembre de 2026. Petición: «@superrevision» y continuación «sigue».
Alcance: revisión del estado vigente (diff de T150 sin commit sobre `main` HEAD `08a8752`), sin ejecutar el estudio real ni mutar la revisión DuckDB publicada. Arquitectura respetada: solo `software/backend.py` y `software/frontend.py`, dependencias inline PEP 723. Sin descargas, inferencia real, publicación operativa, commits ni pushes.

#### Línea base

- HEAD `08a8752`; trabajo T149–T150 y este T151 pendientes de versionar.
- `py_compile`, 12 suites internas, `frontend.py --verificar-ui` y Ruff `E9,F63,F7,F82,F841,B023`: verdes.
- Aceptación previa: 48/58, 10 parciales, V39 `passed`; el código 2 de salida con `status=incomplete` es el diseñado (línea 6470, presente desde `08a8752`).
- JSON `0.1.113`/T150 y huella de sección 15 `bb94f713…`: coherentes.

#### Pasada 1 · revisión profunda (manual)

Los revisores automáticos iniciales fallaron por límite de uso gratuito; la Pasada 1 se ejecutó manualmente sobre el diff completo de T150 y el estado actual de ambos archivos. Se verificó el invariante de publicación (democión, `INSERT` y `pointer` dentro de un solo `BEGIN IMMEDIATE`, escritor único), la guarda de `simular_impacto`, los callbacks y guards de la interfaz, la validación D05 del importador (`bisect_right` sobre aperturas, verificación de `availability_utc`/`open_utc`, transacción de `sessions`) y el margen de 31 días del calendario que hace inalcanzable `index == 0`.

| ID | Sev. | Lente | Ubicación | Evidencia | Impacto | Fix | Estado |
|---|---|---|---|---|---|---|---|
| REV-1-001 | 🟢 | Corrección | `backend.py:3817` | `availability = dict(...)` materializa toda la tabla `news` antes de la transacción. | Pico de memoria del orden de +1 GB a escala de 13M filas (misma clase que `por_noticia` preexistente en la misma función). | Deuda justificada: importación a escala real pendiente de la aprobación T144; el sustituto por unión SQL se programará entonces. | Justificado |
| REV-1-002 | 🟢 | Calidad | `backend.py:4470` | Mensaje de remediación «Vuelve a importar las sesiones» también para `published_at` nulo, caso no alcanzable por el flujo oficial (la carga exige `published_at` en toda fila admitida). | Confusión solo en bases previas a T150 manipuladas a mano. | Distinguido en la Pasada 2 (REV-2-003). | Cerrado |

#### Pasada 2 · re-revisión independiente y residuales

Re-revisión de solo lectura por un revisor independiente sobre el mismo diff, con lentes de Corrección, Calidad/Arquitectura y Tests. Confirmó la equivalencia entre la validación D05 del importador y el chequeo del panel, el uso de aperturas (no cierres), `published_at` como `TIMESTAMPTZ` en ambos lados y el orden correcto del `INSERT OR REPLACE` de `sessions`. Sin hallazgos 🔴.

| ID | Sev. | Lente | Ubicación | Evidencia | Impacto | Fix | Estado |
|---|---|---|---|---|---|---|---|
| REV-2-001 | ⚠ | Corrección / Tests | `backend.py:4019` | La etapa `calendar` solo exigía `sessions` no vacía; un CSV de solo cabecera dejaba `news_sessions` vacío y la revisión se publicaba sin mapeos. | Publicación hija «vacía y activa». | Exigencia de `sessions` **y** `news_sessions` con mensaje que indica la tabla; regresión que borra los mapeos, espera `E_DATA_PENDING` y afirma el puntero intacto. | Cerrado |
| REV-2-002 | 🟢 | Corrección | `backend.py:4470` | Con `index == 0`, `calendar[-1]` envolvería a la última sesión (rechazo espurio latente). | Inalcanzable hoy por el margen del calendario; riesgo ante cambios futuros. | Guarda explícita `index == 0 or …` en el chequeo del panel. | Cerrado |
| REV-2-003 | 🟢 | Corrección / Calidad | `backend.py:4470`, `2141`, `3845` | El rechazo por `published_at` nulo aconsejaba reimportar, pero ningún camino de reimportación tolera disponibilidad nula. | Estado sin salida por interfaz en bases antiguas con dato a mano. | Mensaje propio: «falta `published_at`; corrige el dato en origen antes de reconstruir el panel». | Cerrado |
| REV-2-004 | 🟢 | Tests | `backend.py:3852-3854` | Sin prueba negativa de la verificación redundante de `availability_utc`/`open_utc`. | Una regresión futura que la elimine pasaría todas las suites. | Dos casos negativos en `_verificar_importacion_sesiones` (caso `instant_mismatch`). | Cerrado |

REV-1-001 (memoria) se clasifica como deuda justificada, no cerrada: es de la misma clase que `por_noticia` en la misma función, la importación a escala real sigue pendiente de T144 y el cambio de estructura se programará con ella.

#### Pasada 3 · verificación final

- `py_compile` sobre ambos archivos: correcto.
- Doce suites: `contratos`, `fuente`, `auditoria`, `tratamientos`, `duckdb`, `limpieza`, `medicion`, `ciencia`, `ridge`, `publicacion`, `e2e`, `integracion`: verdes.
- Tres grupos de aceptación (`_verificar_aceptacion_datos`, `_verificar_aceptacion_tratamientos`, `_verificar_calendario_aceptacion`): verdes (15 grupos `passed` en total).
- `frontend.py --verificar-ui`: verde.
- Ruff `E9,F63,F7,F82,F841,B023`: limpio.
- Aceptación `output/runs/286fab5ddda64932bf826da0194143e6/aceptacion_V01_V58.json`: 48/58 acreditados, 10 parciales, 0 sin probar, V39 `passed`, `status=incomplete` (código 2 diseñado).
- JSON estricto sin claves duplicadas; versión `0.1.114`, intervención T151; huella de sección 15 recalculada (`0238cbf6…`) y coherente con el maestro.
- `git diff --check`: sin errores de contenido (solo aviso LF/CRLF del entorno). `software/` contiene únicamente los dos archivos de código.
- Huella del backend revisado: `8ac679c49892366a9997ec1e49aa5b8c5137298288828709e1b74f222805e285`.

#### Puntuación por lente

| Lente | Puntuación |
|---|---:|
| Arquitectura | 8.8 |
| Calidad de código | 8.6 |
| Corrección | 9.0 |
| Tests | 8.7 |
| DevOps | 8.2 |
| Documentación | 8.8 |
| **Promedio** | **8.7** |

Criterio de aprobación: promedio ≥ 8.0, cero hallazgos 🔴 abiertos, todos los ⚠ cerrados o justificados, suites y comprobaciones en verde.

#### Límites explícitos

No se certifica el recorrido científico real ni se elevan los diez parciales a aprobados. La propuesta metodológica T144 continúa sin aprobar; faltan LM real, precios/benchmark auditables, pesos FinBERT y segundo evaluador. Persisten el CSV manual de sesiones, las limitaciones del transporte Qwen y la revisión visual interactiva (límites T145), y la deuda de memoria REV-1-001 hasta la importación a escala real. No se declara completo el software ni se certifica ausencia de otros errores.

<a id="informe-T152"></a>
### 16.6 Superrevisión: tres pasadas y seis lentes (T152)

### Superrevisión T152 · tres pasadas y seis lentes

Fecha: 21 de noviembre de 2026. Petición: «puedes hacer otra pasada con @superrevision».
Alcance: re-revisión del estado vigente (diff de T150+T151 sin commit sobre `main` HEAD `08a8752`), sin ejecutar el estudio real ni mutar la revisión DuckDB publicada. Arquitectura respetada: solo `software/backend.py` y `software/frontend.py`, dependencias inline PEP 723. Sin descargas, inferencia real, publicación operativa, commits ni pushes. **No se modificó código**: revisión de solo lectura.

#### Línea base

- HEAD `08a8752`; trabajo T149–T151 y esta revisión pendientes de versionar.
- `py_compile`, 12 suites internas, `frontend.py --verificar-ui` y Ruff `E9,F63,F7,F82,F841,B023`: verdes.
- Aceptación `52ed5d1b…`: 48/58 acreditados, 10 parciales, V39 `passed`, `status=incomplete` (código 2 diseñado).
- JSON `0.1.114`/T151 y huella de sección 15 `0238cbf6…`: coherentes.

#### Pasada 1 · revisión profunda (manual)

El revisor automático profundo falló por límite de uso gratuito; la Pasada 1 se ejecutó manualmente. Se revisó el diff completo de `backend.py` (T150+T151) y las zonas adyacentes de frontend. No se repitieron hallazgos cerrados ni deudas ya justificadas (REV-1-001 memoria de `availability` en T151, `known_records()` y escala T043 en T148).

Zonas verificadas:

- **Coherencia D05** exportador/importador/panel: `asignar_sesiones` usa `bisect_right(openings, ts)` y exporta `availability_utc/open_utc`; `poblar_news_sessions` valida `bisect_right` + igualdad de día/regla y verifica instantes redundantes; `construir_panel` rechaza `published_at` nulo y exige `calendar[index-1][1] <= published_at < calendar[index][1]` con guarda `index == 0`. Las tres implementaciones son equivalentes en los bordes comprobados (igualdad con apertura, antes/después de apertura, festivo, sesión fuera de ventana).
- **Publicación `calendar`**: exige `sessions` y `news_sessions` (fix T151); la regresión borra mapeos y espera `E_DATA_PENDING` con puntero intacto.
- **Transacción de importación**: `DELETE news_sessions` + inserciones + `INSERT OR REPLACE sessions` + `check_cancelled` bajo `BEGIN/ROLLBACK/COMMIT`; `check_unchanged` del CSV antes del commit.
- **Panel**: la consulta acota por ventana, excluye empresas fuera de población, detecta mapeos no resueltos, y la validación D05 solo aplica a filas de la población en ventana.
- **Frontend**: sin cambios en el diff; callbacks y guards revisados sin hallazgos nuevos.

| ID | Sev. | Lente | Ubicación | Evidencia | Impacto | Fix | Estado |
|---|---|---|---|---|---|---|---|
| — | — | — | — | No se identificaron hallazgos nuevos verificables. | — | — | Sin hallazgos |

#### Pasada 2 · re-revisión

Re-revisión manual de los mismos puntos con foco en falsos negativos: PK de `news_sessions (news_id, company_id, mapping_revision)` (duplicados en CSV producirían error de restricción con rollback, comportamiento seguro aunque el mensaje sea menos específico; preexistente, no introducido por el diff), comparación de datetimes aware en instantes redundantes (consistente), y alcance de la guarda `index == 0` (inalcanzable con el margen actual, defensiva). Sin hallazgos nuevos.

| ID | Sev. | Lente | Ubicación | Evidencia | Impacto | Fix | Estado |
|---|---|---|---|---|---|---|---|
| — | — | — | — | No se identificaron hallazgos nuevos verificables. | — | — | Sin hallazgos |

#### Pasada 3 · verificación final

- `py_compile` sobre ambos archivos: correcto.
- Doce suites: `contratos`, `fuente`, `auditoria`, `tratamientos`, `duckdb`, `limpieza`, `medicion`, `ciencia`, `ridge`, `publicacion`, `e2e`, `integracion`: verdes.
- `frontend.py --verificar-ui`: verde.
- Ruff `E9,F63,F7,F82,F841,B023`: limpio.
- Aceptación `52ed5d1b15314f4d87cfd5d0f794dd63/aceptacion_V01_V58.json`: 48/58 acreditados, 10 parciales, 0 sin probar, V39 `passed`, `status=incomplete` (código 2 diseñado).
- `git diff --check`: sin errores de contenido (solo aviso LF/CRLF del entorno). `software/` contiene únicamente los dos archivos de código.

#### Puntuación por lente

| Lente | Puntuación |
|---|---:|
| Arquitectura | 8.8 |
| Calidad de código | 8.6 |
| Corrección | 9.0 |
| Tests | 8.7 |
| DevOps | 8.2 |
| Documentación | 8.8 |
| **Promedio** | **8.7** |

Criterio de aprobación: promedio ≥ 8.0, cero hallazgos 🔴 abiertos, todos los ⚠ cerrados o justificados, suites y comprobaciones en verde.

#### Límites explícitos

Revisión de solo lectura: no se modificó código ni se cerraron hallazgos por cambio. Se mantiene la deuda justificada REV-1-001 de T151 (memoria de `availability` a escala 13M, a resolver con la importación real de T144). No se certifica el recorrido científico real ni se elevan los diez parciales a aprobados. La propuesta metodológica T144 continúa sin aprobar; faltan LM real, precios/benchmark auditables, pesos FinBERT y segundo evaluador. Persisten el CSV manual de sesiones, las limitaciones del transporte Qwen y la revisión visual interactiva (límites T145). No se declara completo el software ni se certifica ausencia de otros errores.

<a id="informe-T158"></a>
### 16.7 Revisión integral con ECC (T158)

### Revisión integral del TFM con ECC · T158

23 de noviembre de 2026 · Revisión de `main` en `6dad7da7d920ae475fa292195a592807b8d2626e`.

El flujo es utilizable como piloto de ingeniería. Para la entrega científica quedan dos bloqueos: el contraste principal D10 se detiene con la covarianza aprobada y sigue pendiente la población de 50 empresas de 2010–2019 con sus insumos congelados. La revisión de preparación con ECC obtiene **58/100**, una valoración cualitativa del proyecto como herramienta de estudio. Se asignaron 15/20 a ejecución, 8/20 a integridad y publicación, 15/20 a verificación, 10/20 a reproducibilidad y 10/20 al flujo de entrega. Las herramientas de ECC aplicadas fueron `production-audit`, `verification-loop` y `scientific-thinking-scholar-evaluation`.

#### Hallazgos prioritarios

| Prioridad | Hallazgo y evidencia | Corrección o decisión pendiente |
| --- | --- | --- |
| P1 | **D10 se bloquea en los seis ajustes de T157.** OLS tiene rango completo (33), pero la covarianza agrupada empresa/sesión tiene entre 15 y 17 autovalores negativos por ajuste. Una reconstrucción independiente de la covarianza coincidió con el backend dentro de `4 × 10⁻¹⁸`; el autovalor mínimo oscila entre `−2,34 × 10⁻⁵` y `−2,10 × 10⁻⁴`. La guarda se dispara ya en `r_1` y el informe se genera solo al completar los tres horizontes. [Covarianza y guarda](software/backend.py#L4591) · [Evidencia numérica](pruebas/T158/diagnostico_T157.json) | Conservar un diagnóstico por horizonte cuando D10 bloquea. Acordar con el tutor, antes de estimar el panel definitivo, la regla para matrices indefinidas y el tratamiento de la dependencia por ventanas solapadas. La varianza positiva del contraste en las seis matrices es un diagnóstico y el protocolo vigente exige una covarianza válida. |
| P1 | **Se activa una revisión de medición con cero puntuaciones.** En una raíz sintética, una fila de metadatos `measurements` bastó para devolver `complete` y mover el puntero. El hijo tenía cero filas en `sentiment` y carecía de `sentiment_titles`. La suite `publicacion` actualmente usa esa misma condición como caso de éxito. [Publicador](software/backend.py#L4021) · [Caso existente](software/backend.py#L4112) · [Reproducción](pruebas/T158/reproducciones.json) | Exigir que la medición declarada tenga sus tablas, puntuaciones y cuadre de cobertura. Añadir un caso que verifique que el padre sigue activo si no hay productos. |
| P1 | **Un CSV de solo cabecera sustituye una revisión existente por cero filas.** El importador de sesiones devolvió éxito y borró los 18 mapeos de la copia sintética. El importador de precios devolvió éxito y borró la única fila de una revisión de precios. Ambos hacen `DELETE` y confirman la transacción aunque el contador sea cero. [Sesiones](software/backend.py#L3830) · [Precios](software/backend.py#L3901) · [Reproducciones](pruebas/T158/reproducciones.json) | Rechazar insumos vacíos antes de confirmar el reemplazo. Informar el recuento importado y verificar en las regresiones que la revisión previa se conserva. |
| P2 | **La ruta documentada para fechas sin hora se interrumpe antes de D05.** Un `2020-05-01` válido quedó registrado con `TIME_CLOCK_MISSING` y excluido con `temporal_unresolved`. La prueba V58 inyecta la disponibilidad de fin de día en una etapa posterior. El informe T088 registra cero casos con reloj ausente, por lo que la reproducción afecta al contrato general. T088 registró 4.455.866 marcas de medianoche con zona (34,1 %), cubiertas por la regla de T110. [Regla documental](DOCUMENTO_MAESTRO.md#L87) · [Normalización](software/backend.py#L1270) · [Reproducción](pruebas/T158/reproducciones.json) | Armonizar la regla de fecha civil con la zona aprobada y acreditar V58 desde el CSV original hasta el panel. Mantener el tratamiento explícito de un instante con zona desconocida. |
| P2 | **El volumen del estudio supera las rutas probadas de carga científica.** El importador de calendario materializa en memoria las asignaciones aceptadas y las disponibilidades mediante dos `fetchall()`. El panel recupera los mapeos antes de filtrar las empresas y calcula huellas sobre insumos que incluyen mediciones y mapeos completos. T088 acredita la auditoría de 13.057.514 filas. T156 acredita la cadena científica para 20.000. [Importador](software/backend.py#L3816) · [Panel](software/backend.py#L4455) · [Huellas](software/backend.py#L4385) | Probar consumo de RAM, espacio y tiempo con volúmenes crecientes. Mover el filtrado de periodo y población a SQL y procesar por lotes las validaciones cuya memoria crece con el corpus. |
| P2 | **La salida D10 carece de intervalos de confianza explícitos.** El maestro pide estimaciones e intervalos. El informe exitoso registra coeficientes y matriz de covarianza, y el contraste entrega error estándar y p-valor. [Resultados a comunicar](DOCUMENTO_MAESTRO.md#L61) · [Contraste](software/backend.py#L4591) · [Informe D10](software/backend.py#L4778) | Añadir intervalos interpretables para las dos polaridades y el contraste, con la regla de multiplicidad que corresponda al protocolo. |
| P2 | **Al iniciar la revisión, los apartados iniciales del maestro y la ficha 15.26 del JSON mostraban disposiciones superadas.** El texto histórico menciona unas diez empresas, método principal pendiente, control de mercado y evaluación humana obligatoria. T154 aprobó la selección de 50, FinBERT principal, SPY descriptivo y referencia humana opcional. La cabecera de T158 señala la precedencia y la ficha 15.26 se sincroniza. [Estado y alcance](DOCUMENTO_MAESTRO.md) · [Aprobación](DOCUMENTO_MAESTRO.md#L1498) | Ligar los parámetros operativos, la lista de empresas y los manifiestos a una revisión común del estudio. |
| P3 | **El registro, las bases y seis logs operativos aparecen como archivos sin seguimiento.** `.gitignore` cubre las ejecuciones y los modelos, pero las publicaciones y los logs quedan visibles para un `git add` general. [.gitignore](.gitignore) | Explicitar en Git la política para estos productos locales. |

#### Solidez del piloto y de la metodología

- Recalculé el ajuste de **77.340 pares** de apertura y cierre a partir de los 30 CSV de origen y sus huellas. Las dos rejillas contienen 75.480 filas cada una. Volví a calcular sus tres retornos desde los precios de entrada y salida. Las 150.960 filas cuadraron con una tolerancia absoluta de `10⁻¹³`. También verifiqué las huellas de la base del piloto, la selección, `20000.csv` y el original FNSPID de 5.731.397.037 bytes. [Precios canónicos](pruebas/T157/precios_canonicos.csv) · [Cotejo de insumos](pruebas/T158/cotejo_insumos.json) · [Comprobación de retornos](pruebas/T158/reproducciones.json)
- FinBERT y LM tienen las **mismas 1.491 claves elegibles**, de 30 empresas en 1.080 fechas. Las cinco empresas con más claves reúnen el **59,0 %** y Agilent concentra 358. Los Pearson recalculados para la polaridad neta van de −0,0263 a 0,0313. Estas magnitudes describen un piloto con los primeros registros del archivo. La hipótesis de asimetría requiere el contraste de polaridades de D10. [Resultados del piloto](pruebas/T157/resultado.json) · [Diagnóstico independiente](pruebas/T158/diagnostico_T157.json)
- Con 348 observaciones de prueba, el MAE de Ridge fue **1,342651 pp** para la referencia, **1,346489 pp** con LM y **1,342540 pp** con FinBERT. La ganancia de FinBERT fue **0,000111 pp**, aproximadamente el **0,0083 %** relativo. La diferencia observada es compatible con un efecto predictivo despreciable en este piloto. [Predicciones](pruebas/T157/ridge/ridge.json) · [Recálculo](pruebas/T158/diagnostico_T157.json)
- La pregunta y la definición de rendimientos encajan con un estudio observacional. Las ventanas de veinte sesiones comparten días entre fechas próximas y pueden compartir perturbaciones entre empresas. La agrupación por sesión de entrada cubre la misma fecha de entrada y deja dependencia potencial entre fechas distintas. Los grupos son desiguales en el piloto y el umbral operativo de 30 requiere acompañarse de un diagnóstico de concentración. La cobertura de noticias observadas, la disponibilidad de precios de empresas excluidas o retiradas y la polaridad proyectada a la empresa limitan la interpretación. Una referencia independiente de titulares, opcional según T154, ayudaría a acotar el error de medición. [Protocolo](DOCUMENTO_MAESTRO.md#informe-T144) · [Diseño y límites](DOCUMENTO_MAESTRO.md#L55)
- Los diez PDF locales del manifiesto bibliográfico coinciden con sus huellas. Hay una referencia sin PDF, registrada como pendiente de descarga. La revisión de bibliografía se limitó a integridad y correspondencia con el planteamiento. La licencia de FNSPID para conservación y difusión sigue abierta en el maestro. [Bibliografía](Documentacion_teorica/Bibliografia/LEEME.md) · [Criterios de datos](DOCUMENTO_MAESTRO.md#L71)

La evaluación académica de ECC se aplicó al protocolo y al piloto. Pregunta y alcance 4/5 por la unidad y las hipótesis explícitas. Diseño 3/5 por la definición de comparabilidad y las limitaciones de dependencia pendientes. Datos 3/5 por la trazabilidad observada y la población oficial pendiente. Análisis 2/5 por el bloqueo de D10. Interpretación y límites 4/5 por el alcance asociativo, retrospectivo y exploratorio declarado. La síntesis bibliográfica y la redacción de la memoria quedan fuera de esta evaluación. [Maestro](DOCUMENTO_MAESTRO.md) · [Protocolo](DOCUMENTO_MAESTRO.md#informe-T144)

#### Verificación de ingeniería

| Comprobación | Resultado |
| --- | --- |
| Entorno local | Python 3.14.7, DuckDB 2.0.0, NumPy 2.5.5, exchange-calendars 4.11.3, torch 2.11.0, transformers 4.57.6 y CustomTkinter 5.2.2. Ejecución con el entorno existente de `uv`. |
| Sintaxis y reglas Ruff del proyecto | Los dos archivos compilan. Pasaron `E9,F63,F7,F82,F841,B023`. La configuración general de Ruff disponible emitió 52 avisos de estilo y mantenibilidad. `git diff --check` pasó. |
| Suites internas | 12/12 superadas en conjunto. `fuente` devolvió `E_PUBLISH` dentro del sandbox y pasó fuera de él. La prueba mínima de enlace duro dentro del sandbox devolvió `WinError 5`. |
| Aceptación | Pasaron los tres grupos específicos. Matriz fresca **49/58 acreditados y nueve parciales**, estado `incomplete`, salida 2. La matriz conserva el fallo en sandbox de `fuente`; su repetición fuera obtuvo salida 0. Los parciales son V10, V23, V24, V33, V37, V41, V42, V52 y V58. [Matriz](pruebas/T158/aceptacion/aceptacion_V01_V58.md) |
| Interfaz de escritorio | Pasaron callbacks de `--verificar-ui`. CustomTkinter recurrió a `circle_shapes` por un aviso de carga de fuente. El alcance de esta comprobación fue funcional automático, con revisión estática de los caminos de copia, importación y panel. |
| Datos y publicación | Lectura del registro operativo y verificación de los SHA256 del manifiesto y la base activa. Las reproducciones con escritura emplearon bases y registros temporales. [Evidencia](pruebas/T158/reproducciones.json) |
| Alcance de herramientas | Búsqueda básica de patrones de credenciales en los dos archivos de software sin coincidencias. Tipado estático completo, cobertura de líneas, revisión visual interactiva y recorrido del estudio a escala quedan sin verificar. |

La arquitectura de dos archivos se conserva. El frontend y la CLI comparten el backend y varios caminos críticos tienen pruebas de cancelación, verificación por huellas y escritor único. Para ensayar la entrega, el camino con mayor impacto es tratar primero el bloqueo de inferencia y los dos problemas de integridad, y después congelar las 50 empresas junto con el calendario, los precios y las mediciones. La lista de 50, el recorrido de escala y los nueve casos parciales siguen abiertos. [Propuesta aprobada](DOCUMENTO_MAESTRO.md#informe-T144) · [Matriz de aceptación](pruebas/T158/aceptacion/aceptacion_V01_V58.md)

<a id="informe-T161"></a>
### 16.8 Revisión del TFM y de la covarianza D10 (T161)

### Revisión del TFM y de la covarianza D10 · T161

23 de noviembre de 2026 · `main` en `e092a61c327f34bcb1415cb0174cf9aae6a57eb9`.

**T160 desbloquea el cálculo con la opción B.** La CLI terminó los seis ajustes del piloto T157 con `clip_eigenvalues_to_zero`. La fórmula agrupada, el recorte de autovalores y el contraste publicado coinciden con un cálculo independiente. Para usar el informe como salida científica conviene resolver la ambigüedad entre las dos matrices, declarar la sensibilidad del recorte a la parametrización y tratar la dependencia temporal de los horizontes largos. El estudio definitivo de 50 empresas continúa pendiente.

#### Qué se verificó matemáticamente

1. Reconstruí el diseño desde DuckDB. Cada método usa las mismas 1.491 claves empresa–sesión para los tres objetivos, con 30 empresas, 1.080 fechas y 33 parámetros de rango completo. Contrasté las claves, el diseño y cada objetivo con `matriz_analisis.json` y su SHA256. [Evidencia numérica y CLI](pruebas/T161/diagnostico_covarianza.json)
2. Estimé OLS por factorización QR y acumulé los vectores de influencia por las tres agrupaciones. La fórmula es `V = V_empresa + V_sesión − V_intersección`. Cada componente usa `G/(G−1) × (n−1)/(n−k)` con su propio número de grupos. Al existir una fila por intersección empresa–sesión, el término de intersección coincide con HC1. Los seis ajustes tienen entre 15 y 17 autovalores negativos y entre 7 y 12 elementos negativos en la diagonal de la matriz completa. El autovalor mínimo más negativo es `−2,10145 × 10⁻⁴` para LM en `r_1_20`. El cálculo confirma la causa de muestra finita documentada en T160 y corrige el extremo de su intervalo. [Implementación](software/backend.py#L4646) · [Cameron, Gelbach y Miller, secciones 2.2–2.3](https://faculty.econ.ucdavis.edu/faculty/cameron/research/JBESpaper2009version.pdf)
3. Para una matriz simétrica, `V_PSD = Q diag(max(λ,0)) Qᵀ` es la proyección PSD en norma de Frobenius. El ajuste del backend difiere del cálculo independiente en menos de `9 × 10⁻¹⁸` por elemento en los seis ajustes. Recalculé `A = cᵀβ`, `Var(A) = cᵀV_PSDc`, el p-valor bilateral normal y Bonferroni para los tres horizontes. Los seis coinciden con el informe. El modo `none` y las configuraciones anteriores que omiten el campo devuelven `E_MATRIX_SINGULAR` y carecen de informe de éxito. [Implementación del contraste](software/backend.py#L4592) · [Evidencia](pruebas/T161/diagnostico_covarianza.json) · [Higham, 1988](https://eprints.maths.manchester.ac.uk/363/)

| Método | Horizonte | Autovalores negativos | Incremento de la varianza del contraste tras el recorte | p de Bonferroni con recorte |
| --- | --- | ---: | ---: | ---: |
| FinBERT | `r_1` | 17 | 8,5067 % | 0,923969 |
| FinBERT | `r_20` | 16 | 2,6345 % | 1,000000 |
| FinBERT | `r_1_20` | 15 | 1,6747 % | 1,000000 |
| LM | `r_1` | 16 | 0,02436 % | 0,128470 |
| LM | `r_20` | 16 | 0,00393 % | 1,000000 |
| LM | `r_1_20` | 15 | 0,00465 % | 1,000000 |

El recorte conserva la estimación puntual e incrementa o conserva la varianza de cada contraste en la parametrización original, porque `V_PSD − V` es PSD. Los seis resultados exploratorios quedan por encima del umbral familiar de 0,05. El piloto tiene concentración desigual por empresa y estas cifras describen sus observaciones. [Resultados por horizonte](pruebas/T161/diagnostico_covarianza.json)

#### Hallazgos de D10

| Prioridad | Hallazgo | Implicación |
| --- | --- | --- |
| Alta | **El recorte de la matriz completa depende de la codificación de los efectos fijos.** Reestimé las 30 referencias de empresa por ajuste. Las predicciones, el contraste puntual y `cᵀVc` antes del recorte coinciden. En FinBERT `r_1`, el error estándar después del recorte varió entre `2,036 × 10⁻⁵` y `2,186 × 10⁻⁵`, y el p-valor de Bonferroni entre 0,8967 y 1,0000. La proyección espectral es invariante ante cambios ortogonales. Cambiar la empresa omitida con intercepto aplica una transformación general. [Diseño de efectos fijos](software/backend.py#L4793) · [Reproducción](pruebas/T161/diagnostico_covarianza.json) | Dejar explícita la parametrización del ajuste y evaluar la alternativa de absorber efectos fijos antes de informar inferencia definitiva. |
| Alta | **El campo principal `covariance` exporta la matriz original indefinida.** El contraste usa otra matriz, guardada en `covariance_adjustment.covariance` y duplicada bajo `contrast`. En FinBERT `r_1`, `cᵀVc` usando el campo principal da `3,965869 × 10⁻¹⁰`, mientras que la varianza publicada es `4,303232 × 10⁻¹⁰`. Diez entradas de la diagonal del campo principal son negativas en ese ajuste. [Contraste y ensamblaje del informe](software/backend.py#L4808) · [JSON real](pruebas/T161/finbert/clip_eigenvalues_to_zero/analisis_asociaciones.json) | Identificar inequívocamente la matriz original y la efectiva. Verificar como invariante que la efectiva reproduce el contraste y cualquier error estándar o intervalo publicado. |
| Media | **El umbral absoluto `−10⁻¹⁰` admite matrices indefinidas cuando la escala es pequeña.** Con `diag(10⁻¹², −2 × 10⁻¹²)` y pesos `[2,1]`, ambos modos devuelven `complete` y cero autovalores negativos contabilizados. El recorte matemático habría cambiado la varianza de `2 × 10⁻¹²` a `4 × 10⁻¹²`. [Guarda y tolerancia](software/backend.py#L4601) · [Caso sintético](pruebas/T161/diagnostico_covarianza.json) | Usar una tolerancia relativa a la escala y al redondeo. Probar la invariancia del diagnóstico al reescalar toda la matriz. Este caso es independiente del fallo observado en T157. |
| Media | **Los horizontes largos conservan una limitación inferencial.** Dos empresas en fechas de entrada distintas pueden compartir perturbaciones de mercado dentro de una ventana de veinte sesiones. La agrupación permite dependencia dentro de empresa o de fecha de entrada y el recorte opera sobre la matriz resultante. El JSON tampoco publica intervalos de confianza explícitos. [Protocolo](DOCUMENTO_MAESTRO.md#informe-T144) · [Salida D10](software/backend.py#L4839) · [Supuesto de agrupación de CGM](https://faculty.econ.ucdavis.edu/faculty/cameron/research/JBESpaper2009version.pdf) | Definir de antemano una sensibilidad temporal para el panel definitivo y documentar su regla de incertidumbre. |
| Media | **La covarianza tiene un coste cuadrático en el número de claves.** Por cada grupo se recorre toda la lista de filas. Con una observación por empresa–sesión, la dimensión de intersección contiene `n` grupos. [Acumulación por grupo](software/backend.py#L4666) | Acumular por grupo en una pasada y comprobar equivalencia numérica y coste antes del recorrido a escala. |

##### Sensibilidad con efectos fijos absorbidos

Resté a cada retorno y a cada regresor su media por empresa y repetí el cálculo para `P`, `N` y `news_count`, conservando `k=33` en la corrección de muestra finita. La covarianza obtenida coincide con el bloque correspondiente de la matriz original. Ese bloque de tres pendientes es **definido positivo en los seis ajustes**. Su autovalor mínimo va de `1,79 × 10⁻⁸` a `1,74 × 10⁻⁶`. La absorción conserva el estimando y evita que los coeficientes de las empresas influyan en el recorte de los coeficientes de interés. CGM describe este caso al discutir efectos fijos en la misma dimensión de agrupación. Este cálculo es sensibilidad de auditoría. La variante con efectos fijos absorbidos queda como propuesta para valorar antes del estudio definitivo. [Sensibilidad numérica](pruebas/T161/sensibilidad_efectos_fijos.json) · [CGM, sección 2.3](https://faculty.econ.ucdavis.edu/faculty/cameron/research/JBESpaper2009version.pdf)

#### Estado del resto del proyecto

- Pasaron las 12 suites internas en conjunto y los tres grupos de aceptación. La matriz fresca acredita 49/58 y conserva nueve parciales (`incomplete`, salida 2). `fuente` dio `E_PUBLISH` dentro del sandbox, la prueba mínima de enlace duro devolvió `WinError 5` y la suite pasó fuera. Compilación, Ruff con los selectores históricos y callbacks de interfaz pasaron. La interfaz interactiva y el recorrido de la población definitiva siguen pendientes. [Matriz de aceptación](pruebas/T161/aceptacion/aceptacion_V01_V58.md)
- Reproduje en copias aisladas los problemas de T158. Las cabeceras solas borran importaciones de calendario y precios, los metadatos bastan para publicar una revisión de medición sin puntuaciones y la fecha sin hora queda excluida antes de D05. El registro operativo y su base se comprobaron en modo lectura mediante huellas. [Reproducciones](pruebas/T161/integridad.json) · [Auditoría T158](DOCUMENTO_MAESTRO.md#informe-T158)
- La ruta Ridge sigue calculando y publicando MAE, mejoras y predicciones. La métrica complementaria de acierto direccional especificada en T159 queda pendiente de implementación en la salida. [Especificación T159](DOCUMENTO_MAESTRO.md#L1536) · [Salida de Ridge](software/backend.py#L5116)

La intervención se limitó a revisión, reproducción independiente y documentación técnica. Se conservaron la decisión de T160 y las revisiones operativas. Los valores de D10 se calcularon únicamente sobre el piloto T157.

<a id="informe-T162"></a>
### 16.9 Superrevisión con correcciones técnicas (T162)

### Superrevisión del TFM · T162

23 de noviembre de 2026 · `main` en `9f4efd9bd7b7773b56fbe1fa0aaf7d42d9f297f5` (base de la revisión) · metodología SUPERREVISIÓN: SPEC → PLAN → CODE → TEST → REVIEW → DEPLOY, tres pasadas y seis lentes.

**Veredicto:** la herramienta de ingeniería queda en estado utilizable y con las integridades críticas corregidas. **No se aprueba la entrega científica**: faltan la población definitiva de 50 empresas, el recorrido a escala y varias decisiones metodológicas que esta revisión no podía tomar sin aprobación. El promedio de lentes es 7,7/10, inferior al umbral 8,0 de la skill, y quedan ⚠ justificados por depender de decisión del usuario/tutor.

El usuario autorizó expresamente el alcance «informe + corregir fallos técnicos claros». Las decisiones metodológicas (tolerancia de covarianza, parametrización de efectos fijos, fecha sin hora, sensibilidad temporal, intervalos D10) quedan documentadas como propuestas, no aplicadas.

#### Pasada 1 — revisión profunda y corrección de críticos

Se revisaron `software/backend.py` y `software/frontend.py` con tres agentes independientes (corrección/calidad; arquitectura/tests; documentación/spec) más revisión directa. Se cotejaron `DOCUMENTO_MAESTRO.md`, `maestro §16.1`, `ESPECIFICACIONES_TECNICAS.json`, `DIARIO_IA.md` (T158–T161) y la matriz V01–V58.

##### Hallazgos 🔴 corregidos en esta pasada

| ID | Lente | Ubicación (tras el cambio) | Problema y corrección |
|---|---|---|---|
| REV-1-001 | Corrección / integridad | `backend.py:3803`, `:3890` | `poblar_news_sessions` e `importar_precios` hacían `DELETE` y `COMMIT` con un CSV de solo cabecera: 18 mapeos o una revisión de precios podían desaparecer sin error. Ahora se valida la cabecera y se lee la primera fila **antes** de abrir la transacción; si no hay filas se lanza `ValueError` y la revisión previa queda intacta. Se usa `itertools.chain` para no cargar el CSV en memoria. |
| REV-1-002 | Corrección / integridad | `backend.py:3967` | La etapa `measurement` solo exigía una fila en `measurements`: se podía publicar y activar una revisión con cero puntuaciones. Ahora cada `measurement_id` declarado debe tener al menos una fila en `sentiment` con `status IN ('ok','scored')`; en caso contrario `E_DATA_PENDING` y el padre sigue activo. |
| REV-1-003 | Tests (integridad) | `backend.py:4113` (suite `publicacion`) | El propio verificador usaba la publicación vacía como caso de éxito. Ahora hay un caso negativo (`sin-puntuaciones`) que comprueba el rechazo y la conservación del padre, y el caso positivo inserta una puntuación real. |
| REV-1-004 | Corrección | `backend.py:4618`, `:4642`, `:4765` | D10 exportaba la matriz original indefinida en `covariance` y la efectiva solo bajo `covariance_adjustment`. `contraste_lineal` ahora incluye siempre la matriz efectiva en `covariance_adjustment.covariance`, y `analizar_asociaciones` añade `covariance_original`, `covariance_effective` y `covariance_contract` indicando que varianza, EE y p proceden de la efectiva. Invariante nuevo en la suite `ciencia`: `cᵀ V_efectiva c == contrast.variance` y `cᵀ V_original c != contrast.variance`. |

##### Hallazgos ⚠ corregidos en esta pasada

| ID | Lente | Ubicación | Corrección |
|---|---|---|---|
| REV-1-005 | Corrección | `backend.py:4642` | `variance` infinita o `estimate` no finito pasaban como `complete` con p=1. Ahora se bloquea si cualquiera no es finito; regresión con desbordamiento controlado en `ciencia`. |
| REV-1-006 | Corrección | `backend.py:3803` | Se registraba una sesión en `sessions` incluso cuando la noticia no tenía asignación empresarial aceptada. El registro se movió después de resolver `companies`. |
| REV-1-007 | Calidad de código | `backend.py:2457` | `except Exception: pass` en el cierre de la conexión FinBERT. Ahora captura `duckdb.Error` y avisa por `ctx.emit` sin enmascarar la excepción original. |
| REV-1-008 | Tests / arnés | `backend.py:6591`, `:7019` | `e2e` aceptaba `None` como éxito e `integracion` descartaba el retorno de sus sub-suites. Ahora exigen `0` o `{"status": "passed"}`. |
| REV-1-009 | DevOps | `.gitignore:14` | Logs, `output/bases/`, `output/publicacion.sqlite` y directorios operativos no estaban excluidos y aparecían como `??`. Añadidas las reglas correspondientes (maestro 15.15). |
| REV-1-010 | Documentación | `DOCUMENTO_MAESTRO.md:182` | Referencia obsoleta a la versión 0.1.29 del JSON. Sustituida por una referencia a la versión vigente del propio JSON. |
| REV-1-011 | Spec | `backend.py:5075` | T159 exige acierto direccional complementario y la salida Ridge solo publicaba MAE. Añadido `directional_accuracy_test` por variante (hits, n, accuracy, política de ceros), definición global en el informe y aserción en `_verificar_ridge`. |

##### Hallazgos ⚠ abiertos y justificados (requieren decisión, no aplicados)

| ID | Lente | Ubicación | Estado y motivo |
|---|---|---|---|
| REV-1-012 | Corrección | `backend.py:4627`, `:4673` | Umbral absoluto `−10⁻¹⁰`: una matriz `diag(1e-12, −2e-12)` se declara PSD. Cambiar la tolerancia altera qué ajustes se bloquean: decisión metodológica pendiente (T161). Propuesta: `tol = 1e-10 * max(1, max|λ|)` con test de reescalado. |
| REV-1-013 | Corrección | `backend.py:4820` | El recorte espectral depende de la empresa omitida en efectos fijos (T161: p de Bonferroni 0,8967–1,0000). Declarar la parametrización o absorber efectos fijos requiere aprobación antes del panel definitivo. |
| REV-1-014 | Corrección | `backend.py:1298` | Una fecha civil se clasifica `TIME_CLOCK_MISSING` y se excluye antes de D05; la acción `use_documented_day_end` no tiene efecto en la normalización. Fijar zona/hora de cierre es una decisión de contrato (T158 P2, V58 parcial). |
| REV-1-015 | Documentación / método | `maestro §16.1` | Sensibilidad temporal para horizontes de 20 sesiones no preespecificada; D10 no publica intervalos de confianza explícitos. Pendiente de decisión con el tutor. |
| REV-1-016 | Corrección / rendimiento | `backend.py:4700` | Acumulación de covarianza `O(G·n)` (máscara por grupo). Con 50 empresas y 2010–2019 conviene acumular en una pasada con `np.add.at`; no aplicado sin comprobación numérica y de coste a escala. |
| REV-1-017 | Arquitectura / estilo | `backend.py`, `frontend.py` | 47 funciones >50 líneas sin marca `domain-complex` y anotaciones incompletas en la mayoría de firmas. Refactor extenso, sin valor para la corrección científica inmediata; se registra como deuda. |
| REV-1-018 | Tests / acreditación | `backend.py:6130` | 22 casos V se acreditan por paso de suite, no por aserción identificada por caso. La matriz 49/58 sobreestima la evidencia individual; requiere etiquetar aserciones o reclasificar esos casos como parciales. |
| REV-1-019 | DevOps / documentación | `backend.py:3`, `frontend.py:3` | `torch==2.11.0` sin variante CUDA frente a `2.11.0+cu128` documentado; ausencia de CI y de gate automático de huella. Compatible con la arquitectura de dos archivos, pero sin barrera automática. |

#### Pasada 2 — re-revisión del diff

Se reejecutaron las doce suites internas y Ruff con los selectores históricos (`E9,F63,F7,F82,F841,B023`) sobre el código modificado: todo en verde. Compilación con Python 3.14.7 mediante `uv run python -m py_compile`. Se comprobó que las nuevas aserciones fallan si se revierten las correcciones: el caso `sin-puntuaciones` queda bloqueado, el CSV de cabecera sola no borra filas y el invariante de la matriz efectiva es falso con la original. No aparecieron regresiones en las rutas de cancelación, huellas ni escritor único.

La matemática de D10 no se modificó: la proyección PSD, la corrección CGM y el contraste de Bonferroni siguen siendo los verificados en T161. Solo cambió la trazabilidad de la matriz y la guarda de finitud.

#### Pasada 3 — verificación final y cierre

| Comprobación | Resultado |
|---|---|
| Sintaxis y Ruff selectores históricos | Correctos. |
| 12 suites internas (`contratos` … `integracion`) | 12/12, salida 0. |
| Matriz V01–V58 fresca | Sin cambios respecto a T161: 49/58 acreditados, 9 parciales, salida 2 (`incomplete`). Ejecutada en directorio aislado fuera del repositorio. |
| Aislamiento | Sin escrituras en `output/bases/`, `output/publicacion.sqlite`, bases de `pruebas/` ni en la revisión activa. Un manifiesto de diagnóstico creado por accidente se eliminó. |
| Cobertura de líneas y tipado estático | No medidos; la arquitectura no incluye `pytest` ni configuración de cobertura. |
| Revisión visual interactiva | No realizada en esta intervención; los parciales V24/V37/V41 siguen dependientes de revisión humana. |

**No se cumple el criterio de aprobación completo de la skill**: promedio 7,7/10 (<8,0), quedan ⚠ justificados y no hay cobertura medida. Sí se cumple: 0 🔴 abiertos tras la Pasada 1, Ruff limpio con los selectores del proyecto y suites verdes.

#### Puntuación por lente

| Lente | Puntuación | Justificación |
|---|---:|---|
| Arquitectura | 7,0 | Dos archivos y separación de capas correctos; deuda de tamaño de funciones y anotaciones. |
| Calidad de código | 7,5 | Corregidos el silenciamiento de excepciones y la finitud; duplicación y constantes compartidas pendientes. |
| Corrección | 8,5 | Integridades críticas resueltas; quedan decisiones metodológicas de covarianza y tiempo. |
| Tests | 7,5 | Suites verdes y nuevas regresiones; acreditación por proxy y parciales sin cerrar. |
| DevOps | 8,0 | Git higienizado; sin CI ni pin CUDA reproducible. |
| Documentación | 7,5 | Sincronización maestro/JSON en curso; bloques históricos del JSON señalados como tales. |

#### Pendiente para la siguiente intervención

1. Congelar la población de 50 empresas (2010–2019) con calendario, precios y mediciones con huella, y ejecutar el recorrido científico completo.
2. Decidir, antes de esa ejecución: representación definitiva de la matriz D10, sensibilidad temporal, intervalos y regla de fecha sin hora.
3. Cerrar los nueve parciales: V10/V33 con fixtures, V23/V42/V52 con decisión de modelo, V58 con decisión metodológica y V24/V37/V41 con revisión humana.

<a id="informe-T163"></a>
### 16.10 Sensibilidad de la covarianza D10 y regla de inferencia (T163)

### Sensibilidad de la covarianza D10 y regla de inferencia preespecificada · T163

23 de noviembre de 2026 · usuario: «adelante con tus recomendaciones» (tras la explicación sobre muestra y covarianza) · base: T162, `main` `9f4efd9` con las correcciones de T162 en el árbol de trabajo.

> **Actualización T164:** la revisión metodológica fijó 20 rezagos HAC para `r_20`/`r_1_20` (5 para `r_1`) y recalculó `sensibilidad_covarianza.json` con el contraste correcto `0,01(β_P + β_N)`. Los informes de `pruebas/T163/hac/` se regeneraron con esa regla. Ver `maestro §16.11`.

**Conclusión:** una muestra mayor no garantiza que la covarianza two-way sea definida positiva. En el piloto T157 los autovalores negativos persisten al reducir filas, empresas o fechas, y desaparecen solo con una parametrización distinta (efectos fijos absorbidos). Queda preespecificada y ejecutada una regla de inferencia con contraste principal sobre ese bloque, sensibilidad HAC y diagnóstico público.

#### 1. Sensibilidad numérica sobre T157

Entrada: los seis `matriz_analisis.json` de `pruebas/T161/*/clip_eigenvalues_to_zero/`. Reconstrucción independiente del diseño (QR/pinv), covarianza CGM `V_empresa + V_sesión − V_intersección` y conteo de autovalores con tolerancia relativa `1e-10 · max|λ|`. Semilla 42. Sin escritura en `analisis.duckdb`.

| Método · objetivo | Base (n=1491, 30 empresas) | 75 % filas | 50 % filas | 20 empresas | 10 empresas | Efectos absorbidos |
|---|---:|---:|---:|---:|---:|---:|
| FinBERT `r_1` | 17 (−2,34e−05) | 15 (−3,38e−05) | 12 (−1,07e−05) | 11 (−1,88e−05) | 5 (−1,36e−05) | 0 (+2,02e−08) |
| FinBERT `r_20` | 16 (−1,23e−04) | 16 (−1,31e−04) | 14 (−1,20e−04) | 12 (−1,15e−04) | 5 (−1,09e−04) | 0 (+1,74e−06) |
| FinBERT `r_1_20` | 15 (−1,98e−04) | 15 (−1,25e−04) | 12 (−3,36e−04) | 10 (−1,26e−04) | 5 (−9,75e−05) | 0 (+1,74e−06) |
| LM `r_1` | 16 (−2,52e−05) | 16 (−1,63e−05) | 12 (−2,32e−05) | 11 (−2,10e−05) | 6 (−1,69e−05) | 0 (+1,79e−08) |
| LM `r_20` | 16 (−1,31e−04) | 16 (−1,45e−04) | 12 (−1,94e−04) | 12 (−1,38e−04) | 5 (−1,20e−04) | 0 (+1,01e−06) |
| LM `r_1_20` | 15 (−2,10e−04) | 15 (−3,41e−04) | 12 (−2,19e−04) | 10 (−1,48e−04) | 6 (−1,09e−04) | 0 (+1,03e−06) |

Cada celda muestra `autovalores negativos (autovalor mínimo)`. El recuento **no cae a cero** en ningún escenario con la parametrización original: al halvese las filas quedan 12–14 negativos y al reducirse a 10 empresas quedan 5–6. Tampoco es monotónico: en FinBERT `r_1_20` el mínimo empeora al reducir filas. La causa es la resta CGM de muestra finita, no el número de observaciones.

Reescalado de la matriz por `1e-12`, `1` y `1e12`: con el umbral absoluto `−1e-10` el caso `1e-12` declara **cero** negativos en los seis ajustes; con la tolerancia relativa se detectan los mismos 15–17 negativos en las tres escalas. El diagnóstico ya no depende de las unidades.

El bloque `P`, `N`, `news_count` con efectos de empresa absorbidos y corrección `k=33` es definido positivo en los seis ajustes; su autovalor mínimo va de `1,79e−08` a `1,74e−06`. Evidencia: `pruebas/T163/sensibilidad_covarianza.json`.

#### 2. Regla de inferencia preespecificada

Aprobada por el usuario antes de observar la ejecución definitiva (aún pendiente):

1. **Contraste principal**: efectos de empresa absorbidos (media por empresa en `P`, `N` y controles), agrupación two-way empresa/sesión, `covariance_adjustment="none"`, `k` completo de la parametrización dummy. Si el bloque no es PSD, el ajuste se **bloquea** con `E_MATRIX_SINGULAR`: no se recorta silenciosamente la salida principal.
2. **Sensibilidad A**: diseño dummy completo, two-way con recorte PSD documentado (`clip_eigenvalues_to_zero`), informando de la empresa omitida y de la variación del p-valor.
3. **Sensibilidad B**: `cluster_firm_hac` (agrupación empresa con Newey–West sobre puntuaciones agregadas por fecha; pesos de Bartlett, `hac_lags=5`), sin recorte si es PSD.
4. **Diagnóstico obligatorio** en todo ajuste: autovalor mínimo, número de negativos, escala y tolerancia, `cᵀVc` con matriz original y efectiva, empresa omitida y huella del diseño.
5. La populación definitiva de 50 empresas (2010–2019) se ejecutará con esta regla; no se seleccionará entre variantes por su resultado.

#### 3. Implementación

- `contraste_lineal` y `ajustar_covarianza_psd` usan tolerancia relativa `1e-10 · max|λ|` y comprueban la simetría con la misma escala. Cierre del hallazgo ⚠ REV-1-012 de T162.
- `analizar_asociaciones` acepta `fixed_effects="absorb_company"`: construye el diseño sin intercepto ni dummies, resta la media por empresa a regresores y objetivo, y mantiene `k` completo en la corrección de muestra finita (`correction_k` en `_estimar_ols`).
- Nueva covarianza `cluster_firm_hac` con `hac_lags` configurable; registrada en la plantilla `p10_config.json`, que ahora propone la regla principal y las dos sensibilidades (`confirmed: False` hasta la ejecución definitiva).
- La salida incorpora `psd_diagnostics` con todos los campos del punto 4. Regresiones en `_verificar_covarianza_t163()` dentro de la suite `ciencia`.

#### 4. Ejecución sobre el piloto con la regla aprobada

CLI `asociaciones` sobre `pruebas/T157/analisis.duckdb` (solo lectura), FinBERT, tres horizontes, n=1491, sin mutar la base:

| Regla | Objetivo | Autovalores negativos | Mínimo | Varianza del contraste | p Bonferroni | Rechaza |
|---|---|---:|---:|---:|---:|---|
| Principal (absorbidos + two-way) | `r_1` | 0 | +2,02e−08 | 3,97e−10 | 0,864809 | No |
| Principal | `r_20` | 0 | +1,74e−06 | 1,58e−08 | 1,000000 | No |
| Principal | `r_1_20` | 0 | +1,74e−06 | 1,57e−08 | 1,000000 | No |
| HAC (5 rezagos) | `r_1` | 0 | +3,48e−07 | 8,75e−10 | 1,000000 | No |
| HAC (20 rezagos, T164) | `r_20` | 0 | +2,72e−06 | 2,86e−08 | 1,000000 | No |
| HAC (20 rezagos, T164) | `r_1_20` | 0 | +2,76e−06 | 2,95e−08 | 1,000000 | No |

Evidencia en `pruebas/T163/`: `primario.json`, `hac.json`, informes y matrices de ambos ajustes. Los seis resultados son exploratorios y describen solo el piloto; ninguno rechaza simetría al 5 %. La HAC duplica aproximadamente la varianza de `r_1` respecto al bloque absorbido, como cabe esperar al incorporar dependencia temporal.

#### 5. Verificación y límites

- Ruff con los selectores históricos, compilación Python 3.14.7 y **12/12 suites** en verde, incluida la nueva regresión. Matriz V01–V58 sin cambios: 49/58, nueve parciales.
- No se han modificado la revisión activa, `output/bases/`, `publicacion.sqlite` ni las bases de `pruebas/`. Los productos nuevos se escribieron en `pruebas/T163/` y en un directorio aislado del sistema.
- Siguen abiertos, por decisión o por datos: intervalos de confianza explícitos, fecha sin hora (V58), acumulación de covarianza en una sola pasada, acreditación individual de casos V y, sobre todo, la población definitiva y el recorrido a escala. La elección de 5 rezagos en `r_1` y 20 en los horizontes largos (T164) es una convención declarada, no una selección por resultado.

<a id="informe-T164"></a>
### 16.11 Revisión metodológica de la regla D10 (T164)

### Revisión metodológica de la regla D10 · T164

23 de noviembre de 2026 · usuario: «quiero que revises esto a nivel metodológico» y, tras los hallazgos, «sí» a registrar T164, fijar 20 rezagos HAC para horizontes largos y añadir notas de transparencia.

**Veredicto:** el núcleo de la regla es metodológicamente defendible. El contraste es la suma de coeficientes exigida por el maestro; absorber efectos de empresa conserva el estimando y la varianza del bloque de interés; la conclusión del piloto es estable ante cambios de rezagos HAC. Se corrigen dos puntos: la longitud de rezagos para ventanas de 20 sesiones y una inconsistencia en la evidencia de sensibilidad generada en T163. Quedan documentadas como pendientes la validación externa del estimador HAC y la sensibilidad a críticos con pocos grupos.

#### 1. Comprobaciones realizadas

1. **Definición del contraste.** Las configuraciones de T161 y T163 usan `delta_positive=+0,01` y `delta_negative=+0,01`, por lo que el estadístico es `0,01(β_P + β_N)`: la suma de coeficientes que prescribe el maestro (línea 119), no una diferencia. El maestro (línea 127) exige además que las escalas de ambas polaridades sean comparables, condición ya declarada en el protocolo.
2. **Equivalencia de la absorción.** Por Frisch–Waugh–Lovell, los coeficientes de `P`, `N` y `news_count` coinciden con los del modelo con dummies: en los tres horizontes de FinBERT la diferencia es cero a 8 decimales (`β_P = −0,00100649`, `β_N = −0,00110828` en `r_1`). La varianza del contraste con efectos absorbidos (`3,97e−10` en `r_1`) es idéntica a la del bloque `P`/`N` de la matriz original sin recortar; la versión con dummies y recorte PSD publicó `4,30e−10`. El recorte del espacio completo, no la absorción, es lo que altera la incertidumbre.
3. **Estabilidad del resultado HAC.** Con 5, 20 y 40 rezagos sobre el piloto, los p-valores ajustados de los tres horizontes permanecen en 1,000000. La varianza de `r_20` pasa de `2,39e−08` (5 rezagos) a `2,86e−08` (20) y `2,81e−08` (40): cambio del ~20 % sin consecuencia inferencial en esta muestra.
4. **Evidencia corregida.** El fichero `pruebas/T163/sensibilidad_covarianza.json` se generó originalmente con pesos `(+0,01, −0,01)`, inconsistentes con el backend. Se recalculó con `(+0,01, +0,01)`; los recuentos de autovalores y las conclusiones sobre PSD no cambian, y ahora la varianza del bloque absorbido reproduce exactamente la del bloque original.

#### 2. Hallazgos y disposición

| ID | Sev | Hallazgo | Disposición |
|---|---|---|---|
| REV-1-001 | ⚠ | `hac_lags=5` no cubre el solapamiento de ~20 sesiones que motivaba el HAC. | **Corregido.** `hac_lags_long=20` para `r_20`/`r_1_20`; `r_1` conserva 5. Registrado en `hac_lags` por objetivo y en la plantilla. |
| REV-1-002 | ⚠ | Estimador HAC propio, similar pero no idéntico a Driscoll–Kraay; escala `G/(G−1)·(n−1)/(n−k)`. | **Pendiente.** Cotejar con implementación canónica sobre DGP sintético antes del panel definitivo. Se usa solo como sensibilidad, nunca como contraste principal. |
| REV-1-003 | ⚠ | Mantener `k=33` tras absorber requiere justificación escrita. | **Documentado.** El estimando sigue siendo el modelo de 33 parámetros; la corrección conservadora coincide con T161 y se declara en el maestro 15.26.33. |
| REV-1-004 | ⚠ | Inferencia normal con 30–50 grupos: críticos asintóticos optimistas. | **Pendiente.** Añadir como sensibilidad preespecificada bootstrap wild de clúster o críticos `t(G−1)`. |
| REV-1-005 | ⚠ | Preespecificación formulada después del piloto. | **Documentado.** Se declara explícitamente que se fijó para el panel definitivo tras T161/T163. |
| REV-1-006 | ⚠ | Signos esperados no siempre cumplidos: en FinBERT `r_1`, `β_P` y `β_N` son ambos negativos. | **Documentado.** La interpretación de la suma como asimetría se condiciona a `expected_signs`, campo ya publicado en cada ajuste. |
| REV-1-007 | 🟢 | Las sensibilidades podrían usarse para elegir el mejor resultado. | **Documentado.** La regla establece que manda el contraste principal; las sensibilidades solo califican la robustez. |
| REV-1-008 | 🟢 | Tolerancia relativa `1e-10·max|λ|` sin análisis de sensibilidad. | **Documentado.** Se publican escala, tolerancia y autovalor mínimo; variar el umbral queda como comprobación accesoria. |
| REV-1-009 | 🟢 | Riesgo de reutilizar variables desmedias en predicción. | **Documentado.** La absorción es solo para inferencia D10; Ridge (T159) usa puntuaciones crudas. |

#### 3. Cambios aplicados

- `backend.py`: `hac_lags_long` con valor por defecto 20, validación de ambos parámetros, selección por objetivo (`5` en `r_1`, `20` en `r_20`/`r_1_20`) y registro del valor efectivo en cada ajuste.
- Plantilla `p10_config.json`: nuevos campos y texto de regla que explicita cuál contraste manda.
- Regresión `_verificar_covarianza_t163`: comprueba que un ajuste con dos horizontes aplica 3 y 20 rezagos respectivamente.
- Evidencia `pruebas/T163/`: `hac.json` y sus informes/matrices regenerados con la regla vigente; `sensibilidad_covarianza.json` recalculado con el contraste correcto.
- Documentación: maestro 15.26.33, JSON 0.1.127, diario T164 y `AGENTS.md`. Nota de actualización en `maestro §16.10`.

#### 4. Resultado tras el cambio

HAC sobre el piloto con la regla definitiva: `r_1` con 5 rezagos, varianza `8,75e−10`, p ajustado 1,000000; `r_20` y `r_1_20` con 20 rezagos, varianzas `2,86e−08` y `2,95e−08`, p ajustado 1,000000; cero autovalores negativos en los tres. La conclusión exploratoria no cambia.

#### 5. Estado de la verificación

Ruff con selectores históricos, compilación y doce suites internas: en verde. Matriz V01–V58: 49/58 con nueve parciales. Sin escrituras en la base de T157, la revisión activa ni las bases operativas. Los dos hallazgos pendientes (REV-1-002 y REV-1-004) no bloquean la ejecución exploratoria, pero deben resolverse antes de presentar la inferencia del panel definitivo como resultado científico.

<a id="informe-T165"></a>
### 16.12 Cierre de los dos hallazgos pendientes de T164 (T165)

### Cierre de los dos hallazgos pendientes de T164 · T165

23 de noviembre de 2026 · usuario: «adelante» a los dos tasks declarados en `maestro §16.11`: cotejo del HAC con una implementación canónica y sensibilidad con críticos por clúster.

**Resultado:** ambos quedan resueltos. El estimador HAC del backend es congruente con Driscoll–Kraay de `linearmodels` en tres diseños sintéticos; la única diferencia es un factor de corrección por muestra finita, documentado. La referencia `t(G−1)` está implementada sin dependencias nuevas, verificada contra SciPy y aplicada al piloto sin cambiar la conclusión.

#### 1. Cotejo HAC frente a Driscoll–Kraay

DGP sintético con efectos de empresa, AR(1) en los residuos y choque común por fecha; estimación con efectos de empresa absorbidos, kernel de Bartlett y rezagos declarados. Referencia: `linearmodels 7.1`, `PanelOLS(..., cov_type="kernel", kernel="bartlett", bandwidth=L)`.

| Empresas × fechas | Rezagos | Coefficientes: máx. diferencia | Ratio de covarianzas | Desviación máx. del ratio | Mín. autovalor ref / backend |
|---|---:|---:|---:|---:|---:|
| 8 × 60 | 5 | 1,7e−16 | 1,14047619 | 2,3e−14 | 1,87e−07 / 2,13e−07 |
| 12 × 40 | 10 | 3,3e−16 | 1,08863636 | 3,6e−14 | 9,29e−08 / 1,01e−07 |
| 6 × 80 | 20 | 3,3e−16 | 1,19750000 | 7,8e−13 | 5,08e−08 / 6,08e−08 |

El ratio es **constante entre todos los elementos** de cada matriz (desviación < 1e−12), por lo que ambos estimadores son la misma forma con distinta escala. La relación exacta es:

> `cov_backend = cov_DK × [G/(G−1)] × [(n−1)/n]`

donde `G` es el número de empresas y `n` el de observaciones. El factor adicional es la corrección conservadora de muestra finita ya aplicada por los estimadores agrupados del backend; tiende a 1 al crecer `G`. Se conserva y se declara explícitamente para que la inferencia definitiva informe de qué escala usa. Evidencia: `pruebas/T165/dk_comparacion.json`.

#### 2. Críticos t por clúster

Se implementó `_beta_incompleta_regularizada` (fracción continua de Numerical Recipes) y `_p_t_bilateral`, sin añadir SciPy a las dependencias del software. Verificación contra `scipy.stats.t`: coincidencia a 12 decimales en `t = 0,277; 2,04523; 2,26216; 1,0; 5,0` con 9–49 grados de libertad. Regresiones en `_verificar_metodo_t165()`: p bilateral, colas simples y p mayor que con normal.

`contraste_lineal` acepta `reference_distribution="t_clusters"` con `df_clusters = min(G_empresa, G_fecha) − 1`, y publica la distribución y los grados de libertad en `psd_diagnostics`. La plantilla nueva `p10_t_config.json` ofrece la sensibilidad C con `t_clusters`; la regla sigue siendo: manda el contraste principal normal, las sensibilidades solo califican.

Sobre el piloto FinBERT con `df = 29`:

| Objetivo | p normal | p t | p t ajustado (Bonferroni) |
|---|---:|---:|---:|
| `r_1` | 0,288270 | 0,297033 | 0,891100 |
| `r_20` | 0,753619 | 0,755865 | 1,000000 |
| `r_1_20` | 0,630602 | 0,634210 | 1,000000 |

Ningún horizonte rechaza simetría. Evidencia: `pruebas/T165/t.json` y `t_analisis_asociaciones.json`.

#### 3. Cambios y verificación

- `backend.py`: helpers beta/t, parámetros `reference_distribution` y `df_clusters` en el contraste, validación en `analizar_asociaciones`, diagnóstico con distribución y grados de libertad, plantilla `p10_t_config.json` y dos regresiones nuevas.
- Sin dependencias nuevas en los metadatos PEP 723. `linearmodels`, `pandas` y `scipy` se usaron solo en entornos efímeros de verificación, no en el software.
- Evidencia en `pruebas/T165/`, sin escrituras en la base del piloto ni en las bases operativas.
- Documentación: maestro 15.26.34, JSON 0.1.128, diario T165 y `AGENTS.md`.

Con estos dos hallazgos cerrados, la regla de inferencia queda completa para la ejecución definitiva: contraste principal, tres sensibilidades declaradas y diagnósticos trazables. Siguen pendientes la población de 50 empresas, los intervalos de confianza explícitos, la fecha sin hora (V58) y el recorrido a escala.

<a id="informe-T166"></a>
### 16.13 Revisión técnica con Superpowers (T166)

### Revisión técnica con Superpowers · T166

24 de noviembre de 2026 · Código revisado `273dc7e5a4c5b74c4e38e030dd8ac69b801a332f` · Cambios recientes desde `6dad7da`.

Actualización T167. Los hallazgos reproducidos se corrigieron en el código. El maestro 15.26.36 y el diario T167 registran las correcciones y sus comprobaciones.

En T166 el proyecto ya tenía un piloto de 30 empresas y el protocolo aprobado para el estudio de 50 empresas en 2010–2019. Se reprodujeron dos defectos prioritarios. El HAC aplicaba rezagos a fechas fuera de orden, y la publicación podía activar una revisión que omitía transacciones confirmadas de DuckDB.

#### Hallazgos

| Prioridad | Ubicación | Evidencia e impacto |
|---|---|---|
| P1 | `software/backend.py:4804` y `:4927` | **Rezagos HAC fuera de orden.** El SQL ordena por empresa y fecha. Los códigos de fecha se asignan por primera aparición, por lo que una fecha que falta en la primera empresa puede quedar detrás de fechas posteriores. En un panel sintético de siete observaciones, permutar filas dejó los coeficientes iguales y cambió la varianza de una pendiente de 0,009060 a 0,014154. El piloto tiene 29 retrocesos en el orden de sus 1.080 fechas observadas. Ordenar globalmente antes de aplicar los rezagos y verificar la invariancia frente a permutaciones en un panel no balanceado. |
| P1 | `software/backend.py:4014` | **La publicación puede perder cambios confirmados en el WAL.** Un subproceso confirmó una segunda cotización y terminó dejando un WAL recuperable en la copia de trabajo. La publicación `calendar` activó una hija con una cotización. Reabrir la copia de trabajo recuperó las dos. Crear un snapshot coherente con DuckDB o bloquear la publicación de una copia con WAL hasta verificar su recuperación. Revisar los otros puntos de copia física. |
| P2 | `software/backend.py:4027–4043` | **El control de publicación acepta productos no utilizables.** Se activó una hija `measurement` con puntuación de una noticia y empresa inexistentes. La misma guarda bloqueó una medición LM válida con dos titulares puntuados por el productor y sin vínculos aceptados. En `panel`, se activaron tanto una copia sin `scientific_panels` como otra con sesiones modificadas tras construir el panel. El consumidor rechazó ambas con `E_CONFIG_PENDING` y `E_REVISION_STALE`, respectivamente. Verificar la relación entre fuente, mediciones, proyecciones y panel vigente antes de activar. |
| P2 | `software/backend.py:3866`, `:3920` y `:4383` | **Importaciones destructivas con insumos incompletos.** Un CSV de sesiones con una fila válida cuyo titular carece de vínculo aceptado borró `mapping_v1` y terminó con cero filas. Un CSV de cobertura con solo cabecera borró una revisión previa. Un CSV de precios con una fila corta sustituyó la revisión anterior y guardó `close=NULL`. Validar cardinalidad efectiva y estructura antes de reemplazar la revisión. |
| P2 | `software/backend.py:4539`, `:4613` y `:4389` | **Lecturas, commit e informe pueden discrepar.** Al intercalar una actualización de cotización antes de `BEGIN`, el panel guardó `r_1=0,05` y la huella del nuevo cierre, que corresponde a `r_1=0,20`. Una cancelación al empezar a guardar el informe dejó dos filas confirmadas y ningún manifiesto. Reusar el destino al importar cobertura cambió la revisión de `complete` a `gap` antes de fallar por informe existente. Usar una sola transacción de lectura y escritura para el panel y definir un punto de confirmación coherente con el informe y la cancelación. |
| P2 | `software/backend.py:5221` y `:5272–5285` | **Ridge deriva la frontera de purga de las filas completas de prueba.** En seis sesiones, convertir únicamente el `r_20` del 2 de enero de 2018 a NULL en ambos paneles evitó purgar el 29 de diciembre de 2017 en validación y cambió la lambda LM seleccionada de 0,01 a 100. Afecta a los horizontes largos admitidos por el software. El corte debe venir de las sesiones y fechas fijadas antes de observar la disponibilidad de las etiquetas. |
| P2 | `software/backend.py:5216` y `:5256` | **D11 permite ejecutar un estudio fuera de 2010–2019.** La ruta `r_1` con los cortes de T159 y un panel que acaba el 2 de enero de 2020 devuelve `complete` y usa esa fecha en prueba. La plantilla de panel termina en 2019. La salida etiquetada `study` debe comprobar la compatibilidad con el panel y el periodo definitivos. |
| P2 | `software/backend.py:4980–4996` | **La salida bloqueada de D10 pierde el diagnóstico PSD.** Con 30 empresas, 150 filas, diseño de rango 3 y covarianza two-way absorbida, el autovalor mínimo fue −0,009403. La CLI salió con código 2 y `E_MATRIX_SINGULAR` sin informe ni matrices. El bloqueo es el previsto. Falta conservar los autovalores y la varianza original del contraste, junto con la identidad del ajuste bloqueado. |
| P3 | `software/backend.py:5030` y `software/frontend.py:1369` | **Textos que contradicen la ejecución.** El informe de la sensibilidad `t_clusters` declara una referencia normal en `limitations`. Los diálogos de resultados conservan un título FinBERT al consultar o exportar LM. |

#### Revisión del HAC en el piloto

Se usaron las matrices de FinBERT archivadas en T163. Se conservaron filas, covariables, respuesta, corrección por muestra finita e incrementos del contraste. Se cambió únicamente el orden de las fechas observadas.

| Objetivo | Varianza HAC publicada | Varianza HAC en orden cronológico | p ajustado tras ordenar |
|---|---:|---:|---:|
| `r_1` | 8,7530420e−10 | 8,5955420e−10 | 1 |
| `r_20` | 2,8588580e−8 | 2,5929808e−8 | 1 |
| `r_1_20` | 2,9487883e−8 | 2,7657365e−8 | 1 |

Las sensibilidades HAC del piloto siguen sin rechazar simetría. T165 contrastó diseños balanceados donde el orden defectuoso coincide con el cronológico. En las 1.491 filas no balanceadas del piloto, se repitió el cotejo con `linearmodels 7.1` y la corrección T165. La matriz de `r_20` difiere hasta 1,40e−5 por elemento con el orden actual y converge a una diferencia máxima de 2,30e−19 con el orden cronológico.

En las 2.516 sesiones oficiales XNYS de 2010–2019 faltan observaciones elegibles para todas las empresas en 1.436 fechas. Al mantener esas posiciones en el cálculo de rezagos y situar un vector de contribuciones nulo en las sesiones sin filas, la varianza de `r_20` es 2,4535433e−8. La elección del índice temporal importa si los rezagos se interpretan como sesiones XNYS. Los datos del piloto quedan como evidencia exploratoria.

#### Comprobaciones y alcance

- Revisión independiente del análisis D10, la integridad de datos y el flujo Ridge/CLI/interfaz con Superpowers. Las reproducciones de escritura se ejecutaron en bases sintéticas aisladas. Las lecturas del piloto usaron artefactos archivados o una conexión de solo lectura. El código y las bases operativas permanecen intactos.
- En Python 3.14.7, con DuckDB 2.0.0 y NumPy 2.5.5, pasaron la compilación y los callbacks de interfaz. Ruff 0.16.6 pasó con `E9,F63,F7,F82,F841,B023`. CustomTkinter avisó de que usó el método gráfico de respaldo. La revisión visual interactiva queda pendiente.
- La matriz de aceptación devolvió `incomplete` y salida 2, con 49 aprobados y nueve parciales: V10, V23, V24, V33, V37, V41, V42, V52 y V58. Pasaron 11 suites y los tres grupos de aceptación en el sandbox. `fuente` obtuvo `E_PUBLISH`, un enlace duro mínimo reprodujo `PermissionError` con WinError 5 y el reintento de la suite fuera del sandbox pasó. El informe original conserva el fallo del primer intento.
- El contraste principal y la variante t se ejecutaron sobre el piloto, con p ajustados de 0,864809 y 0,891100 en `r_1`. Un cotejo adicional con SciPy en 9.801 puntos dio un error absoluto máximo de 3,09e−12 en la distribución t. Siguen pendientes los intervalos explícitos y la fecha sin hora de V58, registrados previamente.
- Evidencia local en `pruebas/T166/aceptacion/` y `pruebas/T166/hac_orden.json`. La aceptación sintética y el piloto no cubren la población definitiva, su adquisición, la inferencia con modelos sobre esa población ni la prueba de capacidad a escala.

<a id="informe-T174"></a>
### 16.14 Revisión del proyecto, lógica, matemáticas y respaldo documental (T174)

### Revisión del proyecto, lógica, matemáticas y respaldo documental — T174

25 de noviembre de 2026. Petición: “revisa el proyecto, la lógica, las matemáticas y las posibles alucinaciones”.

Revisado el árbol de trabajo sobre `aa7215a`, con los cambios locales T168–T173. SHA256 de `software/backend.py`: `f6d47a3e7f1ac4d861f1d03799eab167d1c6d1e0d19e7e566b8893a3f79da13c`. Se contrastaron maestro, protocolo aprobado, diario, código y artefactos archivados. Tres revisores independientes cubrieron matemáticas, población/trazabilidad y flujo de datos. La coordinación ejecutó las suites y volvió a comprobar los precios y el inventario documental.

La revisión encuentra dos problemas prioritarios de integridad/acreditación y tres defectos de ejecución o comparación. No se acredita un error nuevo en las fórmulas numéricas contrastadas. El análisis definitivo sigue pendiente; esta revisión no certifica la elegibilidad histórica de las 50 empresas ni la precisión de FinBERT.

#### Hallazgos

##### 1. P1 — El traslado de la raíz permite escribir sobre revisiones publicadas

En `software/backend.py:6365–6379` (referencia de la revisión original), la lógica de protección comparaba rutas de forma insuficiente frente a copias/movimientos del árbol. Se documentó que copiar la raíz sin reubicar el registro asociado podía dejar una copia publicada fuera de la protección.

**Corrección propuesta (en T174):** reconocer identidad de revisión y ubicación dentro del registro trasladado, además de rutas originales; bloquear escrituras mientras la reubicación no esté validada. Ver artefactos en `pruebas/T174/flujo/` y `resultado_inmutabilidad_traslado.json` según conste.

##### 2. P1 documental — El cierre histórico T173 excede la evidencia archivada

El preparador de expedientes podía crear fichas propias y marcar identidad como verificada en ciertos flujos históricos, mientras que el cierre de producción verifica existencia y huellas de archivos citados pero no sustituye la lectura/acreditación de fuentes primarias. El inventario de elegibles incluía PDFs de años concretos y otros intentos pendientes; la presencia de un PDF no certifica por sí sola todos los hechos requeridos (identidad, domicilio, clase, continuidad, etc.).

**No se ha demostrado que afirmaciones históricas sean falsas.** Se demuestra que el archivo local no basta para reproducir la acreditación proclamada sin fuentes primarias verificables y pasajes localizados.

**Corrección propuesta:** tratar el cierre T173 como selección técnica pendiente de reacreditación documental; archivar fuentes primarias y pasajes justificativos; reejecutar el cierre si cambia algún dictamen.

##### 3. P2 — El manifiesto congelado no se puede ejecutar desde la ubicación actual

`pruebas/T173/cierre-validado/poblacion_congelada.json` contenía rutas absolutas de otra máquina/ruta. Referencias a base con calendario, precios congelados o LM podían no existir en la ruta actual; al resolver con `strict=True` el lanzador fallaba. No se ejecutó el estudio completo en esa comprobación.

**Corrección propuesta:** resolución reproducible de rutas trasladadas con verificación de huellas y registro de publicación; no editar rutas silenciosamente.

##### 4. P2 — D10 no garantiza la misma muestra entre LM y FinBERT

El filtro de muestra común debía intersectar claves elegibles entre mediciones y horizontes comparados (según diseño del estudio). Se identificó riesgo de comparar conjuntos distintos si no se congelaba la intersección adecuada; Ridge sí realizaba intersección en el flujo revisado. Cuantificación en población real pendiente en ese momento.

**Corrección propuesta:** congelar claves comunes de ambas mediciones y horizontes comparados, conservar pertenencia y publicar pérdidas por motivo.

##### 5. P2 — El cierre comprueba presencia de SPY, pero no su cobertura suficiente

La comprobación de presencia de `SPY` era insuficiente si no se verificaba cobertura/extremos frente al calendario requerido. El defecto no invalidaba series reales con cobertura completa, pero sí la lógica de “completo” si se usaba mal.

**Corrección propuesta:** definir y verificar cobertura y extremos necesarios de SPY antes de declarar cierre completo.

#### Matemáticas, datos y pruebas contrastados (resumen)
- Coincidencias reportadas en reconstrucciones independientes para OLS/covarianza agrupada en dos vías, Ridge centrado/escalado y distribución t en grados de libertad pequeños del diseño sintético. No equivale a validez inferencial del estudio observacional completo.
- Suites y grupos mencionados en la revisión original pasaron en ese contexto (doce suites, tres grupos específicos y callbacks de interfaz según texto original); Ruff y compilación sintáctica indicados en verde. `fuente` falló en sandbox por `E_PUBLISH` en esa ejecución; no se extrapoló a producción sin más pruebas.
- Reproducción de 131.478 filas de precios desde JSON archivados con verificación de consistencia reportada (sin discrepancias en los campos contrastados en esa comprobación), como trazabilidad de transformación.

#### Afirmaciones que siguen sin acreditarse
No hay resultados definitivos del FNSPID completo, precisión medida de FinBERT contra etiquetas independientes certificada en ese cierre, ni certificación causal. Limitaciones metodológicas declaradas (ventanas solapadas, pocos grupos, selección por disponibilidad, recursos lingǜísticos posteriores al periodo, etc.) siguen vigentes.

#### Resultado y archivos
No se cambió código de producción en la intervención descrita, no se alteraron bases reales ni la población congelada, y no se hizo commit/push en ese momento. Quedaron pendientes las correcciones/reacreditaciones indicadas antes de presentar el recorrido definitivo como validado.

<a id="informe-T175"></a>
### 16.15 Resumen de estado del proyecto (T175)

### Resumen de estado del proyecto (T175)

Fecha de referencia: 26 de noviembre de 2026. Documento generado como apoyo de lectura (sin sustituir `DOCUMENTO_MAESTRO.md`, `DIARIO_IA.md` ni `ESPECIFICACIONES_TECNICAS.json`).

#### Estado general (según AGENTS.md, actualización T175)
- Controles de originales/pasajes históricos implementados.
- Cierre parcial bloqueado: primera tanda de 61 con 1 elegible documental, 7 excluidas y 53 pendientes de integrar/acreditar.
- Corregidas y probadas (según registro): protección tras traslado, cobertura SPY y muestra común D10 entre métodos en el ámbito indicado.
- `T173` se conserva como referencia; la población definitiva, la revisión/validación global y el análisis definitivo siguen pendientes.

#### Contexto inmediato (T174, 25 de noviembre de 2026)
Revisión integral documentada en `maestro §16.14` (resumen):
- Hallazgos principales reportados: protección de revisiones tras traslado; acreditación histórica de T173 incompleta respecto a evidencia archivada; manifiesto/rutas congeladas en ubicaciones previas; necesidad de muestra común D10 entre LM y FinBERT en el flujo comparado; cobertura SPY insuficiente en la comprobación de cierre.
- En ese momento se reportaron: reproducción de precios desde originales archivados (trazabilidad/consistencia), suites y grupos indicados en verde en ese contexto, y limitaciones claras (sin certificación de elegibilidad histórica completa, sin resultados definitivos del estudio a escala, etc.).

#### Qué está en marcha / pendiente (alto nivel)
- Acreditación documental e histórica de la población/cierre (T173 y siguientes).
- Validación global y análisis definitivo (incluye decisiones pendientes sobre población, rutas/manifiestos reproducibles, inferencia D10 según iteraciones documentadas).
- Integridad operativa: cualquier flujo que copie/mueva árboles de trabajo debe preservar las garantías de inmutabilidad/publicación registradas en el proyecto.

#### Referencias clave
- `AGENTS.md` (estado actual y reglas)
- `DOCUMENTO_MAESTRO.md` (fuente principal)
- `maestro §16.14` (detalle de hallazgos T174)
- `DIARIO_IA.md`, `ESPECIFICACIONES_TECNICAS.json`

#### Nota
Este archivo existe para reducir ambigüedad por problemas de codificación en otros documentos al visualizarse en algunos entornos; el contenido debe cotejarse siempre con los documentos fuente.

<a id="informe-T176"></a>
### 16.16 Guía de expedientes históricos para el cierre de la población (T176)

### Guía de expedientes históricos para el cierre de la población (T176)

Documento de trabajo. No modifica el software ni los datos. Sirve para resolver las candidatas que quedaron `pending` en T175 sin rebajar la política `archived_passages_v1`.

#### 1. Regla de oro

Cada candidata pendiente se resuelve de **una** de estas dos formas, con documentos reales:

- **Elegible**: se acreditan cuatro atributos —identidad, instrumento, domicilio y continuidad— con originales archivados y pasajes literales.
- **Descarte**: se acreditan dos atributos —identidad y causa de exclusión—. Es más barato documentalmente y también desbloquea.

No hay tercera vía: no se omiten pendientes, no se aceptan fichas propias ni fotografías actuales como prueba del periodo, y no se reduce el número de 50 empresas. Se trabaja en orden de clasificación y se para en la elegible número 50. T173 se conserva como antecedente; el cierre nuevo va en una carpeta nueva.

#### 2. Estructura del fichero de expedientes

```json
{
  "companies": {
    "sec:0000123456": { "...": "expediente de esta candidata" }
  }
}
```

Las claves tienen que ser identificadores que aparezcan en `noticias_por_empresa.csv`. Puedes incluir solo las candidatas que hayas trabajado: las que falten siguen `pending` y seguirán bloqueando si están delante del corte.

#### 3. Campos de cada candidata

| Campo | Regla exacta |
|---|---|
| `identity_status` | `verified`, `rejected` o `pending`. |
| `ticker` | Debe ser uno de los tickers propuestos para esa empresa en `noticias_por_empresa_e_instrumento.csv`. |
| `domicile` | Literalmente `US` para admitir. |
| `instrument_kind` | Literalmente `common_stock` para admitir. |
| `price_status` | `complete`, `unavailable` o `pending`. Solo hace falta con precios CSV; con `--precios originales.json` se omite. |
| `identity_evidence` | Lista de referencias. Obligatoria si `identity_status` no es `pending`. |
| `continuity_evidence` | Lista de referencias. Obligatoria si la empresa tiene más de un ticker propuesto (cambio de símbolo). |
| `price_evidence` | Lista de referencias. Obligatoria solo en modo CSV de precios. |
| `reason` | Obligatorio cuando `identity_status` es `rejected`. Texto libre con la causa. |
| `historical_review` | Objeto descrito en el apartado 5. Obligatorio tanto para inclusiones como para descartes. |

 Una identidad `orig:*` no puede ser elegible mientras no se reconcilie con una identidad histórica catalogada.

##### Referencias a archivos

Todas las referencias (identidad, continuidad, precios y documentos de los pasajes) tienen esta forma:

```json
{
  "path": "originales/informe_anual_2013.pdf",
  "sha256": "64 caracteres hexadecimales"
}
```

- `path` es relativo al JSON de expedientes.
- `sha256` es del fichero archivado. Se acepta en mayúsculas, pero se guarda y se comprueba en minúsculas.
- El fichero debe existir y **no debe modificarse nunca** después del cierre: el lector vuelve a verificar huellas e instantes.

Para calcular la huella: `shasum -a 256 archivo` en macOS, `Get-FileHash archivo -Algorithm SHA256` en Windows.

#### 4. Los atributos que hay que acreditar

| Resultado buscado | Atributos obligatorios en `claims` |
|---|---|
| Elegible | `identity`, `instrument`, `domicile`, `continuity` |
| Descarte (`identity_status: rejected`) | `identity`, `exclusion` |

Cualquier atributo que falte deja la candidata en `pending` con el código `...:historical_claim_missing`.

#### 5. El objeto `historical_review`

```json
{
  "schema_version": 1,
  "study_period": ["2010-01-01", "2019-12-31"],
  "assessed_by": "nombre o identificador de quien realizó la evaluación",
  "assessed_at": "2026-11-26",
  "claims": [ ]
}
```

- `study_period` debe ser exactamente `["2010-01-01", "2019-12-31"]`.
- `assessed_at` es una fecha ISO.
- `claims` no puede estar vacío.

##### Cada `claim`

```json
{
  "attribute": "identity",
  "finding": "Afirmación concreta sobre el hecho documentado, de al menos 20 caracteres.",
  "period": ["2009-12-01", "2020-02-28"],
  "passages": [ ]
}
```

- `finding`: mínimo 20 caracteres. Debe decir *qué* se afirma, no solo «verificado».
- `period`: fechas ISO. Para una **elegible**, debe cubrir todo el estudio: desde `2010-01-01` o antes, hasta `2019-12-31` o después. Para un **descarte**, basta con que se solape con el estudio.
- `passages`: al menos uno.

##### Cada `passage`

```json
{
  "document": {
    "path": "originales/informe_anual_2013.pdf",
    "sha256": "...",
    "format": "pdf",
    "document_type": "annual_report",
    "document_date": "2014-03-15",
    "source_url": "https://www.sec.gov/Archives/..."
  },
  "locator": { "pdf_page": 12 },
  "quote": "Pasaje literal del documento, de al menos 20 caracteres."
}
```

Reglas:

- `format`: solo `pdf` o `html`.
- `document_type`: solo `annual_report`, `regulatory_filing`, `issuer_release`, `exchange_notice` o `fund_prospectus`.
- `source_url`: URL `http://` o `https://` real.
- `document_date`: fecha ISO. El código la comprueba como fecha, pero **no verifica que caiga dentro del periodo declarado**: esa es una decisión de lectura (apartado 8).
- `locator` para PDF: `{"pdf_page": 12}` (o `{"page": 12}`). La página debe existir y ser entera ≥ 1.
- `locator` para HTML: `{"section": "Título o epígrafe visible"}`. La sección debe aparecer literalmente en el texto visible.
- `quote`: mínimo 20 caracteres y debe aparecer **literalmente** en el texto extraído. Se normaliza con NFKC y colapsando espacios, así que los saltos de línea no importan, pero sí las palabras y los signos.

Extracción: en PDF se lee solo la página indicada con `pypdf`; en HTML se eliminan `script` y `style` y se lee el texto visible.

#### 6. Plantilla: candidata elegible

Ilustrativa; el pasaje tiene que ser real y estar en el original archivado.

```json
"sec:0000123456": {
  "identity_status": "verified",
  "ticker": "DUK",
  "domicile": "US",
  "instrument_kind": "common_stock",
  "identity_evidence": [
    { "path": "originales/10k_2012.pdf", "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa" }
  ],
  "continuity_evidence": [
    { "path": "originales/cambio_simbulo_2015.pdf", "sha256": "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb" }
  ],
  "historical_review": {
    "schema_version": 1,
    "study_period": ["2010-01-01", "2019-12-31"],
    "assessed_by": "evaluador documental",
    "assessed_at": "2026-11-26",
    "claims": [
      {
        "attribute": "identity",
        "finding": "El emisor es la misma persona jurídica durante todo el periodo 2010-2019.",
        "period": ["2010-01-01", "2019-12-31"],
        "passages": [
          {
            "document": {
              "path": "originales/10k_2012.pdf",
              "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
              "format": "pdf",
              "document_type": "annual_report",
              "document_date": "2013-02-28",
              "source_url": "https://www.sec.gov/Archives/ejemplo10k2012.htm"
            },
            "locator": { "pdf_page": 3 },
            "quote": "The registrant was incorporated under the laws of the State of Delaware and has continued as the same reporting entity."
          }
        ]
      }
    ]
  }
}
```

En la práctica repite la estructura de `claims` para `instrument`, `domicile` y `continuity`. Puedes reutilizar el mismo documento con páginas o secciones distintas si de verdad contiene cada pasaje.

#### 7. Plantilla: candidata descartada

```json
"sec:0000999999": {
  "identity_status": "rejected",
  "reason": "Instrumento canadiense, no acción ordinaria estadounidense negociada en XNYS.",
  "identity_evidence": [
    { "path": "originales/notice_canada.pdf", "sha256": "cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc" }
  ],
  "historical_review": {
    "schema_version": 1,
    "study_period": ["2010-01-01", "2019-12-31"],
    "assessed_by": "evaluador documental",
    "assessed_at": "2026-11-26",
    "claims": [
      {
        "attribute": "identity",
        "finding": "La identidad consultada corresponde a un emisor no estadounidense durante el periodo de estudio.",
        "period": ["2010-01-01", "2019-12-31"],
        "passages": [
          {
            "document": {
              "path": "originales/notice_canada.pdf",
              "sha256": "cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc",
              "format": "pdf",
              "document_type": "exchange_notice",
              "document_date": "2011-06-01",
              "source_url": "https://www.tsx.com/aviso-ejemplo"
            },
            "locator": { "pdf_page": 1 },
            "quote": "Copiar aquí el pasaje literal del aviso que identifica al emisor y su domicilio."
          }
        ]
      },
      {
        "attribute": "exclusion",
        "finding": "El instrumento es una clase de acción canadiense y no cumple la regla D04.",
        "period": ["2010-01-01", "2019-12-31"],
        "passages": [
          {
            "document": {
              "path": "originales/notice_canada.pdf",
              "sha256": "cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc",
              "format": "pdf",
              "document_type": "exchange_notice",
              "document_date": "2011-06-01",
              "source_url": "https://www.tsx.com/aviso-ejemplo"
            },
            "locator": { "pdf_page": 2 },
            "quote": "Copiar aquí el pasaje literal que describe la clase de instrumento y su mercado."
          }
        ]
      }
    ]
  }
}
```

#### 8. Reglas de lectura fijadas antes de ver resultados

Decisión A de T176, preespecificada el 26 de noviembre de 2026:

1. Un documento actual o una ficha generada por nosotros **no acredita por sí solo** un hecho de 2010–2019. El `finding` debe afirmar explícitamente que el hecho se mantuvo en ese periodo y el pasaje debe ser compatible con esa afirmación.
2. `assessed_by` y `assessed_at` registran quién realizó el juicio documental. No constituyen certificación externa.
3. Si un pasaje procede de un documento posterior a 2019, el `finding` debe apoyarse en que el documento describe una situación anterior o continuada, y así declararlo. Si no puede afirmarse, la candidata queda pendiente o se descarta con causa documentada.
4. No se usan rendimientos, p-values ni resultados del análisis para decidir inclusiones o exclusiones.
5. El orden lo da `noticias_por_empresa.csv` (noticias canónicas descendentes, desempate por ID). El trabajo se detiene en la elegible 50.
6. Ante duda entre incluir y excluir, se documenta la duda y se deja `pending`; no se rellena con una suposición.

#### 9. Errores frecuentes del validador

| Código en `historical_validation.missing` | Causa | Arreglo |
|---|---|---|
| `historical_review_missing_or_invalid` | Falta `historical_review`, o `schema_version`/`study_period`/autor no son válidos | Copiar la estructura del apartado 5 |
| `historical_assessment_date_invalid` | `assessed_at` no es fecha ISO | Corregir la fecha |
| `historical_claims_missing` | `claims` vacío o ausente | Añadir los atributos obligatorios |
| `historical_claim_invalid` | `attribute` fuera de la lista permitida | Usar solo los nombres del apartado 4 |
| `attribute:historical_period_or_finding_incomplete` | Periodo no cubre 2010–2019, o `finding` demasiado corto | Ampliar periodo y redactar el hallazgo |
| `attribute:archived_passages_missing` | No hay pasajes | Añadir al menos uno |
| `attribute:primary_document_or_locator_missing` | Formato, tipo, URL o localizador inválidos | Revisar los valores permitidos |
| `attribute:document_date_missing` | Falta `document_date` | Añadir fecha ISO |
| `attribute:primary_document_not_archived` | El fichero no está donde dice `path` | Archivarlo y calcular su SHA-256 |
| `attribute:page_invalid` | Página no entera o fuera del PDF | Corregir `pdf_page` |
| `attribute:passage_not_found_in_original` | La cita no aparece en el texto extraído | Copiar el pasaje literal de esa página/sección |
| `attribute:historical_claim_missing` | Falta alguno de los atributos obligatorios | Añadir la reclamación que falta |

Motivos que aparecen en `reviews[].reason` del informe de cierre:

`historical_evidence_pending`, `identity_pending`, `not_us_common_stock`, `historical_ticker_not_reconciled`, `instrument_continuity_pending`, `price_verification_pending`, `coverage_below_95_percent`, `price_series_unavailable`, `historical_identity_not_reconciled`.

Bloqueadores del cierre: `unresolved_higher_ranked_candidates`, `fewer_than_50_eligible_companies`, `spy_coverage_below_95_percent`.

#### 10. Flujo de trabajo por candidata

1. Localizar un original histórico admisible (informe anual, presentación regulatoria, comunicado del emisor, aviso de bolsa o folleto) con URL y fecha.
2. Guardar el fichero en la carpeta de originales y calcular su SHA-256.
3. Copiar un pasaje literal de al menos 20 caracteres de la página o sección indicada.
4. Redactar el `finding` con el periodo que cubra 2010–2019.
5. Completar los campos de identidad, ticker, domicilio y clase de instrumento; o, si es descarte, `reason` y los atributos `identity` y `exclusion`.
6. Añadir la entrada al JSON de expedientes.
7. Ejecutar `cerrar-poblacion` en una carpeta nueva y revisar en el informe `reviews[].reason` y `reviews[].historical_validation.missing`.

#### 11. Prevalidador sin DuckDB

`software/backend.py` incluye el comando `verificar-expedientes`. Revisa expedientes, originales y pasajes sin abrir DuckDB, sin precios y sin `transformers`; no sustituye al cierre definitivo.

```bash
uv run software/backend.py verificar-expedientes expedientes.json \
  --salida preflight.json \
  --ranking /ruta/al/ranking_manifest.json
```

`--ranking` es opcional pero recomendable: si se indica, comprueba que los identificadores y tickers del expediente existen en la clasificación y verifica las huellas de `noticias_por_empresa.csv` y `noticias_por_empresa_e_instrumento.csv`. Sin él, el preflighter solo valida la documentación.

El informe `preflight.json` contiene:

- `status: complete` si no queda ninguna candidata pendiente; `blocked` si queda alguna. El comando devuelve código de salida 2 cuando está `blocked`.
- `counts`: `ready_to_include`, `ready_to_exclude` y `pending`.
- `candidates[id].status`: `ready_to_include`, `ready_to_exclude` o `pending`.
- `candidates[id].missing`: motivos concretos, incluidos los del validador histórico.
- `candidates[id].errors`: errores de lectura o de huella de originales.

El preflighter **no comprueba** cobertura XNYS, suficiencia de 50 empresas, SPY, cruzamiento de paneles ni consistencia de la base con calendario. Esos controles siguen siendo exclusivos de `cerrar-poblacion`.

#### 12. Plantilla de seguimiento

| Rango | ID | Ticker | Decisión | Atributo pendiente | Documento local | SHA-256 (16 primeros) | Siguiente acción |
|---|---|---|---|---|---|---|---|
| 1 | sec:... | ... | pendiente | identity | — | — | Buscar 10-K 2012 |
| 2 | sec:... | ... | elegible | — | informes/10k.pdf | aaaa… | Ninguna |
| 3 | sec:... | ... | descarte | exclusion | avisos/noticia.pdf | cccc… | Verificar causa |

Esta tabla es de trabajo; no se incorpora al software ni al manifiesto congelado.

<a id="informe-T177"></a>
### 16.17 Resolución de candidatas y cierre de población (T177)

### Resolución de candidatas y cierre de población T177

26 de noviembre de 2026. Petición: «vamos a resolver las 53 candidatas».

Se resolvieron las 53 pendientes del cierre parcial T175. El prevalidador aplicado a las primeras 61 candidatas registra 52 con documentación de inclusión, 9 descartes documentales y cero pendientes. La prevalidación es documental: Nordstrom tiene identidad válida pero carece de serie en Yahoo.

El selector completo revisó 60 candidatas, excluyó 10 y congeló 50 sin bloqueos, con corte en LLY (puesto 60). DUK queda documentalmente elegible fuera del corte; no se elimina su expediente. Se verificaron 131.478 precios de 51 series con 2.578 sesiones comunes, sin duplicados y con apertura y cierre positivos.

Los dictámenes se basan en originales PDF/HTML, fuentes identificadas, SHA256, páginas/secciones y citas reproducidas por pypdf/HTMLParser. La coincidencia de identidad fiscal y clase en los informes extremos fundamenta una inferencia explícita de continuidad; no se presenta como auditoría externa diaria. Los cambios societarios requieren documentos adicionales. No se consultaron asociaciones o rendimientos del estudio para decidir la población.

#### Casos que requerían integración específica

- **BLK:** se acreditó el emisor histórico con los 10-K de 2010 y 2019; el informe 2024 se usa exclusivamente para reconciliar el catálogo nuevo con el canje automático de una acción por una. No sustituye la evidencia histórica del periodo.
- **CMCSA/CMCSK:** el instrumento elegido es CMCSA, clase A. El original de 2015 documenta la conversión de cada acción A Special CMCSK en una A; las clases no se equiparan antes del canje.
- **BHI/BHGE/BKR:** se contrastaron el original regulatorio y comunicado de 2010, el 10-K 2016, la consumación de 2017 y el 10-K 2019. Se documentan el canje 1:1, el dividendo especial de 17,50 USD, la declaración de predecessor issuer y el cambio BHGE a BKR. Corrige el dictamen provisional T173 que trataba la fecha del nuevo emisor como ruptura no reconciliada. La distribución extraordinaria consta también en el original Yahoo.
- **FB:** descartada por la IPO en mayo de 2012 declarada en el 10-K histórico; la acción pública no cubre todo el periodo.
- **EWJ:** descartada como ETF, identificado en el informe anual de iShares de 2014 adjunto al anuncio de 2015. No se utiliza una ficha actual para probar su naturaleza pasada.
- **JWN:** la identidad y la acción histórica se acreditan con formularios de ambos extremos. Se mantiene el descarte por indisponibilidad en Yahoo: ambos hosts devolvieron 404 con el error semántico «No data found, symbol may be delisted»; se conservan las respuestas originales y el anuncio oficial de retirada de 2025. El dictamen se limita al proveedor y fecha de comprobación, no a la inexistencia universal de precios históricos.

Respecto de la selección T173, entran BKR y salen DUK. La salida por corte no equivale a inelegibilidad. T173 y T175 se conservan intactas.

#### Balance por candidata

| Puesto | Tickers | Pendiente T175 | Estado documental | Resultado del cierre |
|---|---|---|---|---|
| 1 | JPM | Sí | ready_to_include | eligible |
| 2 | AAPL | Sí | ready_to_include | eligible |
| 3 | MS | Sí | ready_to_include | eligible |
| 4 | MCO | Sí | ready_to_include | eligible |
| 5 | GS | Sí | ready_to_include | eligible |
| 6 | BLK | Sí | ready_to_include | eligible |
| 7 | NOV | Sí | ready_to_include | eligible |
| 8 | C | Sí | ready_to_include | eligible |
| 9 | BAC | Sí | ready_to_include | eligible |
| 10 | IVZ | No | ready_to_exclude | excluded |
| 11 | MSFT | Sí | ready_to_include | eligible |
| 12 | BK | Sí | ready_to_include | eligible |
| 13 | AMZN | Sí | ready_to_include | eligible |
| 14 | WFC | Sí | ready_to_include | eligible |
| 15 | BA | Sí | ready_to_include | eligible |
| 16 | VZ | Sí | ready_to_include | eligible |
| 17 | FB | Sí | ready_to_exclude | excluded |
| 18 | T | Sí | ready_to_include | eligible |
| 19 | GPS | Sí | ready_to_include | eligible |
| 20 | MMM | Sí | ready_to_include | eligible |
| 21 | ORCL | Sí | ready_to_include | eligible |
| 22 | IBM | Sí | ready_to_include | eligible |
| 23 | INTC | Sí | ready_to_include | eligible |
| 24 | WMT | Sí | ready_to_include | eligible |
| 25 | PFE | Sí | ready_to_include | eligible |
| 26 | CSCO | Sí | ready_to_include | eligible |
| 27 | MDT | No | ready_to_exclude | excluded |
| 28 | NFLX | Sí | ready_to_include | eligible |
| 29 | KO | Sí | ready_to_include | eligible |
| 30 | MCD | Sí | ready_to_include | eligible |
| 31 | KR | Sí | ready_to_include | eligible |
| 32 | FDX | Sí | ready_to_include | eligible |
| 33 | CMCSA, CMCSK | Sí | ready_to_include | eligible |
| 34 | QCOM | Sí | ready_to_include | eligible |
| 35 | HD | Sí | ready_to_include | eligible |
| 36 | M | Sí | ready_to_include | eligible |
| 37 | HAL | Sí | ready_to_include | eligible |
| 38 | NVDA | Sí | ready_to_include | eligible |
| 39 | CI | No | ready_to_include | eligible |
| 40 | TWX | No | ready_to_exclude | excluded |
| 41 | JWN | Sí | ready_to_include | excluded |
| 42 | LMT | Sí | ready_to_include | eligible |
| 43 | SLB | No | ready_to_exclude | excluded |
| 44 | GILD | Sí | ready_to_include | eligible |
| 45 | MA | Sí | ready_to_include | eligible |
| 46 | WDC | Sí | ready_to_include | eligible |
| 47 | AXP | Sí | ready_to_include | eligible |
| 48 | AVGO | No | ready_to_exclude | excluded |
| 49 | EWJ | Sí | ready_to_exclude | excluded |
| 50 | MET | Sí | ready_to_include | eligible |
| 51 | BLL | Sí | ready_to_include | eligible |
| 52 | BSX | Sí | ready_to_include | eligible |
| 53 | TXN | Sí | ready_to_include | eligible |
| 54 | CRM | Sí | ready_to_include | eligible |
| 55 | BHGE, BHI, BKR | Sí | ready_to_include | eligible |
| 56 | MYL | No | ready_to_exclude | excluded |
| 57 | LEN | Sí | ready_to_include | eligible |
| 58 | PRGO | No | ready_to_exclude | excluded |
| 59 | BIIB | Sí | ready_to_include | eligible |
| 60 | LLY | Sí | ready_to_include | eligible |
| 61 | DUK | Sí | ready_to_include | eligible_beyond_cut |

#### Comprobaciones y límites

El lector `leer_poblacion_definitiva` aceptó el nuevo manifiesto y volvió a reproducir los dictámenes y huellas de originales. El selector recalculó cobertura y ajustes desde los JSON Yahoo conservados, incluido SPY. Las cifras de este informe provienen de `pruebas/T177/balance.json` y `verificacion_cierre.json`. Se inspeccionaron visualmente 18 páginas PDF de casos especiales, portadas con logotipos y formularios conjuntos. Los fallos HTTP y las páginas de navegación se distinguen de los originales útiles. No se certifica externamente la exactitud del proveedor, no se han ejecutado LM/FinBERT sobre la población definitiva ni el análisis científico y no se ha realizado una revisión humana independiente de estos dictámenes.

Artefactos: `pruebas/T177/dictamenes.json`, `expedientes.json`, `prevalidacion.json`, `balance.json`, `cierre-validado/poblacion_congelada.json` y `cierre-validado/revision_poblacion.json`. Los nuevos originales y sus registros de adquisición quedan en T177; las referencias reutilizadas conservan las ubicaciones T175.

<a id="informe-T178"></a>
### 16.18 Validación del recorrido científico (T178)

### Validación del recorrido científico T178

27 de noviembre de 2026. Petición: «vamos con la validacion del recorrido completo». Código de partida `83bc5b9`; cierre T177 con huella `ce10d486e004fc2a8ee89c34450292ccc4f0a3c47758df0b556d6aef9167f7b6`.

#### Resultado y alcance

Recorrido técnico completado sobre una muestra real de 3.977 titulares de las 50 empresas, con representación de los diez años 2010–2019. No es el estudio definitivo sobre los 13.042.040 titulares ni una certificación de rendimiento a escala. Se conservaron intactos el código de producción, los originales, T173/T175/T177 y las bases operativas. Todos los productos nuevos están en `pruebas/T178/`.

#### Comprobaciones ejecutadas

- Trece suites internas superadas, incluidos población, medición, ciencia, Ridge, publicación e integración; tres grupos complementarios de aceptación superados. No se regeneró la matriz V01–V58 completa; los parciales históricos no se declaran cerrados.
- Callbacks de interfaz superados sin ventana; AST de ambos archivos y guiones correcto, Ruff con `E9,F63,F7,F82` sin hallazgos. No se hizo revisión visual interactiva.
- Lector de población T177 superado con reproducción documental; huellas nuevas correctas de base (19.754.397.696 bytes), precios, diccionario LM y los cinco archivos FinBERT congelados.
- Comprobación nueva del CSV de precios: 131.478 filas, 51 series, 2.578 fechas comunes, precios positivos/finitos y cero duplicados.
- Extracción determinista por empresa, año y meses de fin de trimestre, ordenando por `news_id` y tomando `1+(mes//3%3)` titulares. No se usaron sentimiento ni retornos. Se preservan noticias, asignaciones, mapeos y procedencias reales; sus filas se contrastaron contra originales en solo lectura.
- La primera comprobación del guion exigía erróneamente los 500 pares empresa-año. La muestra tiene 498, faltando `sec:1065280` y `sec:2012383` en 2010 dentro de los meses seleccionados. Se corrigió solo el guion de prueba y se conserva el intento fallido. No se rellenan noticias ni se cambia la población. Una primera consulta de contraste fue detenida para limitar su comparación a las claves de la muestra y reducir el consumo.
- Calendario XNYS exportado/reimportado para 3.977 noticias: sin disponibilidad ausente ni noticias sin empresa. Importados los 131.478 precios congelados.
- FinBERT real de la revisión T177 y diccionario oficial LM real aplicados a los mismos titulares, con evaluación automática de integridad; sin etiquetas humanas ni validación de precisión semántica.
- Dos paneles completos de 125.800 filas cada uno. La cobertura de fuente permanece desconocida (`observed_news_only`): una sesión sin noticia en esta muestra no se convierte en neutral ni en ausencia acreditada de noticias.
- D10 ejecutado con ambos métodos y principal más tres sensibilidades preespecificadas. Muestra común: 3719 claves, 50 empresas y 819 sesiones. Etapas bloqueadas: {}. La muestra no se usa para conclusiones bursátiles ni para modificar D10.
- Ridge ejecutado con tres variantes y cortes T159. Particiones: {"test": 732, "train": 2249, "validation": 738}. Comprobadas claves disjuntas y reproducidos MAE y aciertos direccionales desde las predicciones.
- Contraste independiente de retornos desde precios, identidad compuesta de retornos y OLS mediante `numpy.linalg.lstsq` sobre las matrices archivadas. Guardas de publicación de medición/panel superadas sobre los datos reales de la muestra. La publicación transaccional se probó con fixtures en la suite `publicacion`; no se activó una revisión operativa con estos resultados de muestra.

#### Entorno y pasos pendientes

Python 3.14.7, DuckDB 2.0.0, torch 2.11.0+cpu, transformers 4.57.6, NumPy 2.5.5 y exchange-calendars 4.11.3, en entornos temporales uv. Se usaron los pesos locales con `HF_HUB_OFFLINE=1`. El sandbox bloqueó el acceso inicial a cachés; las ejecuciones necesarias se realizaron con escalación aprobada.

El equipo reconoce la RTX 5070 Ti, pero el entorno probado instala PyTorch CPU: `torch.cuda.is_available()` devuelve falso. Antes de ejecutar el corpus completo se debe preparar y comprobar un entorno CUDA coherente con las dependencias decididas. Tampoco se ha medido aún el consumo de memoria del camino `fetchall`/agrupación de 13 millones de titulares, deuda ya documentada; la muestra no acredita esa escala. Continúan pendientes la revisión humana independiente de los expedientes, la ejecución definitiva y su interpretación académica. Sin commit ni push.

#### Evidencia local

`suites.json`, `grupos_aceptacion.json`, `interfaz.log`, `insumos.json`, `precios.json`, `muestra_manifest.json`, `recorrido.json`, `verificacion_independiente.json`, `resultado_validacion.json`, configuraciones y productos por etapa en `pruebas/T178/`.

<a id="informe-T179"></a>
### 16.19 Preparación de CUDA (T179)

### Preparación de CUDA T179

27 de noviembre de 2026. Petición literal: «prepara cuda para la ejecucion completa». Punto de partida `de9a52f`, Git limpio. Se prepara el entorno y se prueba la GPU; no se inicia el corpus completo.

#### Causa y configuración

El requisito anterior `torch==2.11.0` permitía satisfacer la versión con `2.11.0+cpu`. Añadir solo una fuente alternativa no sustituyó el paquete CPU ya instalado en el entorno: `contratos` pasó, pero no acreditaba CUDA. Se fijó por tanto `torch==2.11.0+cu128` en Windows mediante marcador de plataforma, conservando `torch==2.11.0` en las demás plataformas. Ambos archivos de producción declaran el índice oficial exclusivo para torch, `https://download.pytorch.org/whl/cu128`, con `explicit=true`. El resto de dependencias conserva su resolución ordinaria.

Se consultaron los índices oficiales cu128/cu130/cu132; se identificó el wheel cu128 para CPython 3.14 y Windows AMD64, con SHA256 declarado `d6c21797ff75271b4fbdd905e2d703be4ecea5ea5bbdde4d1c201e9c71bc411d`. Se mantiene CUDA 12.8 de la referencia T010 y no se cambia de versión mayor de torch ni de modelo. uv descargó el wheel de aproximadamente 2,6 GiB e instaló la variante CUDA en sus entornos aislados de backend y frontend. No se instaló un entorno persistente en el proyecto, ni se modificó el controlador o un CUDA Toolkit del sistema. Solo continúan los dos archivos de código de producción.

#### Verificación ejecutada

- Controlador NVIDIA 621.40, RTX 5070 Ti con 16.303 MiB reportados por nvidia-smi. La versión CUDA 13.5 del controlador es su capacidad declarada, distinta del runtime 12.8 de PyTorch.
- Python 3.14.7; torch 2.11.0+cu128; runtime 12.8; CUDA disponible. Capacidad de cómputo 12.0 y soporte `sm_120` en el paquete; cuDNN 91900.
- Operación matricial real en GPU comparada con CPU, semilla 42 y tolerancias explícitas; error absoluto máximo 0.000183105469.
- FinBERT de la revisión congelada `0bc2ac10dda6929bcb1f77ccc43c7ec5c424f031`, con originales verificados por huella, probado localmente y sin red para Hugging Face. Modelo en `cuda:0`.
- Prueba sobre 128 titulares reales con lotes 4, 32, 64 y 128: sin cambios de etiqueta frente a CPU; mayor diferencia de probabilidad entre estos lotes 3.4570694e-06. Memoria asignada máxima observada 642.5 MiB. Son titulares de esta muestra, no una prueba de secuencias máximas ni de memoria a escala.
- Camino real del backend sobre los 3.977 titulares T178, en copia nueva T179: dispositivo CUDA, cero adaptaciones por falta de memoria y lote máximo configurado 32, sin cambiar la política. Tiempo total observado 17.33 s, que incluye copias, carga, inferencia y escritura; no es una medida pura de rendimiento ni una extrapolación al corpus.
- Comparación contra la medición CPU conservada en T178: 3977 titulares, cero cambios de etiqueta y diferencia máxima de probabilidad 8.5234642e-06, menor que 1e-4. Guarda de publicación de mediciones superada; no se activó ninguna revisión operativa nueva.
- Suites `contratos` y `medicion` superadas; callbacks de interfaz superados. Ruff `E9,F63,F7,F82`, AST y análisis TOML de metadatos correctos. No se repitieron las trece suites T178: el cambio de producción se limita a dependencias.

#### Lanzador preparado

El lanzador local existente `pruebas/T168/ejecutar_estudio.py` declara ahora los mismos metadatos CUDA, toma T177 como cierre por defecto y comprueba CUDA antes de leer/copiar la base. Su opción nueva permite verificar sin iniciar el estudio:

```powershell
uv run --offline pruebas/T168/ejecutar_estudio.py --verificar-entorno
```

La comprobación se ejecutó y confirmó PyTorch 2.11.0+cu128, CUDA 12.8 y la RTX 5070 Ti, incluyendo una operación CUDA. El arranque normal de los puntos de entrada sigue siendo `uv run software/backend.py ...` y `uv run software/frontend.py`; los metadatos seleccionan el paquete apropiado. Usar `python` directamente o un entorno temporal con requisitos genéricos podría seleccionar otro torch.

Los cambios del lanzador y las pruebas quedan localmente en `pruebas/`, excluida de Git por la política vigente. Los metadatos de los dos archivos y este informe sí son versionables.

#### Límites y pendientes

CUDA queda preparada y verificada. No se ha ejecutado el corpus definitivo ni validado el consumo de RAM de `fetchall` y los diccionarios con 13 millones de noticias; esa deuda de escala permanece. La revisión humana de expedientes y la interpretación definitiva siguen pendientes. Los pesos y cierres congelados no se reescriben. Al cambiar el SHA256 completo de `backend.py` por sus metadatos cambian los IDs de nuevas mediciones, conforme a la regla existente; las mediciones T178 se conservan para el cotejo.

Evidencia: `pruebas/T179/paquetes_disponibles.json`, índices archivados, `nvidia.txt`, `cuda.json`, `cuda.log`, `preparacion_backend.log`, `medicion.log`, `interfaz.log`, `ruff.log` y `lanzador_verificacion_final.log`. Sin commit ni push en esta intervención.

<a id="informe-T180"></a>
### 16.20 Comprobación de RAM e inicio del estudio (T180)

### Comprobación de RAM e inicio del estudio T180

27 de noviembre de 2026. Petición literal: «comprueba la ram e iniciamos la ejecucion». Punto de partida `de9a52f`, con cambios T179 previos conservados. Esta intervención autoriza medir recursos e iniciar el recorrido definitivo con T177 y CUDA; no acredita su terminación.

#### Medición y presupuesto

RAM física observada: 31.06 GiB. Antes del arranque había aproximadamente 20,1 GiB disponibles. Con 100.000 noticias seleccionadas por reservoir con semilla 42 desde la base real y sus asignaciones aceptadas, se midieron recursivamente las estructuras Python del camino FinBERT. Total de titulares aptos del corpus: 13,042,040. Estimación para las estructuras completas: 11.34 GiB, incluyendo una provisión conservadora para las tuplas y flotantes de resultados. Excluye cachés DuckDB, modelo, memoria temporal y sobrecarga del asignador; no es una medición del pico real completo ni una garantía de cabida.

Se eliminaron dos referencias a listas `rows` ya consumidas en backend: tras agrupar noticias FinBERT y tras tokenizar titulares LM. No cambia ningún dato ni fórmula; las estructuras necesarias siguen presentes. Esta reducción no se descontó de la estimación conservadora anterior.

El lanzador T180 aplica a las conexiones DuckDB del proceso un presupuesto de 2.000.000.000 bytes (el motor muestra `1.8 GiB`) y cuatro hilos, conservando el orden de inserción. Implementación local en `pruebas/T180/recursos.py`, envolviendo la apertura de conexiones y pasando opciones de recursos a la API del motor. No altera consultas, resultados ni criterios de selección. El motor puede usar temporales en disco, con aproximadamente 3,15 TB libres observados.

La admisión exige RAM disponible de al menos `estimación × 1,30 + 3 GiB`: 17.74 GiB. Se superó al iniciar. Un monitor cada diez segundos registra RAM del sistema, memoria privada y residente del proceso. Si la RAM disponible baja de 1 GiB activa la cancelación cooperativa del backend; no es un límite duro de memoria Python ni detiene de inmediato una consulta no interrumpible. Mientras dura la ejecución se solicita actividad del sistema para evitar suspensión automática; se restaura al terminar el proceso.

#### Pruebas y arranque

- Suites contratos, medición, ciencia y Ridge superadas bajo el límite DuckDB; AST correcto y Ruff `E9,F63,F7,F82` sin hallazgos. La inferencia pequeña de la suite medición usa su fixture local, sin pretensión de calidad semántica.
- Lanzador aislado en `pruebas/T180/ejecutar_estudio.py`, derivado del T168 preparado en T179. Conserva las 50 empresas T177, LM/FinBERT, D10 principal y tres sensibilidades, muestra común y Ridge T159.
- Arranque observado: 2026-11-27T10:24:48.809597+01:00, hora Europe/Madrid. PID Python inicial 21564; launcher uv 4128. Se inició oculto en segundo plano y se confirmó CUDA 12.8 con torch 2.11.0+cu128 en RTX 5070 Ti.
- Estado al guardar este informe: `running`, etapa `preflight`. El estado vivo prevalece sobre esta instantánea. Las huellas se verifican antes de copiar y procesar; el recorrido no usa directamente las bases operativas para escritura.
- Guardados el commit, estado sucio de Git, SHA256 del backend y manifiesto T177. Copia de los dos archivos de código en `pruebas/T180/codigo/`. Cambiar documentación durante la ejecución no modifica esos insumos de código. No se ha hecho commit ni push.

#### Seguimiento

- Estado actual y progreso: `pruebas/T180/ejecucion.json`.
- RAM por etapa: `pruebas/T180/memoria.jsonl`.
- Salida y avisos: `pruebas/T180/ejecucion.log` y `ejecucion_error.log`.
- Productos y configuraciones: `pruebas/T180/estudio/`.
- Resultado final, únicamente cuando exista: `pruebas/T180/estudio/resultado.json`.

Los avisos de fuentes PDF sobre fontTools no equivalen por sí solos a un fallo; el lector exige reproducir los pasajes originales. No se presenta la estimación como validación de RAM a escala ya concluida. El estudio está iniciado y pendiente de terminar y revisar; la revisión humana independiente de expedientes y la interpretación académica también siguen pendientes.

<a id="informe-T181"></a>
### 16.21 Titulares sin tokens: identificación y tratamiento (T181)

### Titulares sin tokens: identificación y tratamiento integrado T181

27 de noviembre de 2026. Petición literal: «Vale, identifica ese titular y trata de resolver ese tratamiento integrado en el código». Se conservan los cambios T179/T180 sobre `de9a52f` y el intento fallido T180.

#### Identificación

T180 se detuvo el 27 de noviembre a las 10:58 Europe/Madrid tras procesar 3.680.199 de 13.042.040 titulares, porque una entrada producía únicamente los tokens especiales del modelo. La excepción no dejó el ID de ese elemento ni su lote; la consulta no fija un orden reproducible, por lo que no se atribuye retrospectivamente el primer fallo a una fila concreta. Los cinco registros siguientes reproducen esa condición con el tokenizador FinBERT congelado `0bc2ac10dda6929bcb1f77ccc43c7ec5c424f031`: sin tokens especiales, todos devuelven `[]`.

No contienen un titular financiero legible: están formados exclusivamente por caracteres DEL U+007F, categoría Unicode Cc. Son cinco noticias y cuatro textos distintos, porque dos tienen 21 DEL. Ninguna posee vínculo empresarial aceptado. Los ordinales y líneas físicas proceden del ledger `source_rows` enlazado mediante `news_provenance`; el original y la normalización se conservan.

| Ordinal original | Línea física | Contenido | news_id |
|---|---|---|---|
| 4593676 | 4661348 | DEL × 27 | `ba374889ac2aa8b7e7ff43692f46bbe8da47efa9c92b9df2fb9e866e1a4f83af` |
| 4599403 | 4667075 | DEL × 21 | `1fa6a2e67d5de7a82683f40170f25e60a31fafab4dc7545b0db634ae0e23b512` |
| 5760503 | 5828179 | DEL × 18 | `25946b8e1671bad0b038926b95fc937fb36740b5f155b18a82efd5bd7ad3324d` |
| 6355716 | 6423393 | DEL × 21 | `eab0fef1de97e9b9ce227ba595b5d88686a29abbc1a4bed0d89416e3c421f0a9` |
| 6621680 | 6689357 | DEL × 29 | `bd75dad422eb127e712795f5e1cb0b47cbfd893253d86725b11f604553bbb4b6` |

El barrido sobre la clase candidata de caracteres de control/separación/marcas halló cinco casos, los cinco confirmados con el tokenizador. No se presenta como una tokenización exhaustiva de todo el corpus; el tratamiento del backend se aplica dinámicamente a cualquier texto que produzca cero tokens de contenido, sin restringirse a DEL.

#### Tratamiento implementado

- La noticia permanece en DuckDB, junto a su texto y procedencias. No se sustituye por neutral ni se elimina de la base.
- Antes de llamar al modelo se separan las entradas sin contenido. Un lote enteramente no puntuable termina sin llamar al clasificador; los lotes mixtos mantienen la alineación de textos y probabilidades, el progreso por noticia y el reintento ante falta de memoria GPU.
- Los textos válidos continúan en `sentiment_titles`. Los demás se registran en la extensión de medición `sentiment_unscored_titles` con clave `(news_id, measurement_id)`, motivo `title_zero_content_tokens`, `token_count=0` y SHA256 del texto fuente efectivo sin modificarlo. La medición conserva identidad/revisión de tokenizador y la política `zero_content_tokens_v1`. No se cambian las versiones de dependencias ni el modelo.
- Si una noticia no puntuable tiene asignaciones aceptadas, su proyección en `sentiment` lleva `status=not_scored`, etiqueta/probabilidades nulas, cero tokens y el mismo motivo. Las no vinculadas también quedan registradas y aparecen en la exportación. La cache por texto reparte el resultado a todos sus IDs.
- Consulta, exportación y frontend distinguen puntuados y no puntuables. El CSV conserva las cinco noticias reales con probabilidades vacías y motivo explícito.
- Cobertura y evaluación separan no puntuables explicados de titulares aún sin explicar. La publicación comprueba completitud, ausencia de solapamiento con puntuaciones, huella del texto, motivo, política y proyección; admite una medición íntegramente no puntuable, pero no una ausencia de resultados sin explicación. Las bases antiguas sin la nueva tabla siguen siendo legibles.
- El panel conserva su regla de `score_gap` cuando falte puntuación en una asignación; D10 mantiene la intersección entre métodos. Los cinco reales no tienen vínculo y no introducen observaciones en el panel empresarial. No se cambia la selección T177 ni se fabrica sentimiento a partir de precios.

#### Pruebas efectivamente ejecutadas

Regresión roja antes de corregir: la suite medición reproducía el mismo error. Verde posterior con lote 1/4, casos vinculados/sin vínculo, lotes íntegramente no puntuables, exportación, cobertura y guardas. Se rechaza una huella de texto manipulada y se comprueba que un lote íntegramente no puntuable no llama al modelo. Se corrigió una mezcla de fixtures que conservaba una medición LM anterior a nuevas noticias sintéticas; no fue un defecto de producción.

Trece suites internas superadas en esta intervención: medición, publicación y ciencia por CLI, más las diez de `suites.json`. Tres grupos complementarios de aceptación y callbacks superados; AST y Ruff `E9,F63,F7,F82` correctos. No se regeneró la matriz V01–V58 completa ni se cerraron sus parciales históricos.

Prueba real aislada en GPU con los 3.977 titulares T178 y los cinco originales causantes: 3.982 entradas, 3.977 puntuadas y cinco no puntuables, sin abortar; CSV de 3.982 filas y procedencia de los cinco conservada. LM y evaluación completados con cero errores de proyección; ambos paneles completos y 3.719 claves comunes, iguales a T178. Las 3.977 etiquetas normales y sus probabilidades coinciden con T179, diferencia máxima observada 0.0. No es una validación semántica frente a etiquetas humanas ni un resultado definitivo del estudio.

El primer guion de extracción de la muestra real falló por una referencia fuera del alcance de un SEMI JOIN. Se corrigió el guion y se ejecutó una copia nueva `muestra-real-v2`; se preserva el log y la copia del intento técnico fallido.

#### Reinicio y estado

T180 no guardó una medición final y su staging fue retirado al fallar; no se reanuda desde el 28,2 %. Se inicia de cero un intento nuevo T181, manteniendo cierre T177, CUDA, configuraciones D10/Ridge y guardas de RAM T180. Arranque observado 2026-11-27T11:47:28.994791+01:00, PID Python inicial 11636, launcher uv 24476. Estado al guardar: `running`, etapa `preflight`; el JSON vivo prevalece sobre esta instantánea. Los originales, cierres, base operativa e intento fallido T180 no se reescriben.

Estado/progreso: `pruebas/T181/ejecucion.json`; memoria: `memoria.jsonl`; logs: `ejecucion.log` y `ejecucion_error.log`; productos: `pruebas/T181/estudio/`. Se capturan SHA256 y copia de los dos archivos de código. La nueva ejecución sigue pendiente de terminar y revisar; no se afirma estudio completado. Sin commit ni push.

Evidencia de la corrección: `titulares_identificados.json`, `identificacion.log`, `regresion_roja.log`, `regresion_verde.log`, `regresion_real.json`, `regresion_real.log`, `paridad_normales.json`, `suites.json`, logs de publicación/ciencia/interfaz y `ruff.log` en `pruebas/T181/`.

<a id="informe-T182"></a>
### 16.22 Seguimiento robusto en Windows (T182)

### Seguimiento robusto en Windows T182

27 de noviembre de 2026. Durante el seguimiento cada quince minutos solicitado por el usuario, T181 se detuvo a las 12:12 Europe/Madrid con 583.298 titulares por WinError 5 al reemplazar ejecucion.json desde el callback. Los resultados de inferencia no llegaron a la medición final. No se trató de un fallo científico ni de RAM; T181 se conserva sin sobrescribir.

El módulo local de recursos T182 mantiene el estado en memoria y limita las instantáneas de progreso a una por segundo. Las etapas y estados finales solicitan escritura inmediata. Se reintentan errores de escritura/reemplazo cuatro veces con espera acotada; si persisten, se registra el error de telemetría y un aviso, pero no se propaga al cálculo. La lectura de RAM y la cancelación por RAM baja se realizan antes de escribir su log; un fallo de ese log tampoco interrumpe el monitor.

Regresión roja con PermissionError simulado. Verde tras la corrección, incluyendo un handle nativo Windows que impide el reemplazo, recuperación al liberar el archivo y 300 actualizaciones con 4.620 lecturas concurrentes: cero JSON corruptos y 245 errores de telemetría tolerados en el estrés. Son pruebas de robustez de seguimiento, no nuevas validaciones científicas. El código backend/frontend y las dependencias siguen siendo exactamente T181; sus pruebas científicas no se repitieron.

Se reinicia de cero el recorrido autorizado en pruebas/T182/, conservando CUDA, T177 y el presupuesto de RAM. Se capturan las huellas del backend, lanzador y módulo de recursos y una copia de los cuatro archivos. Estado vivo: pruebas/T182/ejecucion.json; memoria: memoria.jsonl; logs y productos bajo T182. El seguimiento de quince minutos se mantiene en el chat activo, con aviso adelantado de fallos o finalización; no se creó una automatización para vigilar este trabajo concreto.

Evidencia: pruebas/T182/roja.log, verde.log, probar_seguimiento.py, recursos.py y los registros del nuevo intento.

#### Resultado del intento T182 · 28 de noviembre de 2026

El proceso terminó con `status=failed` a las 2026-11-28T04:42:12.858727+00:00 UTC (05:42:12 Europe/Madrid), durante `finbert`, tras completar la inferencia de 13.042.040/13.042.040 noticias. Falló el `commit` de la transacción que inserta `sentiment_titles`: DuckDB no pudo fijar un bloque de 256 KiB porque alcanzó el límite interno configurado de 1,8 GiB (`1.8 GiB/1.8 GiB used`). El error no indica falta de memoria física: el registro reportó 9.200.435.200 bytes disponibles (~8,57 GiB) y un pico residente del proceso de 11.785.355.264 bytes. El traceback termina en `software/backend.py:2434`, dentro de `_puntuar_copia_finbert`.

La inferencia completa no equivale a resultados guardados. La etapa no cerró, no apareció manifiesto FinBERT ni `resultado.json`, y no comenzaron LM, paneles o análisis. La base `pruebas/T182/estudio/base-precios/precios.duckdb` se conserva (19.754.397.696 bytes al comprobarla); no se certifican puntuaciones guardadas ni resultados reutilizables de esta transacción. El intento, los logs y el estado `failed` se conservan sin borrar ni reintentar.

El estado también registra dos errores de telemetría al reemplazar `ejecucion.json` (WinError 5), pero el estado final sí quedó escrito con el error de DuckDB y el traceback; el error que detuvo el estudio fue el límite interno de memoria de DuckDB. No se modificó código ni se lanzó otra ejecución. El proceso Python del estudio ya no figura activo.

El usuario autorizó apagar el equipo cinco minutos después de finalizar, también en caso de fallo, una vez registrado el resultado. Este registro del fallo se completó antes de iniciar el plazo de cinco minutos. El análisis definitivo y la revisión independiente siguen pendientes.
