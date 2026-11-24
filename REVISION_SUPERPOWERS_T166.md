# Revisión técnica con Superpowers · T166

24 de noviembre de 2026 · Código revisado `273dc7e5a4c5b74c4e38e030dd8ac69b801a332f` · Cambios recientes desde `6dad7da`.

Actualización T167. Los hallazgos reproducidos se corrigieron en el código. El maestro 15.26.36 y el diario T167 registran las correcciones y sus comprobaciones.

En T166 el proyecto ya tenía un piloto de 30 empresas y el protocolo aprobado para el estudio de 50 empresas en 2010–2019. Se reprodujeron dos defectos prioritarios. El HAC aplicaba rezagos a fechas fuera de orden, y la publicación podía activar una revisión que omitía transacciones confirmadas de DuckDB.

## Hallazgos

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

## Revisión del HAC en el piloto

Se usaron las matrices de FinBERT archivadas en T163. Se conservaron filas, covariables, respuesta, corrección por muestra finita e incrementos del contraste. Se cambió únicamente el orden de las fechas observadas.

| Objetivo | Varianza HAC publicada | Varianza HAC en orden cronológico | p ajustado tras ordenar |
|---|---:|---:|---:|
| `r_1` | 8,7530420e−10 | 8,5955420e−10 | 1 |
| `r_20` | 2,8588580e−8 | 2,5929808e−8 | 1 |
| `r_1_20` | 2,9487883e−8 | 2,7657365e−8 | 1 |

Las sensibilidades HAC del piloto siguen sin rechazar simetría. T165 contrastó diseños balanceados donde el orden defectuoso coincide con el cronológico. En las 1.491 filas no balanceadas del piloto, se repitió el cotejo con `linearmodels 7.1` y la corrección T165. La matriz de `r_20` difiere hasta 1,40e−5 por elemento con el orden actual y converge a una diferencia máxima de 2,30e−19 con el orden cronológico.

En las 2.516 sesiones oficiales XNYS de 2010–2019 faltan observaciones elegibles para todas las empresas en 1.436 fechas. Al mantener esas posiciones en el cálculo de rezagos y situar un vector de contribuciones nulo en las sesiones sin filas, la varianza de `r_20` es 2,4535433e−8. La elección del índice temporal importa si los rezagos se interpretan como sesiones XNYS. Los datos del piloto quedan como evidencia exploratoria.

## Comprobaciones y alcance

- Revisión independiente del análisis D10, la integridad de datos y el flujo Ridge/CLI/interfaz con Superpowers. Las reproducciones de escritura se ejecutaron en bases sintéticas aisladas. Las lecturas del piloto usaron artefactos archivados o una conexión de solo lectura. El código y las bases operativas permanecen intactos.
- En Python 3.14.7, con DuckDB 2.0.0 y NumPy 2.5.5, pasaron la compilación y los callbacks de interfaz. Ruff 0.16.6 pasó con `E9,F63,F7,F82,F841,B023`. CustomTkinter avisó de que usó el método gráfico de respaldo. La revisión visual interactiva queda pendiente.
- La matriz de aceptación devolvió `incomplete` y salida 2, con 49 aprobados y nueve parciales: V10, V23, V24, V33, V37, V41, V42, V52 y V58. Pasaron 11 suites y los tres grupos de aceptación en el sandbox. `fuente` obtuvo `E_PUBLISH`, un enlace duro mínimo reprodujo `PermissionError` con WinError 5 y el reintento de la suite fuera del sandbox pasó. El informe original conserva el fallo del primer intento.
- El contraste principal y la variante t se ejecutaron sobre el piloto, con p ajustados de 0,864809 y 0,891100 en `r_1`. Un cotejo adicional con SciPy en 9.801 puntos dio un error absoluto máximo de 3,09e−12 en la distribución t. Siguen pendientes los intervalos explícitos y la fecha sin hora de V58, registrados previamente.
- Evidencia local en `pruebas/T166/aceptacion/` y `pruebas/T166/hac_orden.json`. La aceptación sintética y el piloto no cubren la población definitiva, su adquisición, la inferencia con modelos sobre esa población ni la prueba de capacidad a escala.
