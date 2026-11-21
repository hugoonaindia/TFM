# Superrevisión T151 · tres pasadas y seis lentes

Fecha: 21 de noviembre de 2026. Petición: «@superrevision» y continuación «sigue».
Alcance: revisión del estado vigente (diff de T150 sin commit sobre `main` HEAD `08a8752`), sin ejecutar el estudio real ni mutar la revisión DuckDB publicada. Arquitectura respetada: solo `software/backend.py` y `software/frontend.py`, dependencias inline PEP 723. Sin descargas, inferencia real, publicación operativa, commits ni pushes.

## Línea base

- HEAD `08a8752`; trabajo T149–T150 y este T151 pendientes de versionar.
- `py_compile`, 12 suites internas, `frontend.py --verificar-ui` y Ruff `E9,F63,F7,F82,F841,B023`: verdes.
- Aceptación previa: 48/58, 10 parciales, V39 `passed`; el código 2 de salida con `status=incomplete` es el diseñado (línea 6470, presente desde `08a8752`).
- JSON `0.1.113`/T150 y huella de sección 15 `bb94f713…`: coherentes.

## Pasada 1 · revisión profunda (manual)

Los revisores automáticos iniciales fallaron por límite de uso gratuito; la Pasada 1 se ejecutó manualmente sobre el diff completo de T150 y el estado actual de ambos archivos. Se verificó el invariante de publicación (democión, `INSERT` y `pointer` dentro de un solo `BEGIN IMMEDIATE`, escritor único), la guarda de `simular_impacto`, los callbacks y guards de la interfaz, la validación D05 del importador (`bisect_right` sobre aperturas, verificación de `availability_utc`/`open_utc`, transacción de `sessions`) y el margen de 31 días del calendario que hace inalcanzable `index == 0`.

| ID | Sev. | Lente | Ubicación | Evidencia | Impacto | Fix | Estado |
|---|---|---|---|---|---|---|---|
| REV-1-001 | 🟢 | Corrección | `backend.py:3817` | `availability = dict(...)` materializa toda la tabla `news` antes de la transacción. | Pico de memoria del orden de +1 GB a escala de 13M filas (misma clase que `por_noticia` preexistente en la misma función). | Deuda justificada: importación a escala real pendiente de la aprobación T144; el sustituto por unión SQL se programará entonces. | Justificado |
| REV-1-002 | 🟢 | Calidad | `backend.py:4470` | Mensaje de remediación «Vuelve a importar las sesiones» también para `published_at` nulo, caso no alcanzable por el flujo oficial (la carga exige `published_at` en toda fila admitida). | Confusión solo en bases previas a T150 manipuladas a mano. | Distinguido en la Pasada 2 (REV-2-003). | Cerrado |

## Pasada 2 · re-revisión independiente y residuales

Re-revisión de solo lectura por un revisor independiente sobre el mismo diff, con lentes de Corrección, Calidad/Arquitectura y Tests. Confirmó la equivalencia entre la validación D05 del importador y el chequeo del panel, el uso de aperturas (no cierres), `published_at` como `TIMESTAMPTZ` en ambos lados y el orden correcto del `INSERT OR REPLACE` de `sessions`. Sin hallazgos 🔴.

| ID | Sev. | Lente | Ubicación | Evidencia | Impacto | Fix | Estado |
|---|---|---|---|---|---|---|---|
| REV-2-001 | ⚠ | Corrección / Tests | `backend.py:4019` | La etapa `calendar` solo exigía `sessions` no vacía; un CSV de solo cabecera dejaba `news_sessions` vacío y la revisión se publicaba sin mapeos. | Publicación hija «vacía y activa». | Exigencia de `sessions` **y** `news_sessions` con mensaje que indica la tabla; regresión que borra los mapeos, espera `E_DATA_PENDING` y afirma el puntero intacto. | Cerrado |
| REV-2-002 | 🟢 | Corrección | `backend.py:4470` | Con `index == 0`, `calendar[-1]` envolvería a la última sesión (rechazo espurio latente). | Inalcanzable hoy por el margen del calendario; riesgo ante cambios futuros. | Guarda explícita `index == 0 or …` en el chequeo del panel. | Cerrado |
| REV-2-003 | 🟢 | Corrección / Calidad | `backend.py:4470`, `2141`, `3845` | El rechazo por `published_at` nulo aconsejaba reimportar, pero ningún camino de reimportación tolera disponibilidad nula. | Estado sin salida por interfaz en bases antiguas con dato a mano. | Mensaje propio: «falta `published_at`; corrige el dato en origen antes de reconstruir el panel». | Cerrado |
| REV-2-004 | 🟢 | Tests | `backend.py:3852-3854` | Sin prueba negativa de la verificación redundante de `availability_utc`/`open_utc`. | Una regresión futura que la elimine pasaría todas las suites. | Dos casos negativos en `_verificar_importacion_sesiones` (caso `instant_mismatch`). | Cerrado |

REV-1-001 (memoria) se clasifica como deuda justificada, no cerrada: es de la misma clase que `por_noticia` en la misma función, la importación a escala real sigue pendiente de T144 y el cambio de estructura se programará con ella.

## Pasada 3 · verificación final

- `py_compile` sobre ambos archivos: correcto.
- Doce suites: `contratos`, `fuente`, `auditoria`, `tratamientos`, `duckdb`, `limpieza`, `medicion`, `ciencia`, `ridge`, `publicacion`, `e2e`, `integracion`: verdes.
- Tres grupos de aceptación (`_verificar_aceptacion_datos`, `_verificar_aceptacion_tratamientos`, `_verificar_calendario_aceptacion`): verdes (15 grupos `passed` en total).
- `frontend.py --verificar-ui`: verde.
- Ruff `E9,F63,F7,F82,F841,B023`: limpio.
- Aceptación `output/runs/286fab5ddda64932bf826da0194143e6/aceptacion_V01_V58.json`: 48/58 acreditados, 10 parciales, 0 sin probar, V39 `passed`, `status=incomplete` (código 2 diseñado).
- JSON estricto sin claves duplicadas; versión `0.1.114`, intervención T151; huella de sección 15 recalculada (`0238cbf6…`) y coherente con el maestro.
- `git diff --check`: sin errores de contenido (solo aviso LF/CRLF del entorno). `software/` contiene únicamente los dos archivos de código.
- Huella del backend revisado: `8ac679c49892366a9997ec1e49aa5b8c5137298288828709e1b74f222805e285`.

## Puntuación por lente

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

## Límites explícitos

No se certifica el recorrido científico real ni se elevan los diez parciales a aprobados. La propuesta metodológica T144 continúa sin aprobar; faltan LM real, precios/benchmark auditables, pesos FinBERT y segundo evaluador. Persisten el CSV manual de sesiones, las limitaciones del transporte Qwen y la revisión visual interactiva (límites T145), y la deuda de memoria REV-1-001 hasta la importación a escala real. No se declara completo el software ni se certifica ausencia de otros errores.
