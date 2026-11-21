# Superrevisión T152 · tres pasadas y seis lentes

Fecha: 21 de noviembre de 2026. Petición: «puedes hacer otra pasada con @superrevision».
Alcance: re-revisión del estado vigente (diff de T150+T151 sin commit sobre `main` HEAD `08a8752`), sin ejecutar el estudio real ni mutar la revisión DuckDB publicada. Arquitectura respetada: solo `software/backend.py` y `software/frontend.py`, dependencias inline PEP 723. Sin descargas, inferencia real, publicación operativa, commits ni pushes. **No se modificó código**: revisión de solo lectura.

## Línea base

- HEAD `08a8752`; trabajo T149–T151 y esta revisión pendientes de versionar.
- `py_compile`, 12 suites internas, `frontend.py --verificar-ui` y Ruff `E9,F63,F7,F82,F841,B023`: verdes.
- Aceptación `52ed5d1b…`: 48/58 acreditados, 10 parciales, V39 `passed`, `status=incomplete` (código 2 diseñado).
- JSON `0.1.114`/T151 y huella de sección 15 `0238cbf6…`: coherentes.

## Pasada 1 · revisión profunda (manual)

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

## Pasada 2 · re-revisión

Re-revisión manual de los mismos puntos con foco en falsos negativos: PK de `news_sessions (news_id, company_id, mapping_revision)` (duplicados en CSV producirían error de restricción con rollback, comportamiento seguro aunque el mensaje sea menos específico; preexistente, no introducido por el diff), comparación de datetimes aware en instantes redundantes (consistente), y alcance de la guarda `index == 0` (inalcanzable con el margen actual, defensiva). Sin hallazgos nuevos.

| ID | Sev. | Lente | Ubicación | Evidencia | Impacto | Fix | Estado |
|---|---|---|---|---|---|---|---|
| — | — | — | — | No se identificaron hallazgos nuevos verificables. | — | — | Sin hallazgos |

## Pasada 3 · verificación final

- `py_compile` sobre ambos archivos: correcto.
- Doce suites: `contratos`, `fuente`, `auditoria`, `tratamientos`, `duckdb`, `limpieza`, `medicion`, `ciencia`, `ridge`, `publicacion`, `e2e`, `integracion`: verdes.
- `frontend.py --verificar-ui`: verde.
- Ruff `E9,F63,F7,F82,F841,B023`: limpio.
- Aceptación `52ed5d1b15314f4d87cfd5d0f794dd63/aceptacion_V01_V58.json`: 48/58 acreditados, 10 parciales, 0 sin probar, V39 `passed`, `status=incomplete` (código 2 diseñado).
- `git diff --check`: sin errores de contenido (solo aviso LF/CRLF del entorno). `software/` contiene únicamente los dos archivos de código.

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

Revisión de solo lectura: no se modificó código ni se cerraron hallazgos por cambio. Se mantiene la deuda justificada REV-1-001 de T151 (memoria de `availability` a escala 13M, a resolver con la importación real de T144). No se certifica el recorrido científico real ni se elevan los diez parciales a aprobados. La propuesta metodológica T144 continúa sin aprobar; faltan LM real, precios/benchmark auditables, pesos FinBERT y segundo evaluador. Persisten el CSV manual de sesiones, las limitaciones del transporte Qwen y la revisión visual interactiva (límites T145). No se declara completo el software ni se certifica ausencia de otros errores.
