# Instrucciones para asistentes de IA en el proyecto TFM

Estas instrucciones se aplican a toda la carpeta y sus subcarpetas. Al iniciar cualquier trabajo: leer este archivo, consultar los documentos de seguimiento y comprobar el estado de Git antes de modificar el proyecto.

## Documentos de referencia

- `DOCUMENTO_MAESTRO.md` — fuente principal del alcance vigente, decisiones, metodología y estado técnico. Ante cualquier discrepancia, prevalece el maestro.
- `DIARIO_IA.md` — registro cronológico de las intervenciones técnicas; ver «Registro de intervenciones».
- `ESPECIFICACIONES_TECNICAS.json` — representación estructurada de la especificación técnica (sección 15 del maestro). Sincronizar con el maestro en cada cambio de especificaciones, actualizando su versión documental y la huella SHA256 de la sección 15, conforme al régimen definido en su propio contenido y practicado desde T006.
- El borrador Word de la propuesta se eliminó por decisión del usuario (T011); queda en el historial de Git (`ad672f1`). Si se recupera o se redacta uno nuevo, mantenerlo coherente con el maestro.

## Estado actual

Actualización T108 (16 de noviembre de 2026): carpeta `pruebas/` para materiales de pruebas técnicas, excluida de Git. Trasladada a ella la prueba real T107 (`pruebas/T101-muestra-real-duckdb/`, 57,3 MB) y copiados sus guiones a `pruebas/scripts/`; las rutas registradas en manifiestos describen la ubicación de origen y la identidad sigue siendo la huella. Corregido en 15.15 el nombre de la base publicada (`datos.duckdb`). Sin cambios de código. Lo demás según T107 y T100.

Actualización T107 (16 de noviembre de 2026): prueba real del pipeline completo de extremo a extremo con una muestra técnica de 20.000 registros iniciales del original. Auditoría del derivado con 0 rechazos; borrador de tres decisiones; simulación real con catálogo y Qwen3-1.7B local (870 consultas, ~37 min); 3.772 propuestas de ticker y 16.228 pendientes; plan confirmado; normalización de 20.000 filas (19.928 pendientes, 0 excluidas); revisión DuckDB `5d68f754…` activada aislada en la carpeta de la prueba (20.000 source_rows/news/procedencias, 5.448 asignaciones, 374 empresas; base 21,8 MB con huella verificada). Sin cambios de código. Nota de numeración: registrada primero como T101 y renumerada a T107 por colisión con la corrección paralela de la carga (T101, commit 8dea4d8); la prueba se ejecutó con el código de T100 y la carpeta conserva el nombre `T101-muestra-real-duckdb`. La carga real de T088 sigue condicionada a simular y confirmar su plan; las propuestas de Qwen requieren revisión.

Actualización T100 (16 de noviembre de 2026): implementada la carga inicial a DuckDB (P06) conforme a 15.20: `cargar_datos_validados` publica la revisión desde un plan confirmado y su normalización, con escritor único (`output/publicacion.sqlite`, `BEGIN IMMEDIATE` de timeout cero, `E_DATABASE_LOCKED` al competidor), revisión inmutable en `output/bases/<revision_id>/datos.duckdb` con `revision_manifest.json`, esquema v1 completo y puntero activo en la misma transacción SQLite. Dependencias inline `duckdb==2.0.0` y `pytz==2026.6` en ambos puntos de entrada; CLI `cargar`. Suite interna `duckdb` (carga, huellas, puntero, recuentos, manipulación rechazada, segunda revisión, bloqueo y cancelación) superada junto a `contratos`, `fuente`, `auditoria` y `tratamientos`; `integracion` sigue pendiente (P12). La conexión del frontend a la carga queda pendiente. La carga real de T088 espera simular y confirmar el plan (el borrador sigue con cuatro decisiones sin confirmar). Modelos de sentimiento, validación humana y análisis siguen pendientes.

Actualización T099 (16 de noviembre de 2026): revisión con superrevisión en tres pasadas. Nueva suite interna `tratamientos` que cubre borrador, simulación, confirmación y normalización con catálogo y Qwen3 simulados (rechaza un impacto manipulado y verifica recuentos, propuestas, pendientes y exclusiones); `integracion` sigue pendiente como tarea P12. Corregida una fuga de bloqueo de fichero en Windows: un cursor sqlite3 iterado parcialmente retenía el fichero tras cerrar la conexión y enmascara el error original; los recorridos de propuestas, normalización y exportación cierran ahora el cursor expresamente. Ruff (selectores de errores reales) sin hallazgos. El resto del estado es el de T098: auditoría completa T088 conservada (reauditoría redundante y T075 incompleta eliminadas con confirmación expresa), borrador de T088 sin confirmar, DuckDB, modelos, validación humana y análisis pendientes.

Actualización T098 (16 de noviembre de 2026): revisión integral y correcciones. Las suites internas `contratos`, `auditoria` y `fuente` pasan (`fuente` se corrigió por aislamiento del destino de publicación del propio test); `integracion` sigue pendiente como tarea P12. Los manifiestos de ejecución y diagnóstico registran `git_commit` y `git_dirty`. `output/runs/` conserva la auditoría completa T088; la reauditoría redundante `ff71642ad1af493c9cc7821301de684a` y la T075 incompleta se eliminaron el 16 de noviembre de 2026 con confirmación expresa del usuario (de ~107 GB a ~37 GB). El borrador de T088 tiene cuatro decisiones sin confirmar; DuckDB, modelos de sentimiento, validación humana y análisis siguen pendientes. Catálogo operativo `datos/catalogo_empresas.json` 2026-11-16.2 y botón de normalización previo a DuckDB (T092–T096). Documentación sincronizada (maestro, JSON 0.1.77) y trabajo T041–T098 versionado en Git. `.agents/` quedó excluido de Git como copia local de herramientas.

Actualización T088: la auditoría completa FNSPID terminó y sus productos están en `output/runs/T088-fnspid-completo/`. Se interpretaron los 13.057.514 registros sin rechazos. Siguen pendientes revisar las incidencias y cerrar el plan. Ver maestro 15.18.

Actualización T078: la interfaz gestiona el arranque y cierre de llama.cpp al cargar un CSV. El GGUF local se coloca en `output/modelo/`. El uso de Qwen3 se mantiene en la mitigación de auditoría previa a DuckDB. Ver maestro 15.23.

Actualización T077: la auditoría incorpora la mitigación global «Desambiguar con Qwen3 · llama.cpp» para referencias empresariales dudosas. La simulación requiere un catálogo histórico local y un servidor llama.cpp con Qwen3-1.7B para las consultas ambiguas. La preparación del catálogo y la validación con pesos reales siguen pendientes. Ver maestro 15.23.

Actualización T074 (15 de noviembre de 2026): los dos puntos T011 siguientes se conservan como antecedente del reinicio. Existen `software/backend.py` y `software/frontend.py`; P03 se probó sobre los primeros 100.000 registros reales de FNSPID, pero los archivos y productos piloto se eliminaron en T071 y deben regenerarse para repetirlos. `All_external.csv` está descargado íntegramente y verificado por tamaño/SHA256 en `datos/`; los siete CSV Yahoo están planos en la misma carpeta. La auditoría global permite revisar incidencias y guardar decisiones por tipo para todas sus filas; la interfaz se organiza en Archivo, Decisiones e Impacto. Se recorrieron los 13.057.514 registros del original: SHA256 coincide, CSV estricto sin errores ni anchos irregulares, Article no vacío en 9,56 % y los cuatro resúmenes vacíos. Para `TICKER_MISSING`, la interfaz ofrece cuatro decisiones globales; las propuestas desde titular o manuales quedan pendientes hasta implementar catálogo y evidencia. El catálogo identifica candidatos, pero no papel semántico; el LLM local se documenta como alternativa por evaluar, no como método aprobado o implementado. Falta completar auditoría P03 de duplicados, tiempo, concentración y tratamientos; DuckDB, modelos y análisis siguen pendientes. En los primeros 100.000 registros Article sí estaba vacío en todas las filas; no extrapolar una muestra al original. Yahoo Finance se convirtió en T074 a siete CSV con 169 columnas compartidas; 70.974 registros y discrepancia con las 51.272 declaradas pendiente de aclarar; no es auditoría. Estado vigente en el maestro, secciones 15.17, 15.18, 15.20, 15.23 y 15.24; los artefactos piloto/muestra fueron eliminados en T071; se conserva solo el manifiesto de adquisición FNSPID. «Seleccionar CSV…» abre directamente el diálogo nativo en `datos/` (T074; GUI verificada en T073).

- El software se reinicia desde cero por decisión del usuario (T011): los árboles anteriores de `software/`, `output/` y `tmp/` se eliminaron deliberadamente y no deben restaurarse sin petición expresa. La auditoría de FNSPID de T010 debe repetirse: sus productos no versionados se perdieron con el reinicio.
- Tras T040 existen implementación parcial (P01–P03) y una prueba real sobre 100.000 registros; no hay aún resultados del estudio. Las versiones del entorno decididas en T010 (uv 0.13.7, Python 3.14.7, torch 2.11.0+cu128, CUDA verificada en RTX 5070 Ti) permanecen como referencia para las dependencias.

## Arquitectura decidida (T011): dos archivos

**Regla principal: el software completo son solo dos archivos; la documentación vive aparte.**

- En `software/` solo existen dos archivos de código: `backend.py` y `frontend.py`. No añadir más archivos de código (ni `scripts/`, `notebooks/`, `pyproject.toml`, `uv.lock` o `README.md`) sin petición expresa del usuario.
- `software/backend.py` — ejecución: toda la lógica científica (datos, validación, calendario, sentimiento, variables, análisis, gráficos y coordinación de ejecuciones), organizada internamente por responsabilidades. Nunca importa `frontend.py`.
- `software/frontend.py` — presentación y explicación con CustomTkinter. Importa `backend.py`; no contiene lógica científica. Punto de entrada: `uv run software/frontend.py`.
- Las dependencias se declaran dentro de cada archivo (metadatos inline PEP 723 que `uv` lee al ejecutar); no hay instalación persistente.
- Los datos y productos de las ejecuciones se guardan en carpetas de trabajo separadas del código, sin añadir más archivos de código.
- La documentación del proyecto (este archivo, diario, maestro, JSON, bibliografía) vive en la raíz de `TFM/`, aparte del software.
- Es una decisión de arquitectura, no un estado implementado: el detalle y las condiciones están en la sección 15 del maestro.

## Registro de intervenciones

1. Registrar únicamente peticiones sobre desarrollo de software y trabajo técnico: arquitectura, código, configuración, dependencias, adquisición y procesamiento de datos, ejecución de modelos, análisis implementado, pruebas y depuración. No registrar brainstorming, elección de tema, redacción académica, formato de documentos ni mantenimiento administrativo de este registro.
2. Cada petición técnica abre una entrada `TNNN` consecutiva de tres dígitos (comprobar el diario para tomar el siguiente identificador libre), conservando el prompt literal y ampliándola con las decisiones y comprobaciones posteriores de la misma conversación. No incorporar retrospectivamente conversaciones anteriores.
3. Indicar fecha conocida, herramienta, finalidad, información utilizada, acciones realizadas, archivos afectados y comprobaciones efectivamente ejecutadas. No inventar horas, versión del modelo, resultados, datos descargados ni revisiones humanas.
4. Distinguir petición, propuesta de la IA, decisión expresamente aceptada y trabajo ejecutado. Señalar lo pendiente y cualquier limitación material.
5. Actualizar el maestro cuando cambien alcance, datos, método, especificaciones o estado técnico, y sincronizar en el mismo caso el JSON con su versión documental y huella. Referenciar el identificador técnico del diario; los cambios de alcance académico pueden actualizar el maestro sin generar entrada en el diario.
6. Al terminar una intervención, completar su entrada con resultado y validación; si queda interrumpida, dejarla como pendiente. No afirmar que se ha actualizado un archivo sin haberlo guardado.
7. Dentro del alcance técnico, registrar fuentes, código, tratamiento de datos, modelos, decisiones de implementación y validación. No guardar secretos, claves ni datos personales innecesarios; si un prompt contiene secretos, redactarlos y señalar la omisión.

## Integridad y trazabilidad

- El diario y el maestro son acumulativos: no borrar versiones anteriores de decisiones; documentar correcciones mediante una nueva entrada o nota fechada.
- No reconstruir entradas de conversaciones anteriores ni atribuir timestamps desconocidos; el diario no es una exportación completa de las conversaciones.
- No usar la cotización posterior para etiquetar el sentimiento humano. No presentar hipótesis como resultados ni asociaciones observacionales como causalidad.
- Registrar versiones de datos, modelos, dependencias e instrucciones cuando se conozcan y las semillas cuando se utilicen; marcar como pendientes las desconocidas.
- Toda afirmación de revisión, prueba o descarga debe corresponder a una acción realizada. Distinguir siempre las decisiones propuestas por la IA de las confirmadas por el usuario.
- La autoría, el contraste de fuentes, la interpretación y las conclusiones académicas corresponden al estudiante o grupo. El diario técnico es parcial y no sustituye la declaración académica completa.

## Uso de estas instrucciones

Este archivo se llama `AGENTS.md` para que los agentes compatibles lo descubran en el proyecto. Su existencia no garantiza que otras aplicaciones o chats fuera de esta carpeta lo lean. Para trabajar fuera del proyecto, aportar estas instrucciones y los documentos de seguimiento.
