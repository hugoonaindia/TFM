# Superrevisión del TFM · T162

23 de noviembre de 2026 · `main` en `9f4efd9bd7b7773b56fbe1fa0aaf7d42d9f297f5` (base de la revisión) · metodología SUPERREVISIÓN: SPEC → PLAN → CODE → TEST → REVIEW → DEPLOY, tres pasadas y seis lentes.

**Veredicto:** la herramienta de ingeniería queda en estado utilizable y con las integridades críticas corregidas. **No se aprueba la entrega científica**: faltan la población definitiva de 50 empresas, el recorrido a escala y varias decisiones metodológicas que esta revisión no podía tomar sin aprobación. El promedio de lentes es 7,7/10, inferior al umbral 8,0 de la skill, y quedan ⚠ justificados por depender de decisión del usuario/tutor.

El usuario autorizó expresamente el alcance «informe + corregir fallos técnicos claros». Las decisiones metodológicas (tolerancia de covarianza, parametrización de efectos fijos, fecha sin hora, sensibilidad temporal, intervalos D10) quedan documentadas como propuestas, no aplicadas.

## Pasada 1 — revisión profunda y corrección de críticos

Se revisaron `software/backend.py` y `software/frontend.py` con tres agentes independientes (corrección/calidad; arquitectura/tests; documentación/spec) más revisión directa. Se cotejaron `DOCUMENTO_MAESTRO.md`, `PROPUESTA_METODOLOGICA_T144.md`, `ESPECIFICACIONES_TECNICAS.json`, `DIARIO_IA.md` (T158–T161) y la matriz V01–V58.

### Hallazgos 🔴 corregidos en esta pasada

| ID | Lente | Ubicación (tras el cambio) | Problema y corrección |
|---|---|---|---|
| REV-1-001 | Corrección / integridad | `backend.py:3803`, `:3890` | `poblar_news_sessions` e `importar_precios` hacían `DELETE` y `COMMIT` con un CSV de solo cabecera: 18 mapeos o una revisión de precios podían desaparecer sin error. Ahora se valida la cabecera y se lee la primera fila **antes** de abrir la transacción; si no hay filas se lanza `ValueError` y la revisión previa queda intacta. Se usa `itertools.chain` para no cargar el CSV en memoria. |
| REV-1-002 | Corrección / integridad | `backend.py:3967` | La etapa `measurement` solo exigía una fila en `measurements`: se podía publicar y activar una revisión con cero puntuaciones. Ahora cada `measurement_id` declarado debe tener al menos una fila en `sentiment` con `status IN ('ok','scored')`; en caso contrario `E_DATA_PENDING` y el padre sigue activo. |
| REV-1-003 | Tests (integridad) | `backend.py:4113` (suite `publicacion`) | El propio verificador usaba la publicación vacía como caso de éxito. Ahora hay un caso negativo (`sin-puntuaciones`) que comprueba el rechazo y la conservación del padre, y el caso positivo inserta una puntuación real. |
| REV-1-004 | Corrección | `backend.py:4618`, `:4642`, `:4765` | D10 exportaba la matriz original indefinida en `covariance` y la efectiva solo bajo `covariance_adjustment`. `contraste_lineal` ahora incluye siempre la matriz efectiva en `covariance_adjustment.covariance`, y `analizar_asociaciones` añade `covariance_original`, `covariance_effective` y `covariance_contract` indicando que varianza, EE y p proceden de la efectiva. Invariante nuevo en la suite `ciencia`: `cᵀ V_efectiva c == contrast.variance` y `cᵀ V_original c != contrast.variance`. |

### Hallazgos ⚠ corregidos en esta pasada

| ID | Lente | Ubicación | Corrección |
|---|---|---|---|
| REV-1-005 | Corrección | `backend.py:4642` | `variance` infinita o `estimate` no finito pasaban como `complete` con p=1. Ahora se bloquea si cualquiera no es finito; regresión con desbordamiento controlado en `ciencia`. |
| REV-1-006 | Corrección | `backend.py:3803` | Se registraba una sesión en `sessions` incluso cuando la noticia no tenía asignación empresarial aceptada. El registro se movió después de resolver `companies`. |
| REV-1-007 | Calidad de código | `backend.py:2457` | `except Exception: pass` en el cierre de la conexión FinBERT. Ahora captura `duckdb.Error` y avisa por `ctx.emit` sin enmascarar la excepción original. |
| REV-1-008 | Tests / arnés | `backend.py:6591`, `:7019` | `e2e` aceptaba `None` como éxito e `integracion` descartaba el retorno de sus sub-suites. Ahora exigen `0` o `{"status": "passed"}`. |
| REV-1-009 | DevOps | `.gitignore:14` | Logs, `output/bases/`, `output/publicacion.sqlite` y directorios operativos no estaban excluidos y aparecían como `??`. Añadidas las reglas correspondientes (maestro 15.15). |
| REV-1-010 | Documentación | `DOCUMENTO_MAESTRO.md:182` | Referencia obsoleta a la versión 0.1.29 del JSON. Sustituida por una referencia a la versión vigente del propio JSON. |
| REV-1-011 | Spec | `backend.py:5075` | T159 exige acierto direccional complementario y la salida Ridge solo publicaba MAE. Añadido `directional_accuracy_test` por variante (hits, n, accuracy, política de ceros), definición global en el informe y aserción en `_verificar_ridge`. |

### Hallazgos ⚠ abiertos y justificados (requieren decisión, no aplicados)

| ID | Lente | Ubicación | Estado y motivo |
|---|---|---|---|
| REV-1-012 | Corrección | `backend.py:4627`, `:4673` | Umbral absoluto `−10⁻¹⁰`: una matriz `diag(1e-12, −2e-12)` se declara PSD. Cambiar la tolerancia altera qué ajustes se bloquean: decisión metodológica pendiente (T161). Propuesta: `tol = 1e-10 * max(1, max|λ|)` con test de reescalado. |
| REV-1-013 | Corrección | `backend.py:4820` | El recorte espectral depende de la empresa omitida en efectos fijos (T161: p de Bonferroni 0,8967–1,0000). Declarar la parametrización o absorber efectos fijos requiere aprobación antes del panel definitivo. |
| REV-1-014 | Corrección | `backend.py:1298` | Una fecha civil se clasifica `TIME_CLOCK_MISSING` y se excluye antes de D05; la acción `use_documented_day_end` no tiene efecto en la normalización. Fijar zona/hora de cierre es una decisión de contrato (T158 P2, V58 parcial). |
| REV-1-015 | Documentación / método | `PROPUESTA_METODOLOGICA_T144.md` | Sensibilidad temporal para horizontes de 20 sesiones no preespecificada; D10 no publica intervalos de confianza explícitos. Pendiente de decisión con el tutor. |
| REV-1-016 | Corrección / rendimiento | `backend.py:4700` | Acumulación de covarianza `O(G·n)` (máscara por grupo). Con 50 empresas y 2010–2019 conviene acumular en una pasada con `np.add.at`; no aplicado sin comprobación numérica y de coste a escala. |
| REV-1-017 | Arquitectura / estilo | `backend.py`, `frontend.py` | 47 funciones >50 líneas sin marca `domain-complex` y anotaciones incompletas en la mayoría de firmas. Refactor extenso, sin valor para la corrección científica inmediata; se registra como deuda. |
| REV-1-018 | Tests / acreditación | `backend.py:6130` | 22 casos V se acreditan por paso de suite, no por aserción identificada por caso. La matriz 49/58 sobreestima la evidencia individual; requiere etiquetar aserciones o reclasificar esos casos como parciales. |
| REV-1-019 | DevOps / documentación | `backend.py:3`, `frontend.py:3` | `torch==2.11.0` sin variante CUDA frente a `2.11.0+cu128` documentado; ausencia de CI y de gate automático de huella. Compatible con la arquitectura de dos archivos, pero sin barrera automática. |

## Pasada 2 — re-revisión del diff

Se reejecutaron las doce suites internas y Ruff con los selectores históricos (`E9,F63,F7,F82,F841,B023`) sobre el código modificado: todo en verde. Compilación con Python 3.14.7 mediante `uv run python -m py_compile`. Se comprobó que las nuevas aserciones fallan si se revierten las correcciones: el caso `sin-puntuaciones` queda bloqueado, el CSV de cabecera sola no borra filas y el invariante de la matriz efectiva es falso con la original. No aparecieron regresiones en las rutas de cancelación, huellas ni escritor único.

La matemática de D10 no se modificó: la proyección PSD, la corrección CGM y el contraste de Bonferroni siguen siendo los verificados en T161. Solo cambió la trazabilidad de la matriz y la guarda de finitud.

## Pasada 3 — verificación final y cierre

| Comprobación | Resultado |
|---|---|
| Sintaxis y Ruff selectores históricos | Correctos. |
| 12 suites internas (`contratos` … `integracion`) | 12/12, salida 0. |
| Matriz V01–V58 fresca | Sin cambios respecto a T161: 49/58 acreditados, 9 parciales, salida 2 (`incomplete`). Ejecutada en directorio aislado fuera del repositorio. |
| Aislamiento | Sin escrituras en `output/bases/`, `output/publicacion.sqlite`, bases de `pruebas/` ni en la revisión activa. Un manifiesto de diagnóstico creado por accidente se eliminó. |
| Cobertura de líneas y tipado estático | No medidos; la arquitectura no incluye `pytest` ni configuración de cobertura. |
| Revisión visual interactiva | No realizada en esta intervención; los parciales V24/V37/V41 siguen dependientes de revisión humana. |

**No se cumple el criterio de aprobación completo de la skill**: promedio 7,7/10 (<8,0), quedan ⚠ justificados y no hay cobertura medida. Sí se cumple: 0 🔴 abiertos tras la Pasada 1, Ruff limpio con los selectores del proyecto y suites verdes.

## Puntuación por lente

| Lente | Puntuación | Justificación |
|---|---:|---|
| Arquitectura | 7,0 | Dos archivos y separación de capas correctos; deuda de tamaño de funciones y anotaciones. |
| Calidad de código | 7,5 | Corregidos el silenciamiento de excepciones y la finitud; duplicación y constantes compartidas pendientes. |
| Corrección | 8,5 | Integridades críticas resueltas; quedan decisiones metodológicas de covarianza y tiempo. |
| Tests | 7,5 | Suites verdes y nuevas regresiones; acreditación por proxy y parciales sin cerrar. |
| DevOps | 8,0 | Git higienizado; sin CI ni pin CUDA reproducible. |
| Documentación | 7,5 | Sincronización maestro/JSON en curso; bloques históricos del JSON señalados como tales. |

## Pendiente para la siguiente intervención

1. Congelar la población de 50 empresas (2010–2019) con calendario, precios y mediciones con huella, y ejecutar el recorrido científico completo.
2. Decidir, antes de esa ejecución: representación definitiva de la matriz D10, sensibilidad temporal, intervalos y regla de fecha sin hora.
3. Cerrar los nueve parciales: V10/V33 con fixtures, V23/V42/V52 con decisión de modelo, V58 con decisión metodológica y V24/V37/V41 con revisión humana.
