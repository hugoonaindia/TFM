# Superrevisión T148 · tres pasadas y seis lentes

Fecha: 20 de noviembre de 2026. Petición: «puedes revisar el codigo con @superrevision».
Alcance: revisión del código y la trazabilidad vigente (T147), sin ejecutar el estudio real ni mutar la revisión DuckDB publicada. Arquitectura respetada: solo `software/backend.py` y `software/frontend.py`, dependencias inline PEP 723. No se hicieron commits, pushes, descargas ni publicaciones operativas.

## Línea base

- HEAD `b93ff28`; trabajo T123–T147 pendiente de versionar.
- `py_compile`, 12 suites internas, `frontend.py --verificar-ui` y Ruff `E9,F63,F7,F82,F841,B023`: verdes.
- JSON `0.1.111`/T147 y huella de sección 15 `56d9ea78…`: coherentes.

## Pasada 1 · revisión profunda y fixes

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

## Pasada 2 · re-revisión y residuales

Re-revisión de solo lectura sobre el diff con lentes de Corrección, Arquitectura/Calidad y Tests. Los hallazgos de la Pasada 1 se volvieron a comprobar en su ubicación final; no aparecieron defectos de corrección de datos. Se mantuvieron dos deudas menores justificadas (REV-1-010 y REV-1-011).

| ID | Sev. | Lente | Ubicación | Evidencia | Impacto | Fix | Estado |
|---|---|---|---|---|---|---|---|
| REV-2-001 | ⚠ | Corrección / Tests | `frontend.py:970-979`, `1532-1548` | Tras `preparar_datos` con éxito, `prepared()` limpiaba y mostraba el resultado, pero `show_load()` no refrescaba controles y `poll()` los refresca antes del callback `done`. La prueba capturaba solo la etiqueta de `start`, no el callback. | Botones `load_base`/`prepare_base` visualmente activos aunque sus guards los conviertieran en no-ops; ruta sin cobertura. | `self.refresh_controls()` al final de `prepared()` y regresión que invoca el `done` capturado y afirma `reset → load → refresh`. | Cerrado |

## Pasada 3 · verificación final

- `py_compile` sobre ambos archivos: correcto.
- Doce suites: `contratos`, `fuente`, `auditoria`, `tratamientos`, `duckdb`, `limpieza`, `medicion`, `ciencia`, `ridge`, `publicacion`, `e2e`, `integracion`: verdes.
- Tres grupos de aceptación (`_verificar_aceptacion_datos`, `_verificar_aceptacion_tratamientos`, `_verificar_calendario_aceptacion`): verdes.
- `frontend.py --verificar-ui`: verde, incluidas las nuevas regresiones de impacto, error de `poll` y mediciones.
- Ruff `E9,F63,F7,F82,F841,B023`: limpio.
- Aceptación: 48/58 acreditados, 10 parciales, `status=incomplete` por diseño. V39 `passed` depende de que `ciencia` esté `passed`.
- JSON estricto sin claves duplicadas; versión `0.1.112`, intervención T148; huella de sección 15 recalculada y coherente.
- `git diff --check`: sin errores de contenido (solo aviso LF/CRLF del entorno). `software/` contiene únicamente los dos archivos de código.

## Puntuación por lente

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

## Límites explícitos

No se certifica el recorrido científico real ni se elevan los diez parciales a aprobados. La propuesta metodológica T144 continúa sin aprobar; faltan LM real, precios/benchmark auditables, pesos FinBERT y segundo evaluador. Persisten el CSV manual de sesiones, las limitaciones del transporte Qwen y la revisión visual interactiva. No se declara completo el software ni se certifica ausencia de otros errores.
