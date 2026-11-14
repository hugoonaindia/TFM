# Instrucciones para asistentes de IA en el proyecto TFM

Estas instrucciones se aplican a toda la carpeta y sus subcarpetas. Al iniciar cualquier trabajo: leer este archivo, consultar los documentos de seguimiento y comprobar el estado de Git antes de modificar el proyecto.

## Documentos de referencia

- `DOCUMENTO_MAESTRO.md` — fuente principal del alcance vigente, decisiones, metodología y estado técnico. Ante cualquier discrepancia, prevalece el maestro.
- `DIARIO_IA.md` — registro cronológico de las intervenciones técnicas; ver «Registro de intervenciones».
- `ESPECIFICACIONES_TECNICAS.json` — representación estructurada de la especificación técnica (sección 15 del maestro). Sincronizar con el maestro en cada cambio de especificaciones, actualizando su versión documental y la huella SHA256 de la sección 15, conforme al régimen definido en su propio contenido y practicado desde T006.
- El borrador Word de la propuesta se eliminó por decisión del usuario (T011); queda en el historial de Git (`ad672f1`). Si se recupera o se redacta uno nuevo, mantenerlo coherente con el maestro.

## Estado actual

Actualización T040 (13 de noviembre de 2026): los dos puntos T011 siguientes se conservan como antecedente del reinicio. Actualmente existen `software/backend.py` y `software/frontend.py`; P03 se ha ampliado y probado sobre los primeros 100.000 registros reales de FNSPID. `All_external.csv` está descargado íntegramente y verificado por tamaño/SHA256 en `trabajo/originales/`. El recorrido completo del original, DuckDB y los análisis siguen pendientes. Estado y límites vigentes en el maestro, sección 15.18; prueba en `output/runs/T040-muestra-100000-validada/`.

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
