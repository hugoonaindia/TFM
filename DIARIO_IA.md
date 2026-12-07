# Diario técnico de prompts y uso de IA

Fecha de apertura: 9 de noviembre de 2026.

## Alcance

Este diario registra peticiones e intervenciones de IA en el trabajo técnico del TFM, como arquitectura, programación, configuración, adquisición y limpieza de datos, ejecución de modelos, análisis implementado, pruebas y depuración. Las entradas conservan los prompts disponibles, las decisiones que constan y las comprobaciones realizadas.

El registro documenta el apoyo técnico. Su alcance parcial se estableció al retirar las entradas retrospectivas por petición del usuario. La declaración académica corresponde al anexo de la memoria y debe recoger las herramientas, la finalidad y el alcance real de cualquier uso de IA generativa en el TFE, según la guía de la UNIR (pág. 11). El diario aporta evidencia de los usos técnicos y las decisiones registradas.

Nota de autoría (6 de diciembre de 2026). El estudiante confirma que realiza el TFM de forma individual y que tomó las decisiones del trabajo. Las entradas documentan las propuestas de la IA y las tareas de implementación, análisis y documentación que realizó, junto con las decisiones que el autor adoptó.

Para seguir el proceso, véanse T001–T011 para las decisiones de arquitectura, T117–T119 para el tratamiento de los datos y la vinculación empresarial, T144 y T154 para el protocolo y su aprobación, T159 y T163–T167 para Ridge y los contrastes, T177 para la población, T185–T199 para la ejecución definitiva y T200 para las evidencias publicadas.

## Estado

Última intervención técnica: T203, limpieza de la publicación en GitHub. Especificación 0.1.168 (T201).

## Plantilla de entrada técnica

Identificador: TNNN

Fecha y hora conocidas:

Herramienta y versión del modelo si se conoce:

Prompt literal:

Objetivo técnico e información utilizada:

Propuesta y acciones de la IA:

Código y archivos afectados:

Versiones de datos modelos y dependencias:

Pruebas o comprobaciones efectivamente realizadas:

Resultados limitaciones y pendientes:

Decisiones y revisión humana:

Estado de cierre:

La plantilla no representa una intervención ejecutada. No inventar resultados, fechas, versiones ni validaciones.

## T001 · Definición del stack y del procedimiento de desarrollo

- Fecha conocida: 9 de noviembre de 2026. Hora no registrada.
- Herramienta: Codex de escritorio; versión exacta del modelo no registrada.
- Prompt literal: «Quiero que elijamos el stack tecnologico y la forma de proceder con el software y que todo eso quede reflejado en un diario de IA».
- Objetivo técnico: acordar arquitectura, herramientas y fases de desarrollo para el estudio definido en el maestro. Esta entrada registra planificación de software, no elección del tema académico.
- Información utilizada: lectura de `AGENTS.md`, `DIARIO_IA.md`, `DOCUMENTO_MAESTRO.md` y extracción del texto del borrador Word vigente.
- Propuesta de la IA, pendiente de aceptación: Python con uv para gestionar el entorno; pandas y PyArrow para tablas y archivos Parquet; Transformers y PyTorch para FinBERT; scikit-learn para Ridge; linearmodels y statsmodels como herramientas candidatas para panel y contrastes, con inferencia pendiente de diseño; Matplotlib y seaborn para gráficos; pytest para comprobaciones críticas; Git para versiones. Scripts como ejecución reproducible y notebooks para exploración.
- Alternativas para discutir: ejecución local como base, ejecución híbrida local/nube para FinBERT si el equipo lo requiere, o trabajo principalmente en notebooks en la nube. No se ha elegido ninguna.
- Procedimiento propuesto: acordar entorno y recursos; auditar una muestra de datos y sus condiciones de uso; fijar muestra y reglas temporales; implementar preparación y sentimiento; validar etiquetas humanas; fijar inferencia y particiones antes de observar resultados; ejecutar análisis y exportar tablas y figuras. Registrar en cada intervención técnica el prompt, cambios, comprobaciones y pendientes.
- Trabajo ejecutado: revisión documental y apertura del registro técnico. Archivos afectados: `DIARIO_IA.md` y `DOCUMENTO_MAESTRO.md`. Sin código empírico generado ni dependencias instaladas.
- Versiones: Python, bibliotecas, datos, diccionario, checkpoint y semillas pendientes de fijar. No se han descargado datos ni ejecutado modelos.
- Comprobaciones realizadas: lectura de los documentos Markdown y extracción del texto del DOCX. Sin revisión visual del Word ni pruebas de software en esta intervención.
- Decisiones humanas: el usuario solicita elegir conjuntamente el stack y documentar el proceso. No ha aceptado todavía herramientas ni plataforma de ejecución.
- Resultado y limitaciones: propuesta inicial documentada; faltan preferencias de trabajo, recursos de ejecución y cierre de decisiones. No hay resultados empíricos.
- Estado: pendiente de acuerdo sobre stack y procedimiento; revisión documental realizada.

## T002 · Modularidad, explicabilidad y entorno de ejecución

- Fecha conocida: 9 de noviembre de 2026; hora no registrada. Herramienta: Codex de escritorio; versión exacta del modelo no registrada.
- Prompt literal: «trabajamos de forma local y usando scripts para ejecutar y notebooks para explorar y explicar.me gustaria una estructura modular que permitiera entender muy bien como funciona el proyecto.Hacemos incapie en la explicabilidad.para la parte tecnica quiza seria ideal todo en google colab? que me sugieres?».
- Objetivo e información utilizada: precisar arquitectura y entorno a partir del maestro, T001 y las preferencias expresas del usuario.
- Decisiones aceptadas por el usuario: trabajo local, scripts para ejecutar, notebooks para explorar y explicar; estructura modular y énfasis en explicabilidad. La pregunta posterior sobre Colab se interpreta como alternativa abierta a valoración, no como aprobación de una migración.
- Propuesta de la IA: mantener el proyecto local con VS Code y Jupyter, y reservar Colab como apoyo opcional para FinBERT si una medición de rendimiento lo justifica. Colab ejecutaría el mismo código modular, sin mantener otra implementación. No se ha comprobado el hardware ni se garantiza disponibilidad de GPU en Colab.
- Arquitectura propuesta: `src/tfm/` con módulos de datos, validación, calendario, sentimiento, variables, análisis y gráficos; `scripts/` para etapas ejecutables; `notebooks/` para exploración y explicación; `configs/`, `tests/`, `data/` y `output/` para configuración, comprobaciones, datos y resultados. Estructura pendiente de acuerdo e implementación.
- Explicabilidad propuesta: documentar entradas, salidas, supuestos y ejemplos de cada módulo; conservar motivos de exclusión y transformaciones; mostrar palabras del diccionario y probabilidades de FinBERT junto a sus limitaciones; explicar coeficientes y contrastes sin atribuir causalidad. Las probabilidades de FinBERT no explican por sí solas el razonamiento interno del modelo. Notebooks que importen funciones del proyecto y puedan ejecutarse en orden desde una sesión limpia.
- Trabajo ejecutado y archivos afectados: actualización de `DIARIO_IA.md` y `DOCUMENTO_MAESTRO.md`. No se han creado módulos, instalado herramientas ni ejecutado modelos.
- Versiones de datos, bibliotecas y modelos: pendientes; no se han empleado semillas ni descargado datos.
- Comprobaciones: lectura del registro T001 y de la sección técnica del maestro; comprobación posterior de presencia de T002 en ambos archivos. Sin pruebas de código empírico.
- Resultado: preferencias registradas y recomendación preparada. Pendiente: elegir local con apoyo opcional o Colab como entorno principal, cerrar herramientas y aprobar arquitectura antes de implementar.
- Estado: consulta respondida; diseño técnico pendiente de acuerdo. Sin revisión humana de esta propuesta todavía.

## T003 · Confirmación de ejecución íntegramente local

- Fecha conocida: 9 de noviembre de 2026; hora no registrada. Herramienta: Codex de escritorio; versión exacta del modelo no registrada.
- Prompt literal: «todo local tengo pc potente».
- Objetivo e información utilizada: cerrar la plataforma de ejecución a partir de T001, T002 y la confirmación del usuario.
- Decisión expresamente aceptada: todo el procesamiento, incluido FinBERT, se ejecutará en el PC local. Colab deja de formar parte de la propuesta vigente. Se mantienen scripts para ejecutar, notebooks para explorar y explicar, modularidad y explicabilidad.
- Información aportada por el usuario: dispone de un PC potente. No se han comprobado componentes, memoria, GPU, compatibilidad ni rendimiento.
- Propuesta y pendientes: mantener VS Code y Jupyter locales como herramientas propuestas; comprobar el entorno antes de fijar versiones de Python, PyTorch y eventual aceleración por GPU. El stack detallado y el diseño modular no quedan aprobados automáticamente por esta elección de plataforma.
- Trabajo ejecutado: actualización de este diario y del maestro. Archivos afectados: `DIARIO_IA.md` y `DOCUMENTO_MAESTRO.md`. Sin instalaciones, código empírico, descargas ni ejecución de modelos.
- Versiones y semillas: pendientes, sin cambios.
- Comprobaciones realizadas: lectura de T001/T002 y de la sección técnica del maestro; lectura posterior de las líneas incorporadas para comprobar su guardado. No se han ejecutado pruebas de software ni inspeccionado el equipo.
- Resultado y estado: decisión sobre ejecución local cerrada y registrada; preparación del entorno y cierre del diseño técnico pendientes.

## T004 · Adopción de principios SOLID

- Fecha conocida: 9 de noviembre de 2026; hora no registrada. Herramienta: Codex de escritorio; versión exacta del modelo no registrada.
- Prompt literal: «Vamos a seguir los principios SOLID».
- Objetivo e información utilizada: incorporar SOLID como requisito de arquitectura, utilizando las instrucciones del proyecto, el diario y el estado técnico del maestro.
- Decisión expresa del usuario: seguir los principios SOLID. Se mantienen ejecución local, modularidad y explicabilidad.
- Aplicación propuesta por la IA: responsabilidad única para lectura, limpieza, alineación temporal, sentimiento y análisis; extensión mediante implementaciones de contratos pequeños; sustitución de analizadores que respeten entradas, salidas y semántica documentadas; interfaces separadas por capacidad; dependencias de implementaciones concretas proporcionadas en los puntos de entrada de scripts y notebooks. Diccionario y FinBERT compartirían un contrato mínimo, preservando puntuaciones nativas y sus diferencias de escala. Las explicaciones específicas de cada método tendrían capacidades separadas.
- Criterio de simplicidad propuesto: usar funciones para transformaciones sencillas y clases o Protocol cuando aporten un contrato útil; favorecer composición. No crear jerarquías, interfaces o sistemas de extensiones por anticipación. SOLID mejora la comprensión del software, pero no convierte por sí solo a FinBERT en un modelo interpretable.
- Trabajo ejecutado: actualización de `DIARIO_IA.md` y `DOCUMENTO_MAESTRO.md`; sin generación de código empírico ni instalación de dependencias.
- Versiones, datos, modelos y semillas: sin cambios; pendientes de fijar.
- Comprobaciones realizadas: lectura de instrucciones, últimas entradas del diario y sección técnica del maestro; lectura posterior de los bloques añadidos. Sin pruebas de software, puesto que no se ha implementado código en esta intervención.
- Resultado y estado: SOLID queda registrado como requisito aceptado. Los contratos concretos y la arquitectura detallada siguen siendo propuestas pendientes de diseño e implementación; no se afirma conformidad de código aún inexistente.

## T005 · Desarrollo de la especificación técnica del maestro

- Fecha conocida: 9 de noviembre de 2026; hora no registrada. Herramienta: Codex de escritorio; versión exacta del modelo no registrada.
- Prompt literal: «vamos a la parte mas tecnica del proyecto, quiero que empecemos a desarrollar el documento maestro poniendo la parte tecnica».
- Objetivo e información utilizada: desarrollar la sección técnica del maestro a partir del alcance vigente, T001–T004 y la propuesta de notebooks conversada. No se reconstruye una entrada de la conversación anterior.
- Decisiones humanas confirmadas: ejecución local, scripts y notebooks con funciones distintas, modularidad, explicabilidad y SOLID. El usuario autoriza desarrollar el documento; no se atribuye aprobación automática al stack ni al detalle nuevo.
- Propuesta de la IA: sección 15 con stack razonado, árbol de carpetas, responsabilidades, contratos de datos, etapas y artefactos, configuración y manifiestos, recorrido de notebooks, explicabilidad en tres niveles, pruebas críticas y fases. Se explicitan las decisiones metodológicas todavía abiertas.
- Trabajo ejecutado: ampliación de `DOCUMENTO_MAESTRO.md` y nueva entrada en `DIARIO_IA.md`. Sin código empírico generado, instalaciones, creación de la estructura propuesta, descargas ni ejecución de modelos. El borrador Word no se modifica porque no se ha solicitado su actualización.
- Versiones de datos, modelos, dependencias y semillas: pendientes; sin cambios ni fuentes externas consultadas en esta intervención.
- Comprobaciones realizadas: lectura del maestro y últimas entradas del diario; revisión textual posterior de las subsecciones incorporadas, continuidad de identificadores y presencia de requisitos y pendientes. No se han ejecutado pruebas de software ni comprobado compatibilidad del stack.
- Resultado y limitaciones: primera especificación técnica redactada para revisión, con estado de implementación explícito. Pendientes de cierre: herramientas y versiones, contratos definitivos tras inspección de datos, reglas de medición, calendario e inferencia y evaluación temporal.
- Estado de cierre: redacción solicitada completada; revisión del usuario e implementación pendientes.

## T006 · Archivo JSON de especificaciones técnicas

- Fecha conocida: 9 de noviembre de 2026; hora no registrada. Herramienta: Codex de escritorio; versión exacta del modelo no registrada.
- Prompt literal: «quiero que creemos un archivo .json con todas las specs tecnicas aparte de documento maestro».
- Objetivo e información utilizada: crear una representación separada y estructurada de las especificaciones a partir de `DOCUMENTO_MAESTRO.md`, especialmente sección 15 y restricciones de las secciones 5–9, las instrucciones del proyecto y las últimas entradas del diario.
- Decisión humana: crear un archivo JSON adicional. No implica aprobar el stack ni resolver decisiones pendientes.
- Propuesta y trabajo ejecutado: creación de `ESPECIFICACIONES_TECNICAS.json`, versión documental 0.1.0, con requisitos confirmados, entorno conocido y desconocido, stack propuesto, formatos, estados e íntegro contenido de las once subsecciones técnicas y cinco secciones metodológicas. Los bloques narrativos, tablas y listas conservan su contenido Markdown dentro de la estructura JSON. Se registra una huella SHA256 de la sección 15 para detectar desajustes y se documenta el mantenimiento conjunto con el maestro.
- Archivos afectados: `ESPECIFICACIONES_TECNICAS.json`, `DOCUMENTO_MAESTRO.md` y `DIARIO_IA.md`. Código auxiliar de generación ejecutado en memoria con Python; no se crea código empírico ni se modifica el borrador Word.
- Versiones de datos, modelos, dependencias y semillas: continúan pendientes; 0.1.0 identifica el documento, no un programa. Sin descargas, instalaciones ni ejecución de modelos.
- Comprobaciones realizadas: parseo JSON estricto sin claves duplicadas ni constantes no estándar; comprobación de once subsecciones y cinco referencias metodológicas; cotejo íntegro de bloques con el maestro, huella de sección 15 y requisitos locales/SOLID. Comprobación de presencia de T006 y de referencia al JSON en el maestro.
- Resultado y límites: archivo JSON documental completo y válido respecto al maestro leído; no es configuración ejecutable ni JSON Schema y no constituye validación de compatibilidad o de software empírico.
- Estado de cierre: archivo solicitado creado y verificado; revisión humana del contenido y cierre del diseño técnico pendientes.

## T007 · Revisión de las especificaciones técnicas

- Fecha conocida: 9 de noviembre de 2026; hora no registrada. Herramienta: Codex de escritorio con revisión independiente de un subagente; versión exacta de los modelos no registrada.
- Prompt literal: «revisa las specs tecnicas para asegurarnos que no hay errores».
- Objetivo e información utilizada: revisar coherencia documental, contratos, tiempo, medición, inferencia, predicción y reproducibilidad en el maestro y JSON. Lectura de instrucciones, especificaciones, restricciones metodológicas y entradas recientes. Sin fuentes externas ni revisión humana nueva.
- Hallazgos: ámbito de claves de agregados/panel insuficientemente explícito para combinar revisiones; zonas horarias no operacionalizadas; ausencia de rejilla para días sin noticias; frontera ambigua entre validación y métricas; protocolo Ridge incompleto; registro de código modificado y caché insuficiente para reproducibilidad. Además, faltaban condiciones operativas para FinBERT, composición de rendimientos y exposición histórica del checkpoint. El formato largo/ancho del panel, ponderación de fechas con igual entrada y política de reentrenamiento siguen pendientes.
- Propuesta y trabajo ejecutado: aclaraciones en 15.4–15.7 y nueva sección 15.12 del maestro; revisión independiente de solo lectura con ocho hallazgos priorizados, incorporados como correcciones o pendientes explícitos. JSON sincronizado a versión documental 0.1.1, con doce subsecciones técnicas y seis secciones metodológicas (ahora también sección 4 sobre hipótesis), huella renovada y metadatos de revisión. Se conservan decisiones históricas del diario y se añade control de cambios al maestro.
- Archivos afectados: `DOCUMENTO_MAESTRO.md`, `ESPECIFICACIONES_TECNICAS.json` y `DIARIO_IA.md`. Código auxiliar ejecutado en memoria para sincronizar y comprobar documentos; sin implementación empírica ni cambios en Word.
- Versiones de datos, modelos, dependencias y semillas: pendientes, sin descargas ni instalaciones. 0.1.1 es versión del documento JSON.
- Comprobaciones efectivamente realizadas: parseo JSON estricto rechazando claves duplicadas y constantes no estándar; cotejo íntegro de las doce subsecciones y seis referencias con el maestro; SHA256 coincidente de sección 15; bloques de código cerrados; requisitos confirmados, estado local y hardware sin verificar conservados; presencia de las aclaraciones críticas.
- Resultado y límites: omisiones documentales corregidas o convertidas en condiciones explícitas de avance. No se certifica ausencia total de errores, compatibilidad del stack, calidad de datos ni validez de resultados empíricos. No hay software empírico ejecutado. Faltan auditoría, entorno, contratos finales y cierre de decisiones metodológicas antes de resultados.
- Decisiones humanas: autorización para revisar; no se atribuye aprobación de las alternativas metodológicas nuevas.
- Estado de cierre: revisión documental y sincronización completadas; implementación, verificaciones empíricas y decisiones pendientes continúan abiertas.


## T008 · Cotejo del JSON y del maestro

- Fecha conocida: 9 de noviembre de 2026; hora no registrada. Herramienta: Codex de escritorio; modelo indicado por la sesión: GPT-6 Astra.
- Prompt literal: «revisa el . json y el documento maestro».
- Finalidad e información utilizada: cotejo del JSON, maestro y registro reciente; revisión de coherencia documental tras T007.
- Hallazgos: el contenido técnico y la huella coincidían antes de editar. Las entradas M003 y M005 estaban dispersas y fuera de orden; el título de sección 15 seguía indicando primera versión; los antecedentes T001/T002 podían confundirse con propuestas vigentes sobre Colab.
- Acciones: centralización de M001–M005 en el control de cambios sin eliminar su contenido, adición M006, identificación explícita de antecedentes y título revisado. JSON sincronizado a versión documental 0.1.2. Sin nuevas decisiones metodológicas ni implementación.
- Archivos afectados: DOCUMENTO_MAESTRO.md, ESPECIFICACIONES_TECNICAS.json y DIARIO_IA.md. Versiones de dependencias, modelos, datos y semillas siguen pendientes.
- Comprobaciones realizadas: parseo con rechazo de claves duplicadas; cotejo previo íntegro de bloques técnicos y referencias metodológicas; SHA256 previo correcto; cotejo posterior de doce subsecciones, identificadores consecutivos y conservación/orden M001–M006. Sin pruebas empíricas ni comprobación de compatibilidad del entorno.
- Resultado: documentos coherentes y referencias históricas aclaradas. El JSON sigue siendo una especificación documental con bloques Markdown, no una configuración ejecutable. Persisten decisiones abiertas sobre datos, calendario, contratos finales, inferencia y Ridge.
- Decisión humana: revisar ambos archivos; no aprobación automática de propuestas. Estado: revisión documental completada, validación empírica pendiente.

## T009 · Creación de la carpeta de software y esqueleto del proyecto de sentimiento

- Fecha conocida: 10 de noviembre de 2026; hora no registrada. Herramienta: OpenCode; modelo indicado por la sesión: GLM-5.3-Flash Free (versión exacta no registrada).
- Prompt literal: «podemos crear una carpeta dentro para el software, vamos darle una vuelta y comenzar el desarrollo del pryecto de sentimiento».
- Objetivo técnico e información utilizada: crear la carpeta del software dentro de `TFM/` y arrancar el desarrollo del proyecto de sentimiento, conforme al maestro (sección 15), el JSON de especificaciones y T001–T008. Sin fuentes externas ni datos descargados.
- Decisión humana expresa (vía pregunta de la IA): carpeta `software/` como contenedor único del software, con documentos y `Documentacion_teorica/Bibliografia/` en la raíz; alcance de la intervención «estructura + esqueleto», sin instalar dependencias todavía.
- Propuesta y acciones de la IA: crear el árbol adaptado de 15.3 dentro de `software/`, con `pyproject.toml` (diseño `src/`, dependencias propuestas sin fijar versiones), `.gitignore`, `README.md` con estado y pendientes, `configs/estudio.toml` con valores metodológicos pendientes declarados como tales (sin valores por defecto que parezcan decisiones aceptadas), módulos `src/tfm/` con docstrings de responsabilidad y límite, primer módulo base `contratos.py` con `AnalizadorSentimiento` (`typing.Protocol`) conforme a T004, y prueba unitaria de juguete del contrato en `tests/unitarios/`.
- Código y archivos afectados: creados `software/README.md`, `software/pyproject.toml`, `software/.gitignore`, `software/configs/estudio.toml`, `software/src/tfm/__init__.py`, `software/src/tfm/contratos.py`, `software/src/tfm/configuracion.py`, `__init__.py` de `datos`, `validacion`, `calendario`, `sentimiento`, `variables`, `analisis`, `graficos` y `ejecucion`, `software/tests/unitarios/test_contratos.py`, y `.gitkeep` en `scripts/`, `notebooks/`, `tests/integracion/`, `data/{raw,interim,processed}` y `output/{documentos,runs}`. Actualizados `DIARIO_IA.md`, `DOCUMENTO_MAESTRO.md` (15.3, sección 12 y control de cambios) y `ESPECIFICACIONES_TECNICAS.json` (sincronización 0.1.3). No se modificó el borrador Word ni se generó código empírico ejecutable.
- Versiones de datos, modelos y dependencias: sin cambios. Dependencias declaradas en `pyproject.toml` como propuesta sin instalar ni bloquear (sin `uv.lock`); versión de Python pendiente; checkpoint y revisión de FinBERT, versión del diccionario y biblioteca de calendario bursátil pendientes. Sin semillas ni datos.
- Pruebas o comprobaciones efectivamente realizadas: verificación de sintaxis de los cuatro ficheros Python con `python -m py_compile` (resultado correcto); listado recursivo de `software/` para confirmar el árbol completo. No se ejecutaron las pruebas de pytest ni se instaló el paquete: falta el entorno fijado. No se comprobó compatibilidad CUDA ni hardware.
- Resultados, limitaciones y pendientes: esqueleto creado y sintácticamente válido; el contrato de sentimiento es una propuesta sin implementaciones reales. Pendientes: instalar y fijar entorno (uv, `.venv`, `uv.lock`, GPU/CPU), inicializar Git (no decidido por el usuario), auditar FNSPID y licencia, cerrar esquema real y contratos de datos, y las decisiones metodológicas ya listadas en 15.11.
- Decisión humana adicional pendiente: si el paquete `tfm` se instala en modo editable cuando exista entorno; si Git se inicializa en `TFM/` o solo en `software/`.
- Estado de cierre: estructura y esqueleto solicitados creados y comprobados; entorno, datos y lógica empírica pendientes.

## T010 · Entorno fijado, Git inicializado y auditoría de acceso a FNSPID

- Fecha conocida: 10 de noviembre de 2026; hora no registrada. Herramienta: OpenCode; modelo indicado por la sesión: GLM-5.3-Flash Free (versión exacta no registrada).
- Prompt literal: «adelante con los 3» (respuestas de la IA anteriores: 1) fijar entorno con uv; 2) inicializar Git; 3) auditar FNSPID: muestra y licencia). Decisiones del usuario en el transcurso: identidad real de Git y repositorio con alcance en toda la carpeta `TFM/`.
- Objetivo técnico e información utilizada: ejecutar los tres pasos propuestos tras T009, conforme al maestro (15.2, 15.11 fase 1, sección 14), el diario y los scripts auxiliares de auditoría guardados en el directorio temporal de la herramienta.
- Acciones de la IA y hallazgos, en orden:
  1. Inventario: Python 3.11.9 (CPython), Git 2.56.0.windows.2, uv no instalado. GPU NVIDIA GeForce RTX 5070 Ti (16 GB VRAM, controlador 621.14, CUDA UMD 13.5), RAM 31,1 GB, 300,7 GB libres en disco. Sin secretos ni identificadores personales registrados.
  2. Instalación de uv 0.13.7 vía `pip --user`. Configuración de índice explícito cu128 para PyTorch en `software/pyproject.toml` (Blackwell sm_120 requiere ruedas cu128, PyTorch 2.7+). `uv sync` en `software/`: `.venv` con Python 3.14.7 (elegido por uv al exigir solo >=3.11), 70 paquetes y `uv.lock` generado. Versiones fijadas: torch 2.11.0+cu128, transformers 5.22.2, pandas 3.1.1, numpy 2.5.4, pyarrow 26.0.1, scikit-learn 1.9.1, linearmodels 7.1, statsmodels 0.15.0, matplotlib 3.11.2, seaborn 0.13.2, pytest 9.2.0, ruff 0.17.4, huggingface-hub 2.4.0, tokenizers 0.23.3. El paquete `tfm` se instaló en modo editable.
  3. Verificaciones ejecutadas: CUDA disponible (`torch.cuda.is_available()` = True, dispositivo RTX 5070 Ti); `pytest` sobre `tests/` (3 pasadas); `ruff check` (2 avisos UP035 corregidos automáticamente en `contratos.py`; segunda pasada limpia); `py_compile` previo de T009.
  4. FNSPID vía API pública de Hugging Face: dataset `Zihan1004/FNSPID` público, sin gated, ~19.991 descargas acumuladas; tarjeta sin licencia declarada y README de la tarjeta vacío (0 bytes). Ficheros: `Stock_news/All_external.csv` (5,73 GB), `Stock_news/nasdaq_exteral_data.csv` (23,23 GB), `Stock_price/full_history.zip` (589,5 MB). README de GitHub del proyecto (nota de 24/07/2025): mantenimiento detenido y «todos los derechos para uso comercial y de investigación liberados»; sin identificador SPDX formal. Resultado guardado en `software/data/raw/fnspid/metadatos_consulta.json`.
  5. Muestras parciales por HTTP Range (3 MB iniciales y 1 MB intermedio por CSV; sin descarga completa): `nasdaq_exteral_data.csv` con 12 columnas (índice sin nombre, Date, Article_title, Stock_symbol, Url, Publisher, Author, Article y 4 resúmenes automáticos); en el trozo inicial 42 filas completas (artículos largos), nulos: Publisher 26,2 %, Author 54,8 %, Article 28,6 %, y 54,8 % de filas con 00:00:00 en la fecha. `All_external.csv` con 11 columnas; en su trozo inicial 7.506 filas completas con Author, Article y los cuatro resúmenes 100 % nulos (titulares sin texto) y 97,0 % de filas con 00:00:00. Cabecera con final CRLF detectada en All_external. Estos porcentajes valen SOLO para la muestra, no para todo el dataset. Trozos y resumen guardados en `software/data/raw/fnspid/muestras/`.
  6. Git: identidad del usuario derivada de su cuenta de GitHub (login `hugoonaindia`; identificador numérico y correo noreply omitidos en esta entrega, configurados solo en el repositorio local). `.gitignore` en la raíz (excluye `.venv`, `data/`, `output/runs/`, PDFs de `Documentacion_teorica/Bibliografia/`, `tmp/docx_qa/`, `tmp/pdf_read_deps/` y la guía externa) y `.gitattributes` con `* text=auto`. Primer commit `ad672f1` con 130 ficheros versionados (el recuento de objetos mostró `size-pack 0`, normal en repositorio nuevo sin gc).
- Archivos afectados: `software/pyproject.toml` (índice cu128), `software/uv.lock` y `software/.venv` (creados por uv), `software/src/tfm/contratos.py` (imports corregidos por Ruff), `software/data/raw/fnspid/` (metadatos y muestras), `.gitignore`, `.gitattributes`, `software/README.md`, `software/configs/estudio.toml`, `DIARIO_IA.md`, `DOCUMENTO_MAESTRO.md`, `ESPECIFICACIONES_TECNICAS.json` (0.1.4). Sin descargas completas de datos, sin modelos de sentimiento ejecutados y sin resultados empíricos.
- Versiones de datos, modelos y dependencias: las listadas en el punto 2; FinBERT aún no descargado ni ejecutado (checkpoint `ProsusAI/finbert` propuesto, revisión pendiente); diccionario LM no descargado; sin semillas.
- Comprobaciones efectivamente realizadas: las de los puntos 3–5 y `git log`/`git status` tras el commit. No se ha leído ni probado FinBERT; no se ha auditado el dataset completo (solo muestras); no se han descargado precios.
- Resultados, limitaciones y pendientes: fase 1 de 15.11 (entorno y compatibilidad) cerrada con diagnóstico positivo. Pendientes: auditoría sistemática completa de FNSPID (cobertura, duplicados, calidad temporal en todo el conjunto), elección del fichero de noticias principal, descarga de `full_history.zip`, licencia formal, empresas y periodo, contratos de datos, y las decisiones metodológicas de 15.11. La venv usa Python 3.14.7 aunque el sistema tenía 3.11.9: ambas versiones satisfacen `requires-python >=3.11`; fijar esta elección como definitiva en el maestro.
- Decisiones humanas: identidad real de Git (vía su cuenta de GitHub) y alcance del repositorio en toda `TFM/`.
- Estado de cierre: los tres pasos ejecutados y verificados; auditoría completa de datos y siguientes fases pendientes.

## T011 · Redefinición de AGENTS.md, reinicio del software y decisión de arquitectura backend/frontend

- Fecha conocida: 11 de noviembre de 2026; hora no registrada. Herramienta: OpenCode; modelo de la sesión: Big Pickle (proveedor opencode); versión exacta no registrada.
- Prompts literales: «quiero revisar y redifinir agents.md» y, como corrección de rumbo posterior, «es muy importante que agents refleje que solo tiene que haber 2 archivos, frontend y backend y la documentacion aparte». Decisiones expresadas en la misma conversación: el borrado de `software/`, `output/` y `tmp/` fue intencionado («Borrado intencionado»); «registrare el el diario la nueva decision.Dos archivos front end y backend ,ajusta los documentos a esta decision»; objetivos de la redefinición: «Alinearlo con la realidad, Reorganizar y simplificar»; confirmaciones puntuales: el borrador Word también se eliminó deliberadamente («Intencionado también»), CustomTkinter decidido para el frontend («Sí, decidido»), registro como T011 y commit al terminar («Sí, commit T011»); tras la corrección: los dos archivos son `software/backend.py` y `software/frontend.py`, en `software/` solo existen esos dos archivos sin `pyproject.toml` ni `uv.lock` («Solo los 2 archivos»; dependencias inline PEP 723 leídas por `uv`), y las responsabilidades de la sección 15 se organizan dentro de `backend.py` («Dentro de backend.py»).
- Objetivo técnico e información utilizada: revisar y redefinir `AGENTS.md` alineándolo con la realidad del proyecto y registrar la decisión de arquitectura. Información: lectura de `AGENTS.md`, `DIARIO_IA.md`, `DOCUMENTO_MAESTRO.md`, `ESPECIFICACIONES_TECNICAS.json`, `software/README.md` (recuperado del historial de Git porque la carpeta está vacía) y del estado del repositorio (`git status`, `git log`, `git show`, `git diff`).
- Hallazgos de la IA antes de modificar nada:
  1. Un único commit (`ad672f1`, T010) y borrados sin confirmar de todos los ficheros versionados bajo `software/`, `output/` y `tmp/`; carpeta `software/` vacía.
  2. Los productos no versionados de la auditoría de FNSPID de T010 (`software/data/raw/fnspid/`) se perdieron con el borrado; no son recuperables desde Git.
  3. El `AGENTS.md` en disco contenía una sección «Arquitectura del software (T012)» sin entrada T011/T012 en este diario ni constancia en el maestro, atribuida a una sesión no registrada.
  4. Discrepancia de sincronización: M008 y T010 anunciaban «JSON sincronizado a 0.1.4», pero `ESPECIFICACIONES_TECNICAS.json` en disco seguía en 0.1.3 y sin modificaciones; la aclaración T010 de la sección 15 del maestro no llegó a reflejarse en el JSON.
  5. Método de huella SHA256 de la sección 15 reproducido y verificado: coincide exactamente con la sección 15 de `ad672f1` (valor `c41bf185…e652a`), no con el maestro en disco, confirmando la falta de sincronización.
- Acciones de la IA:
  1. Redefinido `AGENTS.md`: reorganizado y simplificado, alineado con el estado real (reinicio del software), la arquitectura decidida y las reglas de registro e integridad vigentes; la referencia previa «T012» pasa a T011 por ser el identificador consecutivo real.
  2. Registrada en esta entrada la decisión de arquitectura: el software completo son solo dos archivos en `software/` — `backend.py` (ejecución: toda la lógica científica, con las responsabilidades de la sección 15 organizadas internamente; nunca importa `frontend.py`) y `frontend.py` (presentación y explicación con CustomTkinter; importa `backend.py`; punto de entrada `uv run software/frontend.py`) —; sin `scripts/`, `notebooks/`, `pyproject.toml`, `uv.lock` ni `README.md`; las dependencias se declaran inline (PEP 723) dentro de cada archivo y `uv` las resuelve al ejecutar; la documentación vive aparte, en la raíz. Sustituye el requisito de scripts y notebooks confirmado en T002 y el soporte de entorno por `pyproject.toml`/`uv.lock` de T010; las versiones decididas en T010 permanecen como referencia para los metadatos inline.
  3. Actualizado `DOCUMENTO_MAESTRO.md`: sección 12 (estado técnico y archivos tras el reinicio), sección 14 (siguiente paso y M009) y sección 15 (introducción, 15.2, 15.3, 15.4, 15.6, 15.7, 15.8, 15.10 y 15.11), adaptadas a la decisión de los dos archivos.
  4. Sincronizado `ESPECIFICACIONES_TECNICAS.json` a 0.1.4 (intervención T011): requisitos confirmados, entorno, stack, subsecciones modificadas e historial; la sincronización 0.1.4 anunciada en M008/T010 no llegó a guardarse en disco y se materializa ahora junto con los cambios de T011, con nueva huella SHA256 de la sección 15.
  5. Commit T011 con los borrados intencionados y los cuatro documentos actualizados.
- Archivos afectados: `AGENTS.md`, `DIARIO_IA.md`, `DOCUMENTO_MAESTRO.md`, `ESPECIFICACIONES_TECNICAS.json` (0.1.4). Sin cambios de código: no existe software en disco.
- Versiones de datos, modelos y dependencias: sin nuevas dependencias instaladas; las decididas en T010 (uv 0.13.7, Python 3.14.7, torch 2.11.0+cu128, transformers 5.22.2, pandas 3.1.1, numpy 2.5.4, pyarrow 26.0.1, scikit-learn 1.9.1, linearmodels 7.1, statsmodels 0.15.0, matplotlib 3.11.2, seaborn 0.13.2, pytest 9.2.0, ruff 0.17.4) permanecen como referencia para los metadatos inline de los dos archivos; el soporte `pyproject.toml`/`uv.lock` queda sustituido por PEP 723. La traducción del índice cu128 de PyTorch a metadatos inline ejecutables por `uv` no se ha verificado todavía. FinBERT no descargado ni ejecutado; diccionario LM no descargado; sin datos descargados y sin semillas.
- Comprobaciones efectivamente realizadas: lectura íntegra de los cuatro documentos de seguimiento; `git status`/`git log`/`git show`/`git diff`; reproducción del cálculo de la huella SHA256 de la sección 15 con la normalización documentada y coincidencia exacta contra `ad672f1`; validación de sintaxis del JSON tras la edición (`json.load`); verificación de la nueva huella contra la sección 15 actualizada del maestro. No se ha ejecutado código del proyecto (no existe en disco) ni se han descargado datos.
- Resultados, limitaciones y pendientes: documentación coherente con el reinicio y con la arquitectura de dos archivos. Pendientes: crear `software/backend.py` y `software/frontend.py` con dependencias inline (PEP 723) y verificar que `uv` resuelve el índice cu128 de PyTorch desde metadatos inline, repetir la auditoría de acceso a FNSPID (sus productos se perdieron), decidir si se recupera o se redacta de nuevo el borrador Word de la propuesta, y las decisiones metodológicas de 15.11.
- Decisiones humanas: borrado intencionado de `software/`, `output/` (incluido el borrador Word) y `tmp/`; arquitectura de solo dos archivos — `software/backend.py` y `software/frontend.py`, CustomTkinter en el frontend, dependencias inline PEP 723, sin `scripts/`, `notebooks/`, `pyproject.toml` ni `uv.lock` — con la documentación aparte en la raíz; identificador T011; commit al cierre.
- Estado de cierre: cerrada en lo documental; la reconstrucción del software queda pendiente.

## T012 — Inicio del módulo de ingesta y propuesta de almacenamiento

- Fecha conocida: 11 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «quiero que empecemos con el desarrollo del software, el primer modulo de backend en la parte de ingestion de datos, todo lo que tiene que ver con la base de datos y el manejo de estos.Hay que decidir como se gestionan si en un csv o como».
- Finalidad: definir el almacenamiento y el alcance del primer módulo de ingesta en `software/backend.py`.
- Información y comprobaciones: consulta de AGENTS.md, maestro, especificaciones JSON y cierre de T011; `git status --short` limpio antes de editar y carpeta `software/` vacía. El maestro propone Parquet para datos procesados y deja pendiente repetir la auditoría de FNSPID.
- Propuesta de la IA: conservar los ficheros originales y producir tablas Parquet mediante lectura por lotes, con un manifiesto JSON por importación. Mantener DuckDB como opción de consulta posterior. Empezar por la auditoría de noticias FNSPID y validar primero con datos sintéticos.
- Estado: decisión de almacenamiento e implementación pendientes. Solo se modifica DIARIO_IA.md. Sin descargas, instalación ni ejecución de ingesta.

- Decisión del usuario: «creo que es mejor idea descargar la info, y pasar los datos ya depurados a duckDB, que te parece?». Solicitud de registro: «registra la decision del usuario». Decisión del usuario (T012): descargar y conservar los CSV originales de FNSPID, depurarlos y cargar los datos validados en una base local DuckDB. El esquema y las reglas detalladas de depuración quedan pendientes de la auditoría.
- Cierre documental: maestro y JSON sincronizados (0.1.5). Lectura del JSON y huella de la sección 15 verificadas. Descarga e implementación pendientes.
- Atribución expresamente solicitada por el usuario («registra que la estructura y decisiones son del usuario»): la estructura del software en dos archivos (backend.py y frontend.py, T011) y la decisión de descargar, conservar y depurar los CSV originales de FNSPID antes de cargar los datos validados en DuckDB (T012) corresponden al usuario. La IA aportó propuestas técnicas y documentó las decisiones del usuario.

- Precisión del usuario: «quiero que el pipeline sea descargar datos-procesar datos(outliners, nan etc) -duckdb». Precisión del usuario (T012): 1) descargar los datos y conservar los originales; 2) procesarlos, incluyendo detección y tratamiento documentado de valores ausentes (NaN, nulos o campos vacíos) y valores atípicos (outliers); 3) cargar los datos validados en DuckDB. Las reglas por variable se definirán tras la auditoría. La detección de un valor atípico no implica su exclusión automática.
- Actualización documental: maestro 15.6 y JSON 0.1.6 sincronizados; lectura del JSON y huella verificadas. Implementación pendiente.

- Aceptación del usuario: «me parece bien esta forma de manejarlo.despues de descargar los datos, auditoria.como hariamos la audit?» y «ok, lo dejamos asi». Diseño de auditoría aceptado por el usuario (T012): descarga y conservación de los originales → auditoría → depuración documentada → carga de datos validados en DuckDB. La auditoría empieza con una inspección muestral y continúa con un recuento por lotes sobre los CSV completos. Incluye integridad, calidad temporal y textual, valores ausentes, duplicados y republicaciones, cobertura y atípicos. La revisión manual combina una muestra aleatoria reproducible por año y fuente con una muestra dirigida de incidencias. El informe recoge recuentos, porcentajes, ejemplos trazables y el impacto previsto de las reglas de depuración. Las reglas concretas quedan pendientes de la auditoría.
- Maestro y JSON sincronizados (0.1.7), con huella SHA-256 verificada. Descarga, auditoría e implementación pendientes.

## T013 — Diseño del módulo de auditoría de noticias

- Fecha conocida: 11 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «podemos diseñar el software para auditar».
- Información utilizada: AGENTS.md, decisión de T012 y flujo del maestro (15.6); Git muestra cambios documentales de T012 y la carpeta de software está vacía.
- Propuesta de la IA: auditoría ejecutable desde backend.py sobre el CSV local con modos de inspección y revisión completa, métricas por lotes y un índice temporal en disco para duplicados exactos entre lotes. Salidas propuestas: informe JSON y muestras CSV trazables. Las coincidencias aproximadas se evaluarán inicialmente sobre candidatos acotados. Contrato y criterios de aceptación presentados al usuario para revisión.
- Resultado: propuesta de diseño, pendiente de aceptación. Sin código, descarga ni auditoría ejecutada.

- Aprobación del usuario: «perfecto,registralo». Se aprueba el diseño de auditoría propuesto en T013, incluido el contrato de entrada, los modos de ejecución, los productos y la prueba de aceptación.
- Cierre documental: maestro (15.6) y JSON (0.1.8) sincronizados. Lectura del JSON y huella SHA-256 comprobadas. Implementación, prueba y auditoría con datos reales pendientes.

- Aclaración literal del usuario: «tiene que revisar todo». Aclaración del usuario (T013): la auditoría debe revisar todos los registros del CSV original. La inspección muestral es preliminar y las muestras sirven para la revisión manual. El recorrido automatizado por lotes debe llegar al final del fichero y cuadrar los registros interpretados e ilegibles antes de declarar la auditoría completa. La prueba de aceptación incluirá incidencias en el último lote y un duplicado entre el primero y el último. Maestro y JSON sincronizados a 0.1.9, con huella verificada. Implementación y pruebas pendientes.

- Solicitud literal del usuario: «incluye todo esto». Se incorporan todos los controles propuestos en la respuesta inmediatamente anterior al diseño aprobado del módulo: integridad, validez, disponibilidad temporal, identidad, cobertura, calidad textual, atípicos, impacto de reglas y criterios de cierre y aptitud. Maestro (15.6) y JSON sincronizados a 0.1.10 con huella verificada. Implementación y pruebas pendientes.

## T014 — Presentación de la auditoría en el frontend

- Fecha conocida: 11 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «quiero que el frontend refleje la auitoria y los resultados detallados».
- Decisión del usuario: mostrar la auditoría y sus resultados detallados en el frontend.
- Información utilizada: AGENTS.md, maestro, especificaciones JSON, T013 y estado de Git.
- Propuesta de la IA: vista de ejecución, resumen, detalle filtrable, evidencias, impacto y acceso a informes, descrita en el maestro 15.8.
- Resultado: maestro y JSON 0.1.11 actualizados y huella verificada. Implementación pendiente.

## T015 — Selección del tratamiento de incidencias en el frontend

- Fecha conocida: 11 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «una vez terminada la auditoria , el pipeline deberia ser selecionar que hacer con cada caso concreto(los huecos,duplicados etc) el frontend deberia mostrar varias opciones para poder manejar los datos».
- Decisión del usuario: incorporar una etapa de selección del tratamiento de incidencias desde el frontend después de auditar y antes de depurar y cargar.
- Información utilizada: AGENTS.md, maestro, especificaciones JSON, T013–T014 y estado de Git.
- Propuesta de la IA: acciones según incidencia, reglas generales y excepciones, previsualización del impacto y registro reproducible de decisiones, descritos en 15.8.
- Resultado: maestro (15.6 y 15.8) y JSON (0.1.12) sincronizados. Lectura del JSON y huella SHA-256 verificadas. Implementación pendiente.

## T016 — Revisión de coherencia del documento maestro

- Fecha conocida: 12 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «podemos revisar el documento maestro y mejorarlos.»
- Finalidad: revisar y mejorar la claridad y coherencia de la especificación vigente, conservando las decisiones y el historial del proyecto.
- Información utilizada: AGENTS.md, DOCUMENTO_MAESTRO.md, DIARIO_IA.md y ESPECIFICACIONES_TECNICAS.json; estado y diferencias de Git. Existían modificaciones documentales de T012–T015 sin commit al iniciar; se preservan.
- Hallazgos: referencias obsoletas a un borrador Word vigente y JSON 0.1.4; descripción incompleta de la inspección T010; encabezado técnico desactualizado; tabla de etapas y fases que todavía limitaban la auditoría a una muestra pese a T013; configuración TOML sin rotular claramente como sustituida y formulación que podía confundirse con código ya creado.
- Trabajo ejecutado: resumen de estado vigente; corrección de esas referencias y alineación de etapas con auditoría completa, selección de tratamientos, depuración y carga en DuckDB. Nota M010 de corrección acumulativa; JSON actualizado a 0.1.13 y huella de sección 15 recalculada. Se conservan entradas históricas y decisiones pendientes.
- Atribución: las decisiones de arquitectura y flujo son del usuario, T011–T015. La IA realiza correcciones documentales amparadas por la petición de revisión; no registra nuevas decisiones metodológicas como aceptadas.
- Archivos afectados: DOCUMENTO_MAESTRO.md, ESPECIFICACIONES_TECNICAS.json y DIARIO_IA.md. Sin cambios de software ni dependencias.
- Comprobaciones ejecutadas: lectura de documentos y estado de Git; lectura del JSON con Python; coincidencia de huella inicial; comprobación literal de todos los bloques técnicos del JSON frente al maestro actualizado antes de guardar.
- Resultado: revisión documental aplicada. Pendientes: implementación, auditoría real y cierre de decisiones de 15.11–15.12. Sin descargas, ejecución de modelos, resultados empíricos ni comprobación externa de referencias o versiones históricas.
- Estado de cierre: revisión documental completada; no equivale a validación científica o empírica.

## T017 — Aplicación del ajuste de alcance y planificación de un mes

- Fecha conocida: 12 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «ajusta con todas estas sugerencias». Petición repetida durante la misma intervención, sin abrir una entrada adicional.
- Finalidad: aplicar el ajuste autorizado al maestro y su especificación técnica. No se registra retrospectivamente la revisión anterior, que el usuario pidió no registrar.
- Información utilizada: instrucciones AGENTS.md, maestro, diario, JSON 0.1.13 y estado de Git. Se preservan las modificaciones documentales previas sin commit.
- Decisión del usuario: acepta aplicar las sugerencias presentadas. Se adopta asociación posterior sin atribución causal ni duración exacta, unidad empresa–sesión de entrada, método principal prefijado y validación humana independiente; auditoría completa con revisión manual acotada, frontend simplificado y Ridge condicionado al plazo. Se mantiene arquitectura de dos archivos.
- Trabajo ejecutado: actualización de secciones 1 y 4–9, resumen vigente, contratos y flujo técnicos, dependencias de puntos de entrada, criterios de comprobación y alcance de interfaz; incorporación de 15.13 con hitos relativos de 30 días y contingencias; nota acumulativa M011 con decisiones sustituidas; sincronización JSON a 0.1.14.
- Pendientes expresos: método principal concreto, fórmulas y escalas, población de sesiones, calendario, muestra, estimador e inferencia, disponibilidad de evaluadores, dedicación y comienzo efectivo. No se inventan decisiones ni se garantiza el plazo.
- Fuentes de apoyo referenciadas en 15.13: tarjeta oficial FinBERT, documentación uv y trabajo de Petersen. Sin nueva descarga ni validación del entorno en esta intervención.
- Archivos afectados: DOCUMENTO_MAESTRO.md, ESPECIFICACIONES_TECNICAS.json y DIARIO_IA.md. Sin código ni nuevas dependencias.
- Resultado: ajuste documental guardado; implementación y pruebas empíricas pendientes. Validación documental posterior al guardado realizada: JSON válido, coincidencia literal de las 13 subsecciones técnicas y de las secciones metodológicas 4–9, SHA256 correcto, M011 y T017 únicos y ausencia de caracteres de sustitución. No se ejecutan pruebas empíricas.

## T018 — Desarrollo minucioso de las especificaciones para implementación

- Fecha conocida: 12 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «desarrolla de forma minuciosa las specs técnicas en el documento para que el agente que cree el código lo tenga sencillísimo».
- Aclaración literal del usuario: «las resolvemos segun avance la implementacion del codigo».
- Finalidad: convertir la especificación en contratos, pasos y criterios comprobables para el agente implementador, resolviendo pendientes científicos conforme se necesiten.
- Información utilizada: AGENTS.md, maestro, diario, JSON 0.1.14 y estado de Git. Existían cambios documentales previos sin commit; se preservan.
- Trabajo ejecutado: secciones 15.14–15.25 con D01–D11, rutas/tipos, API, estados/manifiestos, adquisición/CSV, auditoría SQLite, tratamientos, esquema DuckDB, calendario/medición/anotación, análisis, UI/CLI, V01–V26 y P01–P12. Se sincroniza JSON 0.1.15 y se añade nota M012. Se aclara la precedencia del cierre por etapa sobre el objetivo histórico de primera semana.
- Atribución: arquitectura y alcance previamente aceptados del usuario; resolución progresiva decidida expresamente por el usuario. La IA concreta detalles operativos y formato ancho de almacenamiento; no decide muestra, fórmulas científicas, método principal o inferencia.
- Fuentes técnicas consultadas: documentación oficial de CSV/Tkinter de Python, concurrencia DuckDB y scripts uv, enlazadas en 15.25. Consulta documental, no prueba de compatibilidad instalada.
- Incidencia técnica: el ejecutor PowerShell dejó de arrancar por incompatibilidad del lanzador MSIX; se utilizó acceso de archivos mediante runtime Node. Los intentos fallidos no modificaron los documentos.
- Archivos afectados: DOCUMENTO_MAESTRO.md, ESPECIFICACIONES_TECNICAS.json y DIARIO_IA.md. Sin código del software, instalación, descarga empírica ni ejecución de modelos.
- Validación ejecutada: relectura de los archivos guardados; JSON válido; SHA256 de sección 15 coincidente; 25 subsecciones técnicas y 6 secciones metodológicas cotejadas literalmente; 26 casos de aceptación y 11 decisiones presentes; M012/T018 únicos, historial previo preservado y sin caracteres de sustitución. La matriz de pruebas está especificada, no ejecutada. No se repitió git diff --check debido al fallo de PowerShell.
- Estado de cierre: especificación documental completada; implementación y comprobaciones empíricas pendientes.

## T019 — Revisión matemática y lógica antes de implementar

- Fecha conocida: 12 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «revisa que las matematicas del proyecto y la logica esten correctas antes de empezar la implementacion».
- Finalidad: comprobar definiciones y contratos, corregir errores/omisiones y separar validez algebraica de decisiones inferenciales pendientes.
- Información utilizada: AGENTS.md, maestro, diario, JSON 0.1.15 y git status; modificaciones previas preservadas. Fuentes oficiales statsmodels (contrastes) y scikit-learn (F1 y Ridge), enlazadas en 15.26.
- Acciones: añadido 15.26, nota M013 y V27–V36; modo strict=True de CSV, recuentos por granularidad/procedencia, nullabilidad de indicadores; condiciones de signos, covarianza, escalas, simplex, agregación, purga y hashes. JSON sincronizado a 0.1.16.
- Comprobaciones ejecutadas: 100 combinaciones deterministas de precios positivos para identidades simples y logarítmicas; ocho comprobaciones adicionales algebraicas/lógicas en Node (covarianza, escalado, simplex, agregación, media F1, unión/partición, purga y MAE); prueba Python csv.reader con comillas abiertas confirmando diferencia strict=False/True. Sin semillas aleatorias, sin librerías estadísticas ni software del proyecto ejecutados.
- Hallazgos: las identidades y forma general del contraste eran correctas, pero faltaban condiciones que podían provocar interpretaciones o implementaciones incorrectas. Se confirmó una omisión efectiva del contrato CSV: sin strict=True el caso V05 puede pasar como válido. La inferencia, fórmulas de indicadores y población siguen sujetas a decisiones y datos reales.
- Archivos afectados: DOCUMENTO_MAESTRO.md, ESPECIFICACIONES_TECNICAS.json y DIARIO_IA.md. Sin implementación, instalación ni descarga empírica.
- Atribución: revisión y correcciones técnicas de la IA autorizadas por la petición; no se atribuyen elecciones científicas pendientes al usuario.
- Validación documental ejecutada: JSON válido, SHA256 coincidente, 26 subsecciones técnicas y 6 secciones metodológicas cotejadas literalmente; V01–V36 presentes; M013/T019 únicos; historial previo preservado y sin caracteres de sustitución.
- Cierre: revisión documental y algebraica completada con límites explícitos; pruebas del futuro backend y validación empírica pendientes.

## T020 — Corrección de contratos de implementación

- Fecha: 12 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «arregla todo y registralo».
- Alcance autorizado: corregir los cuatro hallazgos de la revisión técnica inmediatamente anterior.
- Trabajo: configuración parcial para inspección y configuración confirmada para auditoría. Referencia verificable al informe de impacto en el plan y comprobación previa a publicación. Bloqueos separados para asignación temporal, objetivos y población analítica. Identificación y verificación de tanda en la importación de anotaciones.
- Concreciones técnicas de la IA: manifiesto de tanda con batch_id, vínculo mediante ArtifactRef y huellas de borrador, plan e informe diferenciadas.
- Archivos: DOCUMENTO_MAESTRO.md, ESPECIFICACIONES_TECNICAS.json y DIARIO_IA.md. Nota M014 y casos de aceptación V37–V40.
- Validación ejecutada: relectura, JSON válido, 26 subsecciones cotejadas, SHA256 coincidente y cuatro casos únicos. Los casos son especificaciones para la futura implementación.

## T021 — Estrategias de mitigación en la auditoría

- Fecha: 12 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «quiero que la auditoria refleje los principales problemas y las estrategias de mitigacion que se pueden poner en marcha mas adecuados para cada problema, una vez elegidas por el usuario se aplican y se pasan los datos a duckdb».
- Decisión del usuario: presentar problemas y estrategias adecuadas, aplicar las elegidas y cargar los datos tratados en DuckDB.
- Concreción técnica: catálogo versionado, recomendación razonada, evidencia por incidencia, simulación por alcance, confirmación y publicación tras validar. Se añaden casos V41–V44.
- Archivos: DOCUMENTO_MAESTRO.md, ESPECIFICACIONES_TECNICAS.json y DIARIO_IA.md. Nota M015 y JSON 0.1.18.
- Validación documental ejecutada: relectura, 26 subsecciones cotejadas, SHA256 coincidente y cuatro casos únicos. Implementación y ejecución de los casos pendientes.

## T022 — Revisión de calidad de datos y casos límite

- Fecha: 12 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «quiero que como data analist senior revises que se cumplen en la auditoria los mejores estandares de manejo de datos y que se contemplan los casos limite».
- Fuentes: Government Data Quality Framework y documentación csv de Python, enlazadas en 15.18.1.
- Cambios: controles de exactitud, salidas vacías, cabeceras ambiguas, zonas horarias, pérdidas por estrato y reintentos. Se añaden V45–V52. Se conserva la selección de estrategias por el usuario.
- Archivos: maestro, JSON 0.1.19 y diario. Nota M016.
- Validación: 26 subsecciones cotejadas, SHA256 coincidente y 52 casos únicos. Ejecución pendiente de implementación.

## T023 — Corrección de coherencia documental y de configuración

- Fecha conocida: 12 de noviembre de 2026; hora no registrada. Herramienta: OpenCode; modelo de la sesión: DeepSeek V4.1 Flash 1017.
- Prompt literal: «arregla todo».
- Finalidad: aplicar las correcciones de la revisión de coherencia inmediatamente anterior sobre los documentos de seguimiento y la configuración de Git.
- Hallazgos corregidos:
  1. El estado del diario seguía indicando T011 como última intervención; se actualiza a T023.
  2. La sección 14 del maestro priorizaba los hitos de la primera semana de 15.13; se alinea con la resolución por etapas de T018 y el carácter orientativo del calendario.
  3. `ROW_EXACT_DUPLICATE` se definía como «iguales a fila anterior»; se aclara que la comparación es contra otra fila registrada mediante el índice de hashes, conforme a V02 y a la detección entre lotes.
  4. `.gitignore` conservaba rutas eliminadas de `software/data/` y `software/output/runs/` y no excluía `trabajo/` ni `output/runs/`; se actualiza a las rutas de 15.15.
  5. La sección 13 apuntaba a una ruta de Downloads inexistente; se referencia la guía en la raíz de `TFM/`.
  6. 15.3 decía que la ubicación de las carpetas de trabajo se decidiría al implementar; se remite a la ubicación operativa ya concretada en 15.15.
  7. La tabla P01–P12 no cubría V41–V52 y solo parcialmente V27–V36; se asigna cada caso a su tarea y se indica que P12 ejecuta la suite completa.
  8. 15.26 se rotula T019–T022 y se aclara que V27–V36 conservan su numeración original.
  9. El bloque `revision_documental` del JSON se identifica como histórico de T007.
  10. El DOCX de revisión de artículos no aparecía en el inventario; se referencia en la sección 12 como documento académico ajeno al software.
- Trabajo ejecutado: edición del maestro (secciones 13, 14, 15.3, 15.18, 15.25, 15.26 y control de cambios), actualización del diario y de `.gitignore`, y sincronización del JSON a 0.1.20 con nueva huella de la sección 15.
- Archivos afectados: `DIARIO_IA.md`, `DOCUMENTO_MAESTRO.md`, `ESPECIFICACIONES_TECNICAS.json` y `.gitignore`. `AGENTS.md` se revisó y no requirió cambios. Sin cambios en `software/`: la carpeta sigue vacía.
- Versiones de datos, modelos, dependencias y semillas: sin cambios; no se han descargado datos ni ejecutado modelos.
- Comprobaciones ejecutadas: parseo JSON estricto sin claves duplicadas ni constantes no estándar; cotejo literal de las 26 subsecciones y de las 6 secciones metodológicas contra el maestro; SHA-256 de la sección 15 recalculado y coincidente con el declarado; presencia única de V01–V52, M001–M017 y T001–T023; comprobación de la ruta de la guía, de `.gitignore` y del estado de Git. No se ha ejecutado software del proyecto porque no existe en disco.
- Resultados, limitaciones y pendientes: documentación y configuración coherentes con el alcance vigente; no se certifica calidad empírica ni se resuelven decisiones científicas. Siguen pendientes la creación de `backend.py`/`frontend.py` y la auditoría real de FNSPID.
- Decisiones humanas: el usuario autoriza «arregla todo» tras la revisión; no se atribuyen nuevas decisiones metodológicas.
- Estado de cierre: correcciones aplicadas y verificadas documentalmente; implementación pendiente.

## T024 — Revisión del maestro y de la especificación técnica

- Fecha conocida: 13 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «puedes revisar el documento tecnico y el documento maestro».
- Finalidad: comprobar sincronización, coherencia operativa y riesgos para la implementación.
- Información utilizada: AGENTS.md, maestro, diario, JSON 0.1.20 y estado de Git. Se preservan las modificaciones previas.
- Comprobaciones: parseo estricto del JSON, cotejo literal de 26 subsecciones técnicas y seis metodológicas, SHA256 de la sección 15 coincidente y presencia única de V01–V52. Sin ejecución de software ni validación de datos reales.
- Hallazgos: integración insuficientemente definida de revisiones de DuckDB y de la evaluación humana, publicación y concurrencia entre procesos, granularidad de incidencias de cobertura, corte temporal con hora conocida, y discrepancia entre hitos orientativos y decisiones por etapa.
- Resultado: hallazgos y propuestas comunicados al usuario. Se actualiza únicamente este diario. Las especificaciones, las decisiones metodológicas y su versión quedan como estaban. Pendiente decidir y aplicar las correcciones.

## T025 — Corrección de los hallazgos de T024

- Fecha conocida: 13 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «arregla todo».
- Alcance autorizado: aplicar las cinco correcciones de la revisión T024.
- Trabajo ejecutado: se define la cadena de revisiones DuckDB, la evaluación humana vinculada a tanda y mediciones, la activación transaccional coordinada mediante SQLite, las incidencias de cobertura por intervalo y su impacto, y los requisitos de D05 para los cortes temporales. Se alinea el calendario con la resolución progresiva de decisiones.
- Concreciones técnicas de la IA: registro SQLite compartido, commit como punto de activación y rechazo de padres obsoletos. La elección metodológica de D05 sigue pendiente.
- Archivos afectados: DOCUMENTO_MAESTRO.md, ESPECIFICACIONES_TECNICAS.json y DIARIO_IA.md. Nota M018, JSON 0.1.21 y casos V53–V58.
- Validación documental: relectura, JSON estricto, cotejo de 26 subsecciones técnicas y seis metodológicas, huella SHA256 y numeración única de los 58 casos.
- Resultado: correcciones documentales aplicadas. Quedan pendientes la implementación y la ejecución de los casos de aceptación.

## T026 — Segunda revisión del maestro y la especificación técnica

- Fecha conocida: 13 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «puedes revisarlo otra vez».
- Alcance: revisión documental de los contratos introducidos en T025 y su relación con las reglas anteriores. Se preservan las modificaciones previas.
- Comprobaciones: parseo JSON estricto, cotejo literal de 26 subsecciones técnicas y seis metodológicas, huella SHA256 coincidente y numeración única V01–V58. Se razonaron escenarios de reintento y población común, sin ejecutar software del proyecto.
- Hallazgos: efecto del reintento de carga sobre la revisión activa, identidad de las anotaciones a través de tandas y revisiones, persistencia y proyección de restricciones de cobertura y distinción entre predictores y controles para evitar recortar indebidamente la muestra común.
- Resultado: hallazgos comunicados; solo se actualiza el diario. La especificación permanece en 0.1.21. Sin pruebas de aceptación ejecutadas.

## T027 — Inicio del desarrollo, P01

- Fecha conocida: 13 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «podriamos empezar con el desarrollo?».
- Trabajo: dos scripts PEP 723, contratos básicos de ejecución, CLI, diagnóstico con manifiesto y huella, verificación interna y ventana mínima CustomTkinter. La IA fijó CustomTkinter 5.2.2 para esta primera implementación. Se preservan los cambios previos.
- Validación: CLI, importaciones y suite de contratos con Python 3.14.7; ejecución mediante uv 0.11.32 desde otro directorio, y cotejo de la huella del artefacto de diagnóstico. Intento de apertura de frontend bloqueado al resolver PyPI por DNS y ausencia de paquete en caché.
- Archivos: software/backend.py, software/frontend.py, maestro, JSON 0.1.22 y diario. No se descargaron datos de estudio ni se ejecutaron modelos. Quedan pendientes la verificación visual, P02–P12 y los hallazgos de T026 para sus etapas consumidoras.

## T028 — Adquisición e inspección CSV, P02

- Fecha conocida: 13 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «adelante».
- Alcance: continuar con adquisición e inspección conforme a P02, usando el maestro, el JSON 0.1.22, el diario y backend.py.
- Trabajo: adquisición local y HTTP(S) en streaming con verificación de tamaño y SHA256, cancelación, reintentos acotados y publicación por huella; inspección muestral y lector CSV estricto con ordinal y líneas físicas. Se añadieron CLI, manifiestos y suite fuente en backend.py. La IA eligió una muestra acotada a 1 MiB y los delimitadores coma, punto y coma, tabulador y barra vertical cuando no se indica uno.
- Validación ejecutada: uv con Python 3.14.7, suites contratos y fuente; fixtures locales con reutilización, bloqueo D01, cancelación, tamaño incorrecto, BOM, multilineal, fila corta, última fila sin salto, codificación inválida, colisión de mapeo y dialecto ambiguo.
- Archivos: software/backend.py, maestro, JSON 0.1.23 y diario. Sin descarga real, verificación de HTTP con FNSPID ni extracción ZIP. Fichero, revisión y condiciones de uso de FNSPID siguen pendientes de D01. Dialecto real y mapeo definitivo quedan para D02. Auditoría completa pendiente de P03.

## T029 — Revisión del código de P01 y P02

- Fecha conocida: 13 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «revisa el codigo».
- Alcance: revisar backend.py y frontend.py, con foco en adquisición, lectura CSV y trazabilidad.
- Comprobaciones: suites contratos y fuente mediante uv; cuatro reproducciones aisladas con archivos sintéticos y una respuesta HTTP 206 simulada. No se contactó con FNSPID ni se abrió la interfaz.
- Hallazgos reproducidos: HTTP 206 aceptado como original completo sin tamaño total esperado; reuso de contexto sobreescribe artefactos ya referenciados; discrepancia entre inspección y lector ante una línea vacía antes de la cabecera; reuso de original devuelve una referencia con un productor diferente.
- Resultado: revisión comunicada. Solo se actualizó el diario. Correcciones pendientes.

## T030 - Corrección de los cuatro hallazgos de T029

- Fecha conocida: 13 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «arregla todo».
- Alcance: corregir los cuatro fallos reproducidos en T029. Fuentes: maestro, especificación técnica, diario, Git y código existente.
- Trabajo: exigir HTTP 200 sin Content-Range; reservar en exclusiva el directorio de ejecución; compartir el tratamiento de líneas vacías en inspección y lectura; publicar original y procedencia juntos y registrar la reutilización como entrada conservando el productor original.
- Decisiones de implementación: ante reuso de directorio se devuelve E_RUN_EXISTS; en el almacenamiento nuevo se publica una carpeta por nombre bajo cada hash. Las copias antiguas permanecen en su ruta y una nueva adquisición verificada puede publicar su propia copia con procedencia.
- Validación: suites contratos y fuente con uv y Python 3.14.7. Casos sintéticos de HTTP 206/200, colisión de contexto con verificación de informe y manifiesto previos, cabecera precedida de línea vacía, reutilización secuencial y publicación concurrente con productor estable.
- Archivos: software/backend.py, maestro (M021), JSON 0.1.24 y diario. Apertura de frontend pendiente: CustomTkinter 5.2.2 no está en la caché del entorno de prueba. Sin descarga de FNSPID ni ejecución de modelos.

## T031 - Segunda revisión de backend

- Fecha conocida: 13 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «revisa de nuevo backend».
- Alcance y fuentes: revisión de software/backend.py tras T030, cotejo con AGENTS.md, maestro, diario y estado de Git.
- Validación ejecutada: suites contratos y fuente con uv y Python 3.14.7; reproducciones aisladas con respuesta HTTP fragmentada simulada, fallo simulado de escritura del manifiesto final y CSV sintético con líneas vacías antes de un registro mal formado.
- Hallazgos reproducidos: una transferencia HTTP fragmentada truncada propaga IncompleteRead al primer intento y deja el manifiesto en running; un reintento tras fallo de escritura final reutiliza el original y devuelve succeeded aunque el productor siga en running; el lector atribuye a la línea 2 un registro mal formado que comienza en la línea 4 al mediar dos líneas vacías.
- Resultado: hallazgos pendientes de corrección. Solo se actualiza el diario. Sin descarga real, cambios de código ni cambios de especificación.

## T032 - Corrección de los hallazgos de T031

- Fecha conocida: 13 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «arregla todo».
- Alcance: corregir los tres hallazgos de T031 en backend.py, según el maestro y la especificación técnica.
- Trabajo: reintentar IncompleteRead y cerrar el manifiesto si se agotan los intentos; verificar el original y recuperar el manifiesto de su productor antes de reutilizarlo; localizar los errores CSV tras líneas vacías. Durante las pruebas se reprodujo un fallo intermitente al crear carpetas compartidas simultáneamente en Windows, corregido con reintentos breves de creación.
- Decisión de implementación: persistir la ruta del manifiesto del productor en la procedencia; para originales T030 buscarlo bajo el directorio de ejecuciones del contexto. Una publicación íntegra puede recuperar un manifiesto compatible en running.
- Validación: suite fuente superada 15 veces consecutivas, incluyendo tres intentos HTTP simulados y fallo final, recuperación tras fallo de escritura, línea física 4 y publicación concurrente; suite contratos superada con Python 3.14.7 mediante uv.
- Archivos: software/backend.py, maestro (M022), JSON 0.1.25 y diario. Descarga de FNSPID y prueba de apertura del frontend pendientes.

## T033 - Inicio de auditoría por lotes, P03

- Fecha conocida: 13 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «vamos a continuar con el desarrollo».
- Alcance: iniciar P03 conforme al maestro y la especificación técnica. Se reutiliza el lector CSV estricto.
- Trabajo: API y CLI de auditoría; índice SQLite con commits por lote, IDs estables y duplicados exactos comprobados por campos; incidencias de estructura y controles básicos de campos, informe y muestras por estrato y código. Los errores indelimitables conservan informe parcial con estado fallido.
- Decisiones de implementación: publicación conjunta en subcarpeta auditoria, confirmación explícita de D02 en la CLI y uso de formatos de fecha declarados. No se eligió dialecto ni mapeo para FNSPID.
- Validación: suites contratos, fuente y auditoria con uv y Python 3.14.7; lotes de uno y diez registros, rechazos delimitados, duplicado exacto, muestra invariante, archivo vacío, cabecera sola, comillas sin cerrar y bloqueo de formato sin confirmar.
- Archivos: software/backend.py, maestro (M023), JSON 0.1.26 y diario. Quedan pendientes los controles adicionales descritos en 15.18, la consulta paginada y la auditoría real. No se descargaron datos de estudio.

## T034 - Revisión del backend tras el inicio de P03

- Fecha conocida: 13 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «revisa el codigo de backend en busca de bugs, y otros errores».
- Alcance: revisión del backend frente al maestro, con foco en la lectura, auditoría SQLite y trazabilidad. Fuentes: AGENTS.md, maestro, diario, código y estado de Git.
- Validación: suites contratos, fuente y auditoria superadas con uv y Python 3.14.7. Pruebas aisladas con CSV sintéticos y consulta de la base producida.
- Hallazgos reproducidos: delimitador de dos caracteres propaga TypeError y deja manifiesto running; confirmación D02 sin mapeo canónico permite una auditoría sin controles de titular o ticker; cabecera intercalada se registra como noticia ordinaria; un formato sin año imputa 1900 y no interpreta 29 de febrero; un byte inválido hace que el lector pierda el prefijo válido del bloque y sitúe el tramo desde la línea 1.
- Resultado: hallazgos pendientes de corrección. Solo se actualizó este diario. Sin cambios de código, descarga real ni cambios de especificación.

## T035 - Corrección de los cinco hallazgos de T034

- Fecha conocida: 13 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «corrige todos los errores».
- Alcance y fuentes: corregir T034 en backend.py conforme al maestro, las especificaciones, el diario y las instrucciones del proyecto.
- Trabajo: bloqueo D02 sin title y ticker, rechazo trazable de cabecera repetida, año desconocido para formatos parciales, error de dialecto trazable y conservación del prefijo CSV válido ante un error de codificación.
- Decisiones de implementación: reconocer repeticiones exactas de la cabecera original y usar el año 2000 solo para validar formatos sin año. El año auxiliar no se guarda como dato.
- Validación: suites contratos, fuente y auditoria con uv y Python 3.14.7. Regresiones sintéticas de los cinco hallazgos, incluida codificación inválida dentro de un registro multilínea.
- Archivos: backend.py, maestro (M024), especificaciones 0.1.27 y diario. Siguen pendientes la auditoría real de FNSPID y los controles adicionales de P03.

## T036 - Revisión del backend tras T035

- Fecha conocida: 13 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «revisa el codigo con otra pasada».
- Alcance y fuentes: revisión del backend frente al maestro, diario e instrucciones del proyecto. Estado de Git comprobado.
- Validación: suites contratos, fuente y auditoria superadas con uv y Python 3.14.7. Reproducciones aisladas con CSV sintéticos y respuesta HTTP simulada.
- Hallazgos: rot_13 en inspección propaga TypeError y deja el manifiesto running; la descarga con Content-Length superior a los bytes recibidos falla tras un intento; la API admite un tamaño muestral fraccionario y NaN impide crear el manifiesto; una discrepancia entre semillas bloquea la auditoría pero el manifiesto pierde la semilla configurada.
- Resultado: solo se modifica el diario. Hallazgos pendientes de corrección. Sin auditoría de FNSPID ni cambios de especificación.

## T037 - Corrección de los hallazgos de T036

- Fecha conocida: 13 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «arregla los errores».
- Trabajo: validar codificación textual, reintentar HTTP truncado según Content-Length, validar tamaños enteros y conservar ambas semillas en el manifiesto. Para configuraciones no serializables como JSON estricto se registra E_CONFIG sin configuración efectiva ni huella.
- Validación: suites contratos, auditoria y fuente con uv. Regresiones con códecs no textuales, recuperación y agotamiento HTTP simulado, tamaños fraccionarios, booleano y NaN, y semillas discordantes.
- Archivos: backend.py, maestro (M025), especificaciones 0.1.28 y diario. Sin descarga real de FNSPID.

## T038 - Revisión de backend tras T037

- Fecha conocida: 13 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «revisa el codigo con otra pasada».
- Alcance: revisar backend.py, con foco en errores de entrada y cierre de ejecución. Se cotejaron el maestro, el diario y el estado de Git.
- Validación: suites contratos, fuente y auditoria superadas con uv y Python 3.14.7. Reproducciones con CSV sintético y URL de prueba con puerto inválido.
- Hallazgos: un puerto HTTP no numérico propaga InvalidURL y deja el manifiesto running. La inspección acepta sample_limit=1.5 por API y devuelve dos registros en el caso reproducido.
- Resultado: solo se actualiza el diario. Hallazgos pendientes de corrección. Sin cambios de especificación ni descarga real de FNSPID.

## T039 - Corrección de los hallazgos de T038

- Fecha conocida: 13 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «arregla los errores».
- Trabajo: validar el host y el puerto HTTP(S) antes de conectar, registrar InvalidURL como E_INPUT y exigir un límite de inspección entero entre 1 y 1000 con E_CONFIG.
- Validación: suites fuente, contratos y auditoria superadas con uv. Regresiones con puertos no numérico, fuera de rango, cero y vacío, y límites fraccionario, booleano y fuera de rango. Se verificó el estado final de los manifiestos y la ausencia de intento de conexión para los puertos inválidos.
- Archivos: backend.py, maestro (M026), especificaciones 0.1.29 y diario. Sin descarga real de FNSPID.
## T040 — Continuación de P03 y prueba con datos reales

- Fecha conocida: 13 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «seguimos con p3 y descarga de dayos reales para probar».
- Alcance autorizado: continuar la auditoría y descargar datos reales para probarla, conservando originales y procedencia. No fija la población científica ni el archivo definitivo del estudio.
- Información utilizada: AGENTS.md, maestro 15.15–15.18, especificaciones 0.1.29, diario, backend y Git limpio tras e2c34ba.
- Plan de ejecución: (1) comprobar revisión, tamaño, huella y evidencia de uso de FNSPID; (2) ampliar pruebas internas y controles de auditoría en backend.py, con consulta paginada y desgloses en SQLite; (3) descargar el original menor, inspeccionarlo y probar un lote real antes del procesamiento completo; (4) ejecutar suites, documentar resultados y sincronizar maestro/JSON.
- Decisiones técnicas de la IA: comenzar por All_external.csv para la prueba; mantener desconocida la cobertura sin evidencia externa y exigir umbrales explícitos para extremos. No eliminar filas automáticamente.
- Estado inicial: en curso, todavía sin descarga ni resultados reales al abrir la intervención.
- Trabajo ejecutado: candidatos de titular por NFKC/casefold/espacios; ausencias con marcadores por columna y desgloses completos en SQLite/CSV; concentración; HTML y caracteres sospechosos por titular/cuerpo con conteo de filas únicas; umbrales opcionales de longitud y volumen diario; intervalos de cobertura desconocida; API/CLI paginada. JSON limitado a 1.000 estratos con truncamiento visible; detalle exhaustivo en `desgloses.csv` y SQLite. Arquitectura conservada, sin nuevos archivos de código ni dependencias.
- Fuentes consultadas: API pública `https://huggingface.co/api/datasets/Zihan1004/FNSPID` y árbol `Stock_news`; README de `https://github.com/Zdong104/FNSPID_Financial_News_Dataset`. Revisión `bf9189c41527198897d1af3e17b1a0095279fc45`; tarjeta sin SPDX formal, nota del README 24/07/2025 sobre uso de investigación. Se registró esa evidencia sin atribuir dictamen jurídico ni permiso de redistribución.
- Descarga ejecutada: `All_external.csv`, 5.731.397.037 bytes, SHA256 `5d4c018036bd82ca821da71b7a9c0c7db3289642e0fc6f897ea69f4a0c5135c3`, coincidente con LFS. HTTP real mediante backend, productor `56df4ab0d4134b20a805e33b64a388c6`. No se descargaron el CSV de 23,23 GB, precios ni modelos. Red y caché de uv requirieron ejecución fuera del sandbox, autorizada por las herramientas.
- D01/D02 de la prueba: archivo/revisión/evidencia identificados; UTF-8, coma, comillas dobles y cabecera. Mapeo Date→date, Article_title→title, Stock_symbol→ticker, Publisher→source y Article→body; formato `%Y-%m-%d %H:%M:%S %Z`. `Publisher` contiene nombres de autores: se conserva como etiqueta de origen no validada, no como fuente editorial confirmada. La IA concretó el mapeo a partir de inspección; no se atribuye al usuario una selección científica del archivo ni D05.
- Pruebas reales: inspección de 1 MiB y pilotos derivados de 10.000 y 100.000 registros iniciales. Procedencia del derivado guardada en `trabajo/pruebas/T040/`; no es una muestra aleatoria. Pilotos iniciales recorrieron completamente sus archivos derivados, no el original, y quedan como antecedentes. La versión final añade alcance muestral explícito, hash padre y método: `T040-muestra-100000-validada` terminó en succeeded con scope=sample, audit_complete=false y 100.000 filas interpretadas, 0 rechazadas. Duración observada 15,965 s; SQLite 269.602.816 bytes. Semilla 42 para muestras internas. Python 3.14.7; ejecución por CPU, sin modelos.
- Observaciones limitadas al piloto final: 20.734 candidatos de titular repetido, 96.314 horas ambiguas, 3 filas con HTML, cuerpo ausente en las 100.000 filas y ningún duplicado exacto. Todos los tickers quedan sin verificación externa. 23.152 estratos, 1.000 mostrados en JSON y todos exportados a CSV. No extrapolar prevalencias ni afirmar aptitud analítica. No se han aplicado umbrales de extremos/volumen al dato real ni se han eliminado registros.
- Revisión y correcciones: revisión independiente de un subagente, sin revisión humana. Se reprodujeron y corrigieron días imputados desde años parciales, fechas ausentes usadas en cobertura, colección de ventanas inválida y población incorrecta del denominador de volumen. Se acotó memoria de informe, añadió índice de cobertura y caché de verificación de lectura. UTC/GMT explícitos se reconocen sin considerar automáticamente la medianoche fiable. Las regresiones y suites contratos, fuente y auditoria se ejecutaron con resultado positivo. Queda documentada la latencia posible de cancelación dentro de sentencias SQL largas.
- Archivos afectados: software/backend.py, AGENTS.md, DOCUMENTO_MAESTRO.md (M027), ESPECIFICACIONES_TECNICAS.json (0.1.30) y este diario; originales y productos locales excluidos de Git. No se modificó frontend.py.
- Validación de cierre: JSON estricto sin duplicados ni constantes no estándar; cotejo literal de 26 subsecciones técnicas y seis metodológicas con el maestro; SHA256 de sección 15 coincidente; cinco artefactos del piloto verificados por SHA256 y T001–T040 sin IDs duplicados. CLI probada con filas HTML (total 3, página de 2), intervalos de cobertura (total 74.289, página de 2) y offset inválido rechazado. Se corrigió la salida JSON de la CLI para usar escapes ASCII, evitando que la codificación de consola Windows rompa el consumidor UTF-8; los productos del piloto conservan las huellas del código que efectivamente los produjo antes de este ajuste de salida. Suites contratos, fuente y auditoria superadas; `git diff --check` sin errores tras normalizar el final del diario.
- Resultado: ampliación de P03 y prueba real completadas; auditoría exhaustiva del original aún pendiente, así como contraste externo, integración del frontend y P04–P12. No se declara P03 cerrado ni se han obtenido resultados del estudio. Maestro y JSON sincronizados. Sin commit ni push en esta intervención.
## T041 - Auditoría e incidencias en la interfaz

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «me gustaria poder ejecutar la auditoria y ver los resultados en el interface y permitir gestionar las incidencias.vamos a construirlo».
- Información utilizada: AGENTS.md, maestro 15.18, 15.19 y 15.23, JSON 0.1.30, diario T040, código y manifiesto del piloto.
- Plan: conectar configuración y ejecución de auditoría, mostrar informe y evidencias paginadas, y persistir elecciones por código como borrador ligado al informe. Simulación, confirmación y aplicación quedan pendientes.
- Trabajo ejecutado: interfaz CustomTkinter con inspección, confirmación de formato y alcance, ejecución y cancelación, reapertura de manifiestos, resumen y filtros con páginas de 50 evidencias. El backend carga el informe por huella y ofrece estrategias por tipo. El borrador se escribe de forma atómica con motivo y vínculo al informe y al origen. La recomendación requiere una elección explícita.
- Decisiones de implementación de la IA: mostrar en pestañas fuente, resultados e incidencias; incorporar acceso al piloto T040 y precarga del original local; gestionar reglas por tipo en esta fase. El borrador no cambia los datos.
- Comprobaciones: prueba automatizada de la ventana con CustomTkinter 5.2.2, el piloto real y un CSV sintético de 65 registros. Se comprobó inspección, bloqueo previo a D02, ejecución, cancelación, 3 incidencias HTML y 74.289 intervalos del piloto, paginación 50+14 de duplicados sintéticos, evidencia original, guardado, reapertura y retirada de decisiones. Se rechazó un borrador alterado. Suites contratos, fuente y auditoría superadas con directorio temporal escribible. La verificación gráfica utilizó el entorno local de uv ya disponible; no se realizó revisión visual manual.
- Archivos: software/frontend.py, software/backend.py, DOCUMENTO_MAESTRO.md (M028), ESPECIFICACIONES_TECNICAS.json (0.1.31) y este diario. Resultado: interfaz operativa y decisiones persistentes en borrador. Pendientes validación a escala completa, simulación de impacto, confirmación y aplicación del plan y carga en DuckDB.

## T042 - Simulación de impacto del borrador

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «adelante, continua con el desarrollo».
- Contexto: continuación de T041 tras explicar la simulación de impacto. Referencias: maestro 15.19 y 15.23, JSON 0.1.31, índice del piloto y borrador de tratamientos.
- Plan: estimar las consecuencias de las reglas guardadas sobre el índice, mostrar solapamientos y estratos afectados y registrar la vista previa vinculada al borrador.
- Trabajo ejecutado: pestaña Impacto y simulación incremental sobre SQLite de solo lectura. Conteos por regla, alcance y filas únicas, consolidación por representante exacto, solapamientos, ejemplos y hasta 50 estratos. Registra la vista previa JSON en una ejecución propia con huellas del informe, índice y borrador. La vista se invalida al guardar cambios o abrir otra auditoría.
- Decisiones de implementación de la IA: denominador de filas interpretadas; alcance de cobertura separado en intervalos; la normalización se registra como pendiente de revalidación. La simulación estima efectos incrementales, sin acreditar elegibilidad completa ni aplicar cambios.
- Comprobaciones: pruebas sintéticas de partición, solapamiento, cobertura, consolidación, exclusiones por alcance, normalización pendiente y cancelación; piloto de 100.000 filas con 96.314 exclusiones temporales simuladas y tres solapamientos con revisión HTML. Verificación automatizada de ventana, creación de JSON e invalidación al editar; suites contratos, fuente y auditoría superadas. Huella de sección 15 verificada.
- Archivos: software/backend.py, software/frontend.py, DOCUMENTO_MAESTRO.md (M029), ESPECIFICACIONES_TECNICAS.json (0.1.32) y diario. Pendientes: confirmar y aplicar el plan con motor común, revalidar normalizaciones, resolver conflictos de publicación, validar escala completa y cargar en DuckDB.

## T043 - Clasificación de impacto y riesgo de selección

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «Quiero que la auditoría pueda clasificar el impacto de las decisiones con un sistema que sea de muy alto a muy bajo, el impacto que va a tener en el sesgo que luego se pueden generar con los datos. Es decir, si elimino muchas líneas o muchas columnas, eso va a tener mucho, mucho impacto y va a sesgar mucho los datos. Quiero saber con algún tipo de puntuación o simplemente con texto el nivel de impacto en los datos de las decisiones que tome yo en la auditoría».
- Referencias: maestro 15.19, simulación T042, esquema del índice y piloto T040.
- Trabajo: escala de cinco niveles en la vista Impacto y en el JSON. Umbrales 1/5/10/25 % y mínimo de 100 filas por grupo elegidos por la IA como criterios operativos ajustables. Se informa el grupo con mayor diferencia y los grupos pequeños totalmente afectados. La escala mide impacto y concentración, no sesgo inferencial. Cobertura por filas y eliminación de columnas quedan fuera del cálculo actual.
- Comprobaciones: fronteras de la escala, concentración elevada con impacto global reducido, grupo pequeño totalmente afectado, marcas y población vacía. Suites contratos, fuente y auditoría superadas. Prueba automatizada de ventana y JSON con 96.314/100.000 exclusiones temporales simuladas, nivel muy alto.
- Archivos: backend.py, frontend.py, maestro M030, especificaciones 0.1.33 y diario.

## T044 - Estrategias para hora ambigua

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «Perfecto, me parecen bien esas estrategias de mitigación. Ponlas como, como una opción para este caso concreto de hora ambigua, posibilidad de elegir alguna de esas opciones».
- Referencias: maestro 15.19 y D05, catálogo de estrategias y simulación de impacto. El usuario acepta las tres estrategias propuestas como opciones.
- Trabajo: verificar fecha/hora y zona en fuente, regla de fin de día con requisitos, y conservar para sentimiento con cruce temporal pendiente. Selección por código y persistencia en borrador. La simulación cuenta pendientes temporales y candidatos con día interpretable. Se mantiene pendiente la asignación efectiva de sesiones.
- Validación: interfaz automatizada con una fecha completa y otra parcial; las tres opciones se seleccionaron, guardaron y simularon. Solo la fecha de día completo contó como candidata para fin del día. Suite auditoría superada.
- Archivos: backend.py, frontend.py, maestro M031, especificaciones 0.1.34 y diario.

## T045 - Estrategias por causa de hora ambigua

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «Tiene que permitirme separar también el caso de Time and Bewos para poder aplicar cada una de las estrategias de acuerdo al problema que haya que mitigar».
- Referencias: maestro 15.18 y 15.19, T044, parser y piloto T040.
- Trabajo: cuatro códigos excluyentes para falta de hora explícita, medianoche con zona reconocida, hora sin zona reconocida y medianoche sin zona reconocida. Estrategia independiente por código, compatibilidad con auditorías previas y acceso al piloto actualizado. Maestro M032 y JSON 0.1.35 sincronizados.
- Validación: prueba de los cuatro casos, borrador con cuatro elecciones distintas y simulación con tres pendientes, una exclusión, cero solapamientos y una candidata a fin de día. Suite auditoría superada. Se auditó de nuevo la muestra técnica de 100.000 registros: 96.314 medianoches con zona reconocida y cero incidencias en las otras tres causas. Ejecución T045-muestra-100000-causas-horarias. La certeza sobre disponibilidad y la asignación efectiva siguen pendientes.

## T046 - Auditoría dentro de la aplicación del TFM

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «la auditoria de noticias solo sera una parte del software, una pestaña.La auditoría solo va a ser una parte del software. Luego el software va a tener que relacionar noticias con tickers y demás. Entonces una de las pestañas tiene que ser auditoría, pero el resto, pues otra será entrenamiento del modelo, buscar asociación o lo que sea. Lo que no puede ser es que en la parte de la auditoría ya sea un programa en sí mismo.»
- Precisión literal: «integra la parte de la auditoría dentro de la aplicación del TFM.»
- Referencias: maestro 15.23 y etapas P06-P11, frontend vigente y piloto T045.
- Trabajo: ventana general con Auditoría como pestaña principal; fuente y ejecución, informe, incidencias e impacto se mantienen accesibles dentro de ella. Pestañas principales Noticias y tickers, Modelos, Asociaciones y Resultados, pendientes de implementación.
- Validación: prueba automatizada de ventana, navegación por cinco módulos, apertura del piloto real de 100.000 filas, consulta de TIME_MIDNIGHT con 96.314 resultados y conservación de la vista al cambiar de módulo.
- Archivos: frontend.py, maestro M033, especificaciones 0.1.36 y diario.

## T047 - Identidad y deduplicación antes de la carga

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «Estamos seguros de que al asignar a la base de datos cada dato es único y no se van a solapar y luego cuando probemos con todas las noticias no se van a solapar unos con otros, etcétera. Vamos a asegurarnos de eso.»
- Fuentes: maestro 15.18 y 15.20, índice y manifiesto T045, código de auditoría.
- Trabajo: validación automática de identidad y duplicados antes de publicar auditorías nuevas, resumen de identidad en la interfaz y comando para comprobar auditorías existentes. Se documentan restricciones y pruebas de aceptación para DuckDB, todavía pendiente.
- Archivos: backend.py, frontend.py, maestro M034, especificaciones 0.1.37 y diario.
- Validación: suites contratos, fuente y auditoría. Piloto T045 verificado por manifiesto e índice: 100.000 IDs de origen, 100.000 filas de contenido exacto distinto y cero copias exactas. La auditoría del original completo y la carga DuckDB siguen pendientes.
- Prueba sintética adicional: lotes de 1, 3 y 100 filas produjeron los mismos IDs y representantes. Se detectaron dos copias exactas entre lotes, se conservaron registros con el mismo titular y distinto ticker, y se rechazó un representante incorrecto.

## T048 - Revisión de la implementación existente

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «Quiero que hagas una revisión exhaustiva del código de todo lo que está implementado hasta ahora en busca de bugs, errores de lógica, errores matemáticos y alucinaciones».
- Alcance: contratos y manifiestos, adquisición, lectura CSV, auditoría, identidad y deduplicación, cobertura, borradores, simulación, CLI e interfaz. Referencias: maestro 15.16–15.25, JSON 0.1.37 y piloto T045. Esta intervención revisa y reproduce; no modifica el código.
- Hallazgos reproducidos: una edición basada en un borrador anterior sobrescribe reglas añadidas desde otra vista; una regla de exclusión de sentimiento por HTML afecta a titulares limpios cuando el HTML solo aparece en el cuerpo; una regla para COLUMN_COUNT_INVALID simula cero incidencias pese a existir un rechazo estructural; la calificación temporal es muy baja con todas las filas en revisión temporal si la acción no implica exclusión directa; la verificación de identidad acepta campos iguales con hashes internos distintos si representantes y recuentos se ajustan; el formato de 12 horas sin AM/PM acepta una hora como determinada o la clasifica como medianoche; se puede declarar un derivado como completo o aportar una huella padre sintácticamente válida sin verificar el original; un fallo simulado al guardar el manifiesto final deja archivos listos con estado running y bloquea reusar el mismo ID.
- Comprobaciones positivas: suites contratos, fuente y auditoría; CLI de identidad T045 (100.000 filas y cero duplicados exactos); prueba automatizada de navegación, apertura del piloto y paginación de TIME_MIDNIGHT (96.314 resultados y páginas de 50); git diff --check. El escenario de identidad con hashes incoherentes se reprodujo en un índice sintético abierto directamente, no en el piloto publicado ni eludiendo su huella.
- Pendientes: corrección de los hallazgos, auditoría del CSV completo y validación de rendimiento a escala. DuckDB, aplicación de tratamientos, modelos y análisis empírico quedan fuera de la implementación actual.

## T049 - Correcciones de la revisión T048

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «Arregla todos los errores que has encontrado».
- Referencias: ocho hallazgos reproducidos en T048, maestro y piloto T045.
- Trabajo: exclusión de sentimiento por titular, indicador temporal con pendientes, recuento separado de rechazos previos, detección de guardados obsoletos bajo bloqueo SQLite, recálculo de hashes internos, formato de 12 horas sin AM/PM indeterminado, verificación del original para muestras y reconocimiento por huella de pilotos, y recuperación del manifiesto final.
- Verificación: las ocho regresiones pasaron en fixtures y se revalidó el índice histórico T045: 100.000 identidades y cero copias exactas. No se ejecutó auditoría completa ni carga DuckDB.
- Archivos: backend.py, frontend.py, maestro M035, especificaciones 0.1.38 y diario.

## T050 - Segunda revisión de código y correcciones

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «Haz otra pasada usando la skill superpower y asegúrate de que no hay más errores en el código.»
- Información: T049, maestro 15.16 y 15.19, código y piloto T045. Revisión independiente de recuperación con un subagente.
- Trabajo: cuatro casos reproducidos y corregidos: recuperación con productos incompletos, recuperación con original padre alterado, bloqueo del reintento tras fallo al escribir el manifiesto inicial y candidatas a fin de día infladas por copias consolidadas.
- Validación: cuatro regresiones superadas, más suites contratos, fuente y auditoría. Piloto T045 revalidado, 100.000 identidades y cero copias exactas. Pendiente prueba a escala completa.
- Archivos: backend.py, maestro M036, especificaciones 0.1.39 y diario.

## T051 - Preparación de la auditoría de prueba

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «Deja todo listo para que ejecute la auditoría con los datos de prueba».
- Información utilizada: maestro 15.23, muestra local T040 y procedencia FNSPID, frontend y verificación de origen del backend.
- Trabajo: botón Preparar muestra de prueba, con ruta local, alcance Muestra, dialecto, mapeo, formato de fecha, semilla 42 y huella padre; conserva la confirmación manual. Maestro M037 y especificaciones 0.1.40 sincronizados.
- Validación: se lanzó una auditoría temporal desde la ventana con la configuración precargada. Abrió el Informe con 100.000 registros interpretados, original verificado y cero copias exactas. La ejecución del usuario queda lista desde la interfaz.

## T052 - Selector genérico de registros

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «Quiero que sea genérico para todos los registros. Creo que el botón diga abrir registro y si son los 10.000 de prueba, pues los 10.000 de prueba. O sea, pero que estén separados quizá los CSVs, los de prueba de los totales».
- Referencias: maestro 15.23, frontend T051 y datos locales FNSPID.
- Trabajo: un único botón Abrir registro agrupa CSV de prueba y CSV completos, ofrece búsqueda de otros CSV y precarga formato, alcance y procedencia para archivos conocidos. No se movieron los CSV. Maestro M038 y JSON 0.1.41 sincronizados.
- Validación: prueba automatizada del selector y de las tres opciones conocidas, carga de otro CSV y auditoría completa del derivado de 10.000 registros desde la ventana, con alcance muestral y huella padre verificada. El CSV total solo se seleccionó para verificar la configuración.

## T053 - Revisión de contratos tras el selector genérico

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «Haz otra revisión del código buscando bugs, errores lógicos, errores en los contratos, alucinaciones.»
- Referencias: AGENTS.md, maestro 15.16–15.23, especificaciones 0.1.41, T049–T052, backend, interfaz y piloto T045.
- Hallazgos reproducidos: una revisión pendiente genérica sobre TIME_CLOCK_MISSING deja impacto temporal de 0 % aunque todas las filas queden pendientes; una fecha con año o año y mes más hora y zona puede quedar sin incidencia temporal pese a carecer de día; abrir una auditoría acepta un manifiesto marcado como cancelado; cambiar de CSV mantiene visible la inspección anterior; un offset superior al entero de SQLite provoca un traceback en la CLI. Se comprobó también que la huella del padre no acredita el método de extracción declarado: una muestra sin registros del original puede recibir parent_source_verified=true. Es un límite documentado de la procedencia, no una comprobación de pertenencia.
- Validación: suites contratos, fuente y auditoría superadas. Se revalidó el piloto T045, con 100.000 filas y cero copias exactas. Se reprodujo la inspección obsoleta con la ventana. Auditoría a escala completa pendiente.
- Archivos: diario. Revisión sin cambios de código. Hallazgos pendientes de corrección.

## T054 - Correcciones de la revisión T053

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «Arregla todos los errores.»
- Referencias: T053, maestro 15.18, 15.19 y 15.23, código y piloto T045.
- Trabajo: incidencia de día desconocido, revisión genérica computada en impacto temporal, validación de estado al abrir, limpieza de inspección al seleccionar, límites de paginación y año, y separación de huella del padre y verificación de extracción.
- Validación: suites contratos, fuente y auditoría; regresiones de T053 en backend y ventana; revalidación de T045 con 100.000 filas, cero copias exactas. El original completo no fue auditado.
- Archivos: backend.py, frontend.py, maestro M039, especificaciones 0.1.42 y diario.

## T055 - Revisión de casos límite después de T054

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «Haz otra pasada en busca de bugs y errores usando superpowers.»
- Referencias: AGENTS.md, maestro 15.18 y 15.23, código vigente, T054 y piloto T045.
- Hallazgos reproducidos: el día ordinal 366 de un año no bisiesto puede desplazar el registro al año siguiente sin incidencia; un manifiesto incompleto con estado finalizado produce KeyError en vez de un error de contrato; con delimitador explícito se propone como válido un CSV con filas de diferente anchura y sin advertencia, aunque se conserva el recuento de filas coincidentes.
- Comprobaciones: suites contratos, fuente y auditoría superadas. Piloto T045 revalidado con 100.000 identidades y cero copias exactas. No se auditó el CSV completo. Revisión sin cambios de código.

## T056 - Correcciones de la revisión T055

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «arregla todo».
- Referencias: T055, maestro 15.18 y 15.23, backend, piloto T045.
- Trabajo: validación del día ordinal 366 y reutilización en cobertura, error de contrato para manifiestos incompletos y advertencia con recuento de anchos irregulares en la inspección.
- Validación: tres regresiones superadas, incluidas fechas bisiestas válidas; suites contratos, fuente y auditoría; 100.000 identidades revalidadas en el piloto. Pendiente auditoría del CSV completo.
- Archivos: backend.py, maestro M040, especificaciones 0.1.43 y diario.

## T057 - Revisión posterior a T056

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «haz otra pasada».
- Referencias: maestro, diario, código vigente y correcciones T056.
- Hallazgo reproducido: el formato semanal %Y-%W-%w admite «2021-00-1» y Python lo interpreta como 28 de diciembre de 2020. La auditoría registra año 2020 sin incidencia DATE_INVALID. Este caso requiere definir y validar la coherencia del año civil con la semana.
- Comprobaciones: suites contratos, fuente y auditoría superadas. El caso se reprodujo mediante una auditoría sintética. El original completo sigue pendiente.
- Archivos: diario. Revisión sin cambios de código.

## T058 - Año civil en formatos semanales

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «Perfecto, hazlo así.»
- Referencias: T057 y regla aprobada de año civil para los recuentos anuales.
- Trabajo: validación compartida por auditoría y cobertura. Los formatos semanales civiles que resuelven fuera del año declarado se marcan como fecha inválida. Las semanas ISO se atribuyen según la fecha resuelta.
- Validación: casos de %U, %W, %y y semana ISO interanual, más suites contratos, fuente y auditoría.
- Archivos: backend.py, maestro M041, especificaciones 0.1.44 y diario.

## T059 - Revisión de fechas redundantes

- Prompt literal: «Hace otra pasada en busca de errores.»
- Hallazgo reproducido: el formato %Y-%m-%d %j acepta «2021-01-02 001» y acaba asignando la fecha al 1 de enero sin incidencia. El día ordinal y el día civil se contradicen. El cálculo de cobertura comparte este resultado.
- Validación: semana civil fuera de año rechazada, semana ISO interanual válida atribuida al año civil resuelto y semana ISO 53 inexistente rechazada en los casos probados. Suites contratos, fuente y auditoría superadas. Hallazgo pendiente de corrección.

## T060 - Coherencia de fechas civiles y ordinales

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «Haz que la validación de fecha sea coherente.»
- Referencias: T059, maestro 15.18 y parser del backend.
- Trabajo: exigir que el día ordinal coincida con la fecha civil, también en formatos sin año explícito. Auditoría y cobertura comparten la validación.
- Validación: casos contradictorios, día civil imposible, ordinales con diferentes anchuras, día bisiesto, fechas sin año e ISO interanual. Suites contratos, fuente y auditoría superadas.
- Archivos: backend.py, maestro M042, especificaciones 0.1.45 y diario.

## T061 - Resumen lateral de incidencias

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «en incidencias y decisiones quiero que refleje a la izquierda la incidencia con el porcentaje sobre el total y la gravedad junto con la solucion recomendada».
- Referencias: maestro 15.18 y 15.23, piloto T045 y catálogo de estrategias.
- Trabajo: resumen lateral con filas afectadas sobre el total delimitado, gravedad máxima observada en el índice y recomendación del catálogo. La cobertura se indica en intervalos. Archivos: backend.py y frontend.py.
- Validación: apertura del piloto en la ventana, con TIME_MIDNIGHT, 96,31 %, gravedad Advertencia y cobertura por intervalos.

## T062 - Tabla de incidencias y acción de decisión

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «una columna con incidencia a la derecha un porcentqaje a la derecha la gravedad y un boton con la solucion recomendada en una lista desplegable donde se pueden elejir mas y un boton de ejecutar decision».
- Trabajo: tabla seleccionable con incidencia, porcentaje y gravedad. La selección carga la recomendación y sus alternativas. Ejecutar decisión registra la regla mediante el flujo de borrador existente.
- Validación: ventana con piloto T045, selección de TIME_MIDNIGHT, porcentaje, gravedad, recomendación y botón habilitado. Archivo afectado: software/frontend.py.

## T063 - Revisión de la interfaz con Impeccable

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «puedes revisar la app con impeccable».
- Referencias: maestro 15.23, guía de evaluación local de Impeccable 4.9.1 y software/frontend.py.
- Revisión estática: la acción «Ejecutar decisión» guarda un borrador; seleccionar una incidencia del resumen actualiza la estrategia sin actualizar la consulta ni limpiar la evidencia previa; se muestran códigos internos y evidencia en JSON; las tablas tienen requisitos de anchura que conviene comprobar al renderizar.
- Límites: el motor de Impeccable no pudo inicializarse. La comprobación local de geometría con uv en modo offline quedó bloqueada por la dependencia CustomTkinter en la caché de prueba. Sin cambios en el software.

## T064 - Mejoras de la interfaz de decisiones

- Fecha conocida: 14 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «aplica todas las mejoras».
- Referencias: T063 y maestro 15.23.
- Trabajo: selección única desde el resumen, consulta automática de la incidencia, limpieza de evidencia previa, nombres legibles y evidencia por campos. Se compactó la tabla de detalle, se mantuvieron los filtros y se añadió el acceso directo a simular el borrador. El botón indica «Guardar decisión» y confirma el guardado junto al formulario.
- Validación: compilación de frontend.py, suite de auditoría, diff sin errores de formato y prueba de selección, filtro, evidencia y acceso a simulación con controles simulados. La comprobación visual de anchuras y teclado queda pendiente por falta de CustomTkinter en este entorno.
- Archivos: software/frontend.py y diario.


## T065 - Decisiones globales y simplificación de Auditoría

- Fecha conocida: 15 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «no quiero que las decisiones sean por ticker quiero que para todos los casos de error ofrezca la solucion junto con otras para pode valorar y elegir la mas adecuada para el total de los datos, la interface es de una complejidad innecesaria»; aceptación: «si, adelante».
- Referencias: AGENTS.md, maestro 15.23–15.24, código de frontend y flujo de borradores del backend.
- Trabajo: navegación de auditoría reducida a Archivo, Decisiones e Impacto; parámetros de formato plegados, confirmación D02 visible; resumen por tipo de incidencia con total afectado, proporción, gravedad, recomendación, alternativas y decisión guardada. Guardar asigna la regla a todas las filas de ese tipo en la auditoría, sin filtros por ticker/fuente/año. La inspección paginada de filas permanece accesible en ventana aparte y no cambia la decisión global. Se mantiene la simulación separada.
- Validación ejecutada: compilación sintáctica de backend.py y frontend.py con Python 3.14.7; git diff --check sin errores. No se ejecutó la aplicación gráfica ni pruebas automatizadas; queda pendiente comprobar el render y el flujo interactivo en el equipo del usuario.
- Archivos: software/frontend.py, DOCUMENTO_MAESTRO.md, ESPECIFICACIONES_TECNICAS.json y DIARIO_IA.md.


## T066 - Verificación de texto en toda la muestra de prueba

- Fecha conocida: 15 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «puedes revisar primero que no sena todo titulales en la muestra completa?»
- Información utilizada: AGENTS.md, maestro 15.18, CSV de 100.000 registros y auditoría T045.
- Trabajo: recorrido secuencial de todas las filas de `trabajo/pruebas/T040/primeros_100000.csv`, sin modificar datos; recuento de campos de titular, cuerpo, resúmenes, URL, ticker, fecha y publisher. SHA256 del CSV comparado con la huella fuente del informe T045.
- Resultado: 100.000 filas; título, URL, ticker, fecha y publisher no vacíos en 100.000; Article y cada uno de los cuatro campos de resumen vacíos en 100.000. La huella coincide con T045, cuyo informe registra 100.000 interpretadas y cero rechazos estructurales. El resultado solo cubre esta muestra inicial y no se extrapola al CSV original de 5,73 GB.
- Archivos: DIARIO_IA.md, DOCUMENTO_MAESTRO.md, ESPECIFICACIONES_TECNICAS.json y AGENTS.md. Sin cambios en código o datos.


## T067 - Recorrido completo del CSV original

- Fecha conocida: 15 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «revisa el csv original al completo».
- Información utilizada: AGENTS.md, maestro 15.18, original FNSPID `All_external.csv` en su ruta local content-addressed.
- Trabajo: recorrido streaming de todo el archivo, sin modificarlo ni guardar productos. Parser CSV estricto, UTF-8 estricto, coma, comillas dobles y conteo de registros con anchura igual a las 11 columnas. Huella SHA256 calculada en el mismo recorrido. Recuento de campos no vacíos para titular, cuerpo, resúmenes, ticker, URL, publisher, author y fecha.
- Resultado: 5.731.397.037 bytes; SHA256 `5d4c018036bd82ca821da71b7a9c0c7db3289642e0fc6f897ea69f4a0c5135c3`, coincidente con el identificador del archivo; 13.057.514 registros, cero errores de parseo, cero filas vacías y cero anchos irregulares. `Article_title` no vacío en 13.057.513; `Article` en 1.248.312 (9,5601 %); los cuatro resúmenes vacíos en todos; ticker en 3.252.887 (24,9120 %); URL en 13.056.828 (99,9947 %); publisher en 4.026.643 (30,8377 %); author en 1.186.315 (9,0853 %); Date en todos. No equivale a la auditoría P03 completa: no calcula el conjunto de incidencias, duplicados, concentración ni tratamientos, y no crea índice ni DuckDB.
- Archivos: DIARIO_IA.md, DOCUMENTO_MAESTRO.md, ESPECIFICACIONES_TECNICAS.json y AGENTS.md. Sin cambios en código ni datos.


## T068 - Política y decisiones para ticker ausente

- Fecha conocida: 15 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «perfecto, refleja la decision en los documentos e implementala en el codigo y las spcs tecnicas».
- Decisión aceptada por el usuario en el contexto de esta petición: proponer empresa usando el titular cuando falte el símbolo, con validación; usar titulares como texto para sentimiento dada la ausencia mayoritaria de cuerpo, manteniendo sin vínculo a precios las noticias cuya empresa no se resuelva.
- Información utilizada: AGENTS.md, maestro y JSON T067/0.1.48, diario, backend y frontend actuales, y resultados del recorrido completo T067 (13.057.514 filas; Article no vacío en 9,5601 %; cuatro resúmenes vacíos).
- Trabajo ejecutado: `estrategias_incidencia` ofrece para TICKER_MISSING cuatro opciones globales: proponer empresa desde el titular contra catálogo versionado (recomendada), asignar manualmente con evidencia verificable, conservar para titulares sin join empresarial/de precios, o excluir del panel empresarial preservando la noticia. El simulador clasifica las dos opciones de asignación como pendientes, no como vínculos resueltos. La interfaz muestra nombres específicos por incidencia. Se actualizaron política de identidad, esquema, estado de interfaz y aceptación V60 en el maestro y su representación JSON; se incrementó la versión documental a 0.1.49 y se actualizó la huella de sección 15.
- Archivos: AGENTS.md, DIARIO_IA.md, DOCUMENTO_MAESTRO.md, ESPECIFICACIONES_TECNICAS.json, software/backend.py y software/frontend.py.
- Pendiente/limitación: no existe todavía catálogo histórico de alias, algoritmo de adjudicación, formulario de evidencia, aplicación de asignaciones ni carga DuckDB. No se ejecutó batería de tests ni auditoría adicional de datos.


## T069 - Revisión del papel semántico de empresas en titulares

- Fecha conocida: 15 de noviembre de 2026. Herramienta: Codex.
- Prompts literales de esta conversación:
  - «como funcionaria la validacion con catalogo versionado?»
  - «explicame como comprobaria si la mencion en el titular es o no referente a la empresa o la menciona en oposicion a otra?»
  - «como se revisaria esto, no valdria solo con un diccionario , tendria que usarse un llm para entender la relacion entre las palabras no? registra toda la conversacion en el diario»
- Contexto y respuestas: se explicó que un catálogo versionado vincula alias con identidad estable y vigencias, pero no determina el papel de la empresa en la noticia; se distinguieron sujeto/actor, contraparte y comparación. El usuario pregunta si basta el diccionario o se requiere LLM. Propuesta técnica: separar detección de menciones de extracción de relaciones; diccionario/catálogo genera candidatos, y reglas, modelo supervisado o LLM pueden proponer papel. No se acordó que LLM sea obligatorio ni método científico aprobado.
- Propuesta de revisión: etiquetar spans y papeles (sujeto principal, actor/contraparte, comparación/competidor, otro/indeterminado), revisar una muestra estratificada por dos personas con adjudicación, y evaluar precisión/cobertura por clase y desacuerdos. Titulares breves o ambiguos quedan para revisión o sin empresa vinculada. Si se estudia LLM, proponer ejecución local, versionar modelo/prompt/salida/umbral, no confiar en su autoconfianza, y no asignar empresas al panel hasta aprobar y evaluar el protocolo. No enviar titulares a servicios externos.
- Documentación: se añadieron la propuesta y el caso de aceptación V61 en maestro 15.18, 15.23 y 15.24; JSON técnico actualizado a 0.1.50 con huella de sección 15 recalculada; AGENTS actualizado. No se modificó código ni se implementó extracción semántica.
- Limitación: no se ha creado muestra adjudicada, no se han contrastado modelos o fuentes externas, y el uso de LLM queda pendiente de decisión metodológica del estudiante.


## T070 - Descarga y exploración preliminar de noticias Yahoo Finance

- Fecha conocida: 15 de noviembre de 2026. Herramientas: Codex, Hugging Face API y Python local.
- Prompt literal: «podemos descargar la de yahoo finance y hacer una exploracion inicial antes de una auditoria seria».
- Fuente: `luckycat37/financial-news-dataset`, instantánea pública no gated, revisión `6d997eb7c8293502ac3533fe559285531f5c3619` (2025-03-18), basada en artículos publicados en finance.yahoo.com. La tarjeta declara CC BY-NC-SA 4.0/no comercial; se registra solo como afirmación del distribuidor. No se verificaron derechos de los editores originales ni es dictamen legal.
- Descarga: siete ficheros XZ 2017–2023 y README, 105.919.076 bytes comprimidos. Cada fichero XZ validado contra tamaño y SHA256 LFS de la API antes de publicar. Guardado inmutable bajo `trabajo/originales/c325209462484be9c4acaed9ac82c642d228a1b702ff9ea15feefe8ef669d454/`; el ID de carpeta es SHA256 del inventario de los siete nombres, tamaños y SHA256. Manifiesto local `procedencia.json` conserva commit, URLs, huellas y nota de uso.
- Exploración: recorrido íntegro de los siete arrays sin materializar el corpus en memoria y sin modificar/descomprimir los originales; informe agregado en `trabajo/descargas/yahoo-finance-exploracion/6d997eb7c8293502ac3533fe559285531f5c3619/exploracion_preliminar.json`. Se contaron 70.974 objetos con título, cuerpo, fecha, URL, idioma, dominio y campo de ticker(s) mencionados en todos. El cuerpo mediano mide 4.323 caracteres. 49 símbolos únicos; 19.702 filas (27,8 %) indican múltiples símbolos. Fechas de publicación parseables, pero las 70.974 no llevan zona horaria. Cero URL exactas repetidas; 758 parejas de titular normalizado y timestamp son candidatas, no duplicados confirmados. Se hallaron 30.726 números no finitos (30.706 NaN en `related_companies`, 20 en campos de precios).
- Hallazgo de cuadre: documentación del publicador afirma 51.272 artículos, pero arrays contienen 70.974. Exactamente 51.272 filas tienen un solo `mentioned_companies`; 19.702 contienen varios. La coincidencia sugiere que la cifra publicada podría referirse a registros con un único ticker, pero no se confirmó su explicación; no se afirma corrupción.
- Uso y límites: conservar originales. Una futura copia DuckDB debe convertir no finitos en NULL. Ignorar las predicciones de sentimiento/emoción y las cotizaciones incluidas; `mentioned_companies` no certifica que una empresa sea sujeto del titular y `related_companies` es afinidad industrial, no mención. Fuente única/domain finance.yahoo.com. La exploración no es auditoría P03, no evalúa texto/relaciones, licencia de origen, selección final ni sustitución de FNSPID.
- Documentación actualizada: maestro (T070, fuente y resultados), especificaciones JSON 0.1.51 con huella de sección 15 y AGENTS. Sin cambios en código ni datos de estudio.
- Validación efectuada: siete tamaños/SHA256 correctos; los datos completos se recorrieron y el informe se serializó como JSON estricto. Pendiente auditoría formal y aclaración de 51.272 vs 70.974.


## T071 - Carpeta de CSV originales y limpieza de artefactos de prueba

- Fecha conocida: 15 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «crea una carpeta especifica para guardar los csv originales, borra las pruebas y demas trabajemos con los archivos imprescindibles.eliminemos verbose de archivos».
- Decisión operativa interpretada: mantener originales de estudio y documentación de seguimiento; quitar muestras, cachés y productos de auditorías piloto regenerables. Conservar por separado evidencia mínima de procedencia que aún referencia al CSV fuente.
- Trabajo: movido el directorio content-addressed FNSPID completo a `trabajo/csv_originales/5d4c018036bd82ca821da71b7a9c0c7db3289642e0fc6f897ea69f4a0c5135c3/`, preservando `All_external.csv` y `procedencia.json`. `trabajo/originales/` conserva los originales Yahoo XZ/JSON. Backend publica archivos `.csv` en `csv_originales`; frontend actualiza la ruta FNSPID, elimina accesos a muestras y botones de pilotos inexistentes, conserva selección manual para muestras futuras. El fallback de procedencia muestral apunta a la nueva ruta.
- Limpieza: eliminados `trabajo/pruebas/T040` (2 CSV derivados, ~24,8 MB más metadatos), las salidas de auditoría/piloto de `output/runs` (aprox. 1,14 GB), y `.ruff_cache`. Se conservaron `output/runs/.gitkeep` y el manifiesto de adquisición `56df4ab0d4134b20a805e33b64a388c6`, citado desde el manifiesto del CSV. Se mantuvo el informe agregado de exploración Yahoo, los originales, bibliografía y documentos de proyecto. No se compactó el diario histórico: las reglas del proyecto exigen su carácter acumulativo.
- Documentación actualizada: rutas e inventario en maestro/JSON, estado T071 en AGENTS y diario. JSON técnico 0.1.52 con huella de la sección 15.
- Validación: sintaxis Python compilada; rutas viejas de muestras/pilotos buscadas en el frontend; SHA256 del CSV tras moverlo volvió a coincidir (`5d4c018036bd82ca821da71b7a9c0c7db3289642e0fc6f897ea69f4a0c5135c3`, 5.731.397.037 bytes). No se ejecutaron pruebas de software. Próximo paso para cualquier prueba: recrear una muestra y auditoría.


## T072 - Selector nativo directo para CSV

- Fecha conocida: 15 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «para selecionar que se abra una ventana de seleccion de archivos y se seleccionan manualmente».
- Trabajo: el botón «Seleccionar CSV…» abre directamente `filedialog.askopenfilename`, con filtro CSV y sin pantalla intermedia de categorías. Se inicia en `trabajo/csv_originales` si existe. Al cancelar, no cambia el registro. FNSPID reconocido precarga mapeo y alcance completo; cualquier otro archivo se propone como muestra, con configuración genérica revisable y alcance ajustable.
- Archivos: `software/frontend.py`, `DOCUMENTO_MAESTRO.md`, `ESPECIFICACIONES_TECNICAS.json` (0.1.53), `AGENTS.md` y este diario.
- Validación inicial: compilación sintáctica del frontend, diff sin errores y huella de sección 15 sincronizada. La GUI se verificó después en T073.


## T073 - Instalación del entorno y verificación interactiva del frontend

- Fecha conocida: 15 de noviembre de 2026. Herramientas: Codex, `uv` y automatización de interfaz de Windows.
- Prompt literal: «instala lo que necesites y chequealo».
- Información utilizada: AGENTS.md, maestro y especificaciones T072/0.1.53, código actual de `software/frontend.py` y original FNSPID local.
- Trabajo: al inicio solo estaba disponible Python 3.11 y faltaba `customtkinter`. `uv run software/frontend.py` no pudo alcanzar PyPI desde el entorno restringido; con la autorización expresa del usuario se ejecutó con permisos de instalación y arrancó con CPython 3.14.7 y tres paquetes instalados en el entorno de `uv`. Se abrió la GUI real.
- Verificación visual: la ventana principal arranca y muestra las pestañas de la aplicación. «Seleccionar CSV…» abre el diálogo nativo en `trabajo/csv_originales/` con filtro CSV. Se eligió el FNSPID completo; la pantalla lo identificó como «Archivo completo», cargó la ruta correcta, UTF-8, coma, comillas dobles, cabecera, formato de fecha y mapeo de Date/Article_title/Stock_symbol/Publisher/Article. Al volver a abrir el selector y cancelar, la ruta y el mapeo existentes se conservaron.
- Alcance: no se inspeccionó ni auditó el archivo de 5,73 GB; no se ejecutó la auditoría. La instancia abierta por esta intervención se cerró. Sin cambios de código ni de datos.
- Archivos de seguimiento: DIARIO_IA.md, DOCUMENTO_MAESTRO.md, ESPECIFICACIONES_TECNICAS.json y AGENTS.md. Especificaciones 0.1.54; huella de sección 15 recalculada.


## T074 - Reorganización plana de datos y conversión Yahoo a CSV

- Fecha conocida: 15 de noviembre de 2026. Herramienta: Codex.
- Prompt literal: «podemos simplificar y descomprimir todos los csv en una carpeta que se llame datos y borrar el resto, simplifiquemos la jerarquia de archivos que es una locura.los des csv en una carpeta llamada datos y ya esta».
- Decisión expresa del usuario: convertir a CSV los siete archivos Yahoo, que eran JSON comprimidos en XZ. Los campos lista/objeto se conservarían serializados como JSON en sus celdas.
- Información utilizada: AGENTS.md, maestro y especificaciones T073/0.1.54; manifiestos locales T067/T070/T071; los siete XZ Yahoo, su README y exploración; original FNSPID y manifiesto de adquisición.
- Conversión ejecutada antes de retirar los XZ: comprobados los siete tamaños y SHA256 de entrada contra `procedencia.json`; exportado un CSV por año a `datos/` con unión de 169 columnas. Listas/diccionarios serializados como JSON válido; 30.726 valores NaN/infinito normalizados a null. Se verificaron las 70.974 filas por año frente al informe de exploración y se releyó cada CSV con parser estricto comprobando cabecera y 169 campos por fila.
- Organización: FNSPID movido sin transformación a `datos/All_external.csv`; huella posterior al movimiento `5d4c018036bd82ca821da71b7a9c0c7db3289642e0fc6f897ea69f4a0c5135c3`, 5.731.397.037 bytes. Procedencia FNSPID, inventario/hash de XZ Yahoo, huellas de CSV derivados y el informe de exploración quedaron directamente en `datos/`. Eliminada la jerarquía `trabajo/` tras completar la conversión y mover los documentos necesarios; se conserva el manifiesto de adquisición FNSPID en `output/runs/` como historial.
- Código: `backend.DATA_DIR` apunta a `datos/`; FNSPID se reconoce por su ruta plana. Las descargas CSV se publican directamente en `datos/`, con sufijo hash si el mismo nombre ya existe con distinto contenido. La raíz operativa predeterminada pasa a `output/` para staging y manifiestos.
- Archivos modificados: `.gitignore`, `software/backend.py`, `software/frontend.py`, `AGENTS.md`, `DOCUMENTO_MAESTRO.md`, `ESPECIFICACIONES_TECNICAS.json`, este diario y los archivos de datos bajo `datos/`. `datos/` se excluye de Git para evitar añadir accidentalmente CSV de varios GB. Especificaciones 0.1.55; huella SHA256 de la sección 15 recalculada.
- Límite: la conversión no es auditoría P03 ni validación de licencia de los artículos Yahoo; no se ejecutaron auditorías ni se añadieron pruebas.

## T075 - Auditoría P03 del original FNSPID

- Fecha conocida: 15 de noviembre de 2026. Herramienta: Codex y Python local.
- Prompt literal: «adelante con P tres.»
- Fuentes: maestro 15.17–15.19, diario T067/T074 y `datos/All_external.csv`.
- Validación previa: suite interna de auditoría superada. Configuración de lectura según el mapeo FNSPID de la aplicación, UTF-8, coma, comillas dobles, fecha con zona, semilla 42 y alcance completo.
- Ejecución: `output/runs/T075-fnspid-completo/`. En curso. No se fijaron umbrales de longitud/volumen ni se declararon ventanas de cobertura sin referencia.

- Aclaración del usuario durante la ejecución: «Aunque no esté el ticker, podemos usar el nombre de la empresa.» Es coherente con T068/T069: el nombre permite proponer una empresa; se conserva el ticker original ausente y el cruce bursátil exige comprobar identidad, papel en el titular y vigencia del símbolo. La auditoría en curso mantiene los faltantes originales y no aplica asignaciones.


## T076 - Inferencia de ticker y sentimiento por empresa

- Petición literal: «descuerdo, registra que lo hacemos asi. el problema es cuando se menciona otra empresa de pasada o como saber si esta hablando bien o mal de la empresa de la que hemos convertido el ticker»
- Se interpretó «descuerdo», junto con «registra que lo hacemos asi», como aceptación de la regla global de la respuesta anterior. Se registró en el maestro y en las especificaciones 0.1.56.
- Propuesta de la IA: anotar papel y sentimiento por empresa con evidencia textual, distinguiendo mención incidental, neutral e indeterminado. Evaluar el LLM local frente a una muestra anotada manualmente antes de automatizar los casos ambiguos.
- Intervención documental con Codex y PowerShell/Python. Se consultaron AGENTS, maestro, diario, especificaciones y Git. JSON validado y huella SHA256 de la sección 15 recalculada. Implementación y evaluación pendientes.

## T077 - Desambiguación de empresa en auditoría con llama.cpp

- Fecha: 15 de noviembre de 2026. Petición literal: «registralo en la documentacion y implementalo. que se ejecute con llama.ccp».
- Decisión: un único Qwen3-1.7B para resolver referencias ambiguas a empresa en Auditoría. Se interpretó «llama.ccp» como llama.cpp. Se mantuvo la regla de catálogo y vigencia de T076.
- Con Codex, PowerShell y Python se consultaron AGENTS, maestro, diario, especificaciones y Git, así como las fuentes oficiales de llama.cpp y Qwen GGUF. En backend.py se incorporó la mitigación al borrador, la generación de candidatas y la consulta local al servidor. frontend.py muestra la opción y las propuestas en Impacto. La simulación escribe un JSONL con trazabilidad por fila.
- Maestro y especificaciones 0.1.57 sincronizados con la huella de la sección 15. Se comprobó disponibilidad local: no se encontró llama-server ni pesos GGUF en datos/output. WinGet no pudo arrancar en el entorno de ejecución y la consulta a la API de GitHub desde PowerShell no resolvió el host. Pendientes el catálogo histórico operativo, los pesos y la verificación de inferencia real.
- Comprobaciones locales: ambos módulos compilan, el JSON de especificaciones se lee y su huella coincide con el maestro. Con cuatro filas sintéticas y una respuesta de servidor simulada se obtuvieron dos propuestas, dos casos pendientes y una única consulta al modelo. Se verificó la huella del JSONL generado.

## T078 - Arranque automático de Qwen3 al cargar el CSV

- Fecha: 15 de noviembre de 2026. Petición literal: «puedes incluir el llm dentro del codigo del proyecto para que arranque cuando se cargue el  .csv como parte de el tratamiento de datos anterior a duckdb».
- Se consultaron AGENTS, Git, maestro, diario, especificaciones y el código de carga y mitigación. Con Codex y PowerShell/Python se integró el ciclo del servidor en backend.py y frontend.py. La ventana lo inicia al seleccionar el CSV, lo reutiliza en Impacto y lo detiene al cerrar. Para el backend independiente, el proceso se abre solo al primer caso ambiguo y se cierra al finalizar.
- Se excluyó `output/modelo/` de Git. Maestro, AGENTS y especificaciones 0.1.58 actualizados. No se encontraron llama.cpp en PATH ni el GGUF en la ruta local. Siguen pendientes la inferencia real y la aplicación a DuckDB.
- Comprobación con proceso simulado y respuesta de salud simulada: el arranque se ejecuta una vez, reutiliza la sesión y detiene el proceso una sola vez. Ambos módulos compilan y la huella de la sección 15 coincide con las especificaciones.

## T079 - Comprobación real de Qwen3 con llama.cpp

- Fecha: 15 de noviembre de 2026. Petición literal: «puedes comprobar si funciona?».
- Herramientas: Codex, PowerShell, curl y Python. Se consultaron AGENTS, Git, maestro, especificaciones y los repositorios oficiales de Qwen y llama.cpp. La ejecución restringida bloqueó DNS y HTTP de bucle local (WinError 10013). La ejecución autorizada descargó llama.cpp b12416 CPU x64 portátil y Qwen3-1.7B-Q8_0.gguf (1.834.426.016 bytes) en output/modelo/. La ruta oficial Q4_K_M daba 404. Se corrigió la ruta de pesos en backend.py.
- Prueba real de la función de propuestas con índice y catálogo sintéticos: 6 filas examinadas, 4 consultas, 5 propuestas y 1 pendiente. Se comprobó la huella del JSONL. Dos propuestas eran incorrectas: una fuente elegida como protagonista y un titular con dos protagonistas etiquetado con una sola.
- Se ajustó el prompt con ejemplos de atribución y abstención. En 8 consultas reales directas al backend con identificadores del catálogo sintético, se obtuvieron 7 resultados esperados, incluidos los dos fallos iniciales. Una mención incidental de Apple siguió aceptándose. Se descartó un ajuste posterior que empeoraba el comportamiento observado. Evaluación diagnóstica, con ejemplos reutilizados durante la revisión. Quedan pendientes un catálogo histórico operativo y la evaluación sobre titulares reales anotados.
- Maestro y especificaciones 0.1.59 sincronizados. Los pesos y ejecutables locales están excluidos de Git.

## T080 - Piloto de desambiguación con titulares reales de FNSPID

- Fecha: 15 de noviembre de 2026. Petición literal: «puedes coger una muestra de datos reales?».
- Herramientas: Codex, PowerShell, Python con csv, backend de desambiguación y llama.cpp b12416 CPU con Qwen3-1.7B Q8_0. Se consultaron AGENTS, Git, diario, maestro y especificaciones. Se localizaron titulares con varias empresas y se seleccionaron 12 entre los primeros 6.947 registros de datos de All_external.csv.
- Codex indicó las candidatas y la expectativa antes de inferir, leyendo el titular. El símbolo original se conservó como información contextual. Quedaron registrados ordinal, fecha, titular, candidatas, expectativa, propuesta, evidencia, semilla y huella del prompt en output/runs/T080-muestra-real/resultado.json.
- Resultado comprobado en el JSON: 9 de 12 coincidieron. En las filas 3708 y 6703, el modelo eligió una empresa en un titular colectivo. En la 5468 eligió Microsoft en vez de Applied Optoelectronics. Clasificación diagnóstica de la IA en muestra dirigida, sin adjudicación humana. Pendientes el catálogo histórico, el recorrido íntegro y la validación de carga a DuckDB.
- Se actualizaron maestro y especificaciones 0.1.60 con huella de sección 15 recalculada. Sin cambios en el modelo ni en el código.

## T081 - Línea base de desambiguación sobre 1.000 titulares reales

- Fecha: 15 de noviembre de 2026. Petición literal: «Podemos usar una muestra de 1000 noticias para establecer despues una linea base de aciertos. luego lo compruebas tu y sacamos la estadistica».
- Diseño: muestra dirigida de titulares únicos de FNSPID con varias candidatas. Cuatro estratos lingüísticos: atribución de analista, coparticipación, listado colectivo y contraste. Conservar ausencias reales y complementar con tickers enmascarados. La expectativa inicial procede de reglas de selección, con comprobación manual de una submuestra. El ticker original se conserva para trazabilidad y no se usa como etiqueta.
- Ejecución en curso. Se consultaron AGENTS, Git, diario y maestro. Se verificó el dispositivo Vulkan de la RTX 5070 Ti con llama.cpp b12416. El primer recorrido estricto leyó 13.057.514 registros y encontró 305 candidatos únicos con ticker vacío antes de los filtros finales de calidad de la referencia.

- Selección completada: 302 titulares elegibles con hueco real después de los filtros y 698 con símbolo original oculto al modelo. El primer intento de completar 250 por estrato no fue viable por escasez de coparticipación y listado. Se cubrieron las cuotas posibles y el resto se sorteó entre los candidatos sobrantes. No hubo duplicados por titular normalizado. Se conservaron ordinal, fecha, candidatas, expectativa, símbolo de origen si existía y semilla 42 en muestra.json. La referencia se deriva de los patrones lingüísticos. Se leyeron 64 ejemplos con semilla 8102 (ocho por cruce de estrato y estado del ticker) antes de consultar sus predicciones, con 64 coincidencias entre expectativa por lectura de Codex y por patrón. Se señaló un caso de nombres de mercados capturados por el repertorio de alias, cuya expectativa era abstenerse.
- Ejecución: Qwen3-1.7B Q8_0, llama.cpp b12416 Vulkan x64 en RTX 5070 Ti, 24 solicitudes paralelas, semilla 42, temperatura cero y prompt T079. Se completaron 1.000 consultas sin errores de transporte. Se guardaron predicciones por fila, huellas y parámetros. Las consultas tardaron 43,8 s en la prueba, excluido el arranque. No se cambió el código del proyecto.
- Resultado comprobado contra el CSV y JSON: 657/1.000 coincidencias, 187/302 sin ticker de origen, 470/698 con ticker oculto, 41/64 en la submuestra revisada. De 772 propuestas, 504 coincidieron con la empresa esperada. De 383 abstenciones esperadas, 153 se respetaron. Desglose de fallos: 230 asignaciones forzadas, 75 empresas omitidas y 38 empresas equivocadas. No se usó el ticker original como referencia semántica. La muestra es dirigida y la revisión de referencia no es una adjudicación independiente. Los resultados se limitan a esta línea base del desambiguador con candidatas proporcionadas.
- Artefactos en output/runs/T081-linea-base-1000/: muestra.json, revisión, predicciones, resultados.csv y estadistica.json, más metadatos de ejecución. Maestro y especificaciones 0.1.61 sincronizados. Verificadas cardinalidad, unicidad, suma de aciertos, asignaciones forzadas y coincidencia de las huellas de la muestra entre ejecución y selección de revisión.

## T082 - Estimación de derivación a Qwen con 1.000 titulares aleatorios

- Fecha: 15 de noviembre de 2026. Petición literal: «Eso es. Puedes hacerlo con una muestra de mil titulares».
- Codex, PowerShell, curl y Python. Leídos AGENTS, Git, maestro y diario. Se seleccionaron 1.000 ordinales uniformemente sin reemplazo del FNSPID y se extrajeron por lectura CSV estricta. Semilla 42. Sin filtro por ticker ni deduplicación de titulares. El ticker original se conserva en el artefacto y no entra en el filtro.
- Prototipo con dos diccionarios de nombres y cuatro reglas de papel: compañía y acción, sujeto compartido, fuente que califica a la empresa y protagonista frente a contraste. Con nombres T081 (88 alias): 62 a Qwen, 4 a reglas, 934 sin candidata. Con extensión SEC (14.344 alias): 163 a Qwen, 17 a reglas, 820 sin candidata. Intervalo Wilson del flujo ampliado: 14,1–18,7 % respecto a filas del CSV, condicionado al filtro. Los nombres de la SEC proceden de su lista de emisores, no de una reconstrucción histórica.
- Se inspeccionaron 42 titulares seleccionados por vía (20 sin candidata, 12 a Qwen, 10 a regla; semilla 8201). En nueve casos sin candidata se identificaron empresas o relaciones empresariales expresas ausentes del diccionario. Entre los derivados, «Opera» en contexto artístico fue una coincidencia accidental. En las reglas, «Citi Raises Estimates On Rowan» atribuiría el protagonismo a Citi aunque Citi es la fuente. Revisión exploratoria de Codex.
- Artefactos en output/runs/T082-derivacion-qwen/. Verificadas las 1.000 filas únicas por ordinal y las cifras de derivación. Maestro y especificaciones 0.1.62 sincronizados. No se ejecutó Qwen en esta intervención y no se cambió el código operativo.

## T083 - Política de mitigación y revisión de vínculos empresariales

- Fecha: 15 de noviembre de 2026. Petición literal: «registralo».
- Con Codex, PowerShell y Python se consultaron AGENTS, Git, maestro, diario, especificaciones y los resultados T081/T082. Quedó acordado usar Qwen para proponer la empresa en casos ambiguos, validar su papel antes de traducirla a ticker, y conservar los casos pendientes fuera del panel empresarial si se exige una sola protagonista. Se documentó el recuento de exclusiones por año y fuente.
- Pendiente evaluar los 163 titulares derivados en T082 con referencias fijadas previamente. Medir precisión de asignaciones aceptadas, cobertura utilizable y asignaciones forzadas. No hubo cambios de código, inferencia ni carga en DuckDB.
- Maestro 15.23 y JSON 0.1.63 actualizados. Validada la lectura del JSON y recalculada la huella SHA256 de la sección 15.

## T084 - Aciertos de Qwen en los 163 titulares derivados

- Fecha: 15 de noviembre de 2026. Petición literal: «de los 163 revisa cuantos acerto qwen».
- Se consultaron AGENTS, Git, maestro, diario, especificaciones y los resultados de T082. Codex fijó por lectura directa 163 referencias antes de inferir. La lista de candidatas se reconstruyó a partir de T082. Se usó el prompt y validación del backend, con Qwen3-1.7B Q8_0, llama.cpp b12416 Vulkan y RTX 5070 Ti, semilla 42. El ticker original no se usó como referencia ni se envió al modelo.
- Resultado: 104/163 coincidencias, de las que 73 fueron asignaciones y 31 abstenciones. De 120 propuestas, 47 fueron incorrectas: 21 donde no había protagonista única y 26 donde faltaba la candidata correcta. Cuando la protagonista estaba disponible (85), acertó 73 y dejó 12 pendientes.
- Artefactos: output/runs/T084-validacion-qwen-163/referencia.json, resultados.json y estadistica.json. Comprobadas cardinalidad, unicidad por ordinal, suma de aciertos y huella de la referencia. Maestro y especificaciones 0.1.64 sincronizados. Evaluación diagnóstica de Codex, sin adjudicación humana. Sin cambios de código.

## T085 - Consolidación del tratamiento de titulares antes de DuckDB

- Fecha: 15 de noviembre de 2026. Petición literal: «Genial, ¿puedes registrar todas estas decisiones sobre el manejo de datos en el documento maestro y en el diario de IA».
- Con Codex, PowerShell y Python se consultaron AGENTS, Git, maestro, especificaciones y las entradas T081–T084. Se consolidó en la sección 15.23 la política acordada: conservar el titular y su procedencia, resolver el papel de la empresa con independencia del ticker, usar un solo Qwen local como mitigación global para casos dudosos, revisar sus propuestas y traducir la identidad validada a ticker mediante catálogo histórico.
- Se documentó la conservación en DuckDB de noticias con vínculo pendiente, su exclusión del panel que exige una empresa única y el desglose de exclusiones por año y fuente. Se integraron los resultados diagnósticos T081, T082 y T084 y sus límites.
- Estado verificado en el código: la opción disponible pertenece a ticker ausente y la salida es una propuesta de Impacto. Pendientes la extensión a titulares con ticker, el catálogo histórico operativo y la aplicación a DuckDB. Intervención documental. Especificaciones 0.1.65, JSON y huella SHA256 de la sección 15 comprobados.

## T086 - Revisión del proyecto según prácticas de análisis de datos

- Fecha: 15 de noviembre de 2026. Petición literal: «Analiza otra vez el proyecto siguiendo las mejores prácticas en análisis de datos».
- Revisión de solo lectura con Codex y PowerShell/Python. Consultados AGENTS, Git, maestro, diario y especificaciones, el backend de propuestas y confirmación, y los artefactos T075, T082 y T084. T075 conserva estado running y no lista salidas. No se encontró catálogo operativo en datos/catalogo_empresas.json ni bases DuckDB bajo output/.
- Hallazgos: el software limita la mitigación a TICKER_MISSING aunque la política vigente exige evaluar el papel con independencia del ticker. Confirmar el plan vuelve a simular y puede repetir inferencia. T082 registra 820/1.000 sin candidata con su repertorio ampliado. En T084 fueron correctas 73/120 propuestas y hubo 47 asignaciones cuando procedía abstenerse. Estas cifras no validan cobertura histórica ni aceptación automática. El resumen inicial del maestro aún está encabezado por T074 y debe leerse junto con las notas posteriores.
- Recomendaciones presentadas, pendientes de aceptación e implementación: fijar universo y periodo, cerrar identidad y disponibilidad temporal, publicar una revisión pequeña en DuckDB con trazabilidad y exclusiones, y validar con evaluadores independientes antes de ampliar volumen. Controlar republicaciones, sesgo por cobertura y supervivencia, y dependencia de horizontes solapados. No se cambió código ni especificación, ni se ejecutaron auditorías, inferencia o pruebas.

## T087 - Alineación de auditoría y política empresarial

- Fecha: 15 de noviembre de 2026. Petición literal: «arregla todos los errores primero, codigo y politica han de coincidir». Restricción posterior: «No hagas ningún tipo de publicación piloto.»
- Con Codex, PowerShell y Python se revisaron AGENTS, Git, maestro, especificaciones, T085, T086 y el código. Se añadió la incidencia transversal COMPANY_ROLE_UNVERIFIED a auditorías nuevas, se movió allí Qwen, se conservaron los borradores antiguos y se exigió reauditar para la acción antigua. Se independizó la propuesta de entidad de la resolución de fecha y cotización. Se retiraron raises/cuts de la regla directa por el contraejemplo Citi/Rowan.
- Confirmar plan verifica el artefacto conservado, el borrador y las huellas sin volver a simular. El plan referencia los artefactos verificados y no supone aprobación de los vínculos por fila.
- Antes de recibir la restricción terminó una prueba con una base DuckDB temporal de tres filas sintéticas eliminada automáticamente. Se retiraron el comando, la función de publicación y la dependencia añadida en ese intento. No se publicó una base del proyecto.
- Comprobación final sin publicación: CSV sintético con tres filas, con y sin ticker, una consulta Qwen simulada, confirmación sin nueva simulación y rechazo al alterar la propuesta. Frontend compila. Maestro y especificaciones 0.1.66 sincronizados. Pendientes catálogo histórico operativo y finalización de la auditoría completa. Se conserva el manifiesto inconcluso T075 como evidencia histórica.

## T088 - Auditoría integral de FNSPID con el pipeline vigente

- Fecha: 15 de noviembre de 2026. Petición literal: «Vale, vamos a hacer la auditoría usando el primer dataset. Vamos a comprobar que funciona el pipeline de extremo a extremo.»
- Se consultaron AGENTS, Git, maestro, diario, especificaciones, la ejecución T075 y la CLI vigente. Auditoría UTF-8, separador coma, mapeo FNSPID confirmado, fecha con zona explícita y semilla 42. Sin ventanas de cobertura ni umbrales de extremos declarados. El alcance es la auditoría, previa a DuckDB.
- Comprobación previa con los primeros 5.000 registros reales y huella del original consignada: 5.000 delimitados e interpretados, 0 rechazados y 20.227 incidencias. Se comprobó que el informe marca alcance muestral y que produjo índice, informe, muestras y desgloses.
- Ejecución completa iniciada en output/runs/T088-fnspid-completo/ con el mismo mapeo y semilla. Finalizada con código 0 y estado succeeded.

- Resultado completo: 13.057.514 delimitados e interpretados, 0 rechazados, 15.421 copias exactas, 3.557.586 candidatas por repetición del titular y 4.455.866 medianoches ambiguas. Se registraron 45.954.777 incidencias solapadas, incluida la revisión empresarial de todo titular presente. Los intervalos observados de cobertura son provisionales. Sin catálogo histórico, Qwen ni DuckDB en esta intervención.
- Pasó la suite interna auditoria. Se reabrió el manifiesto, se verificó el cuadre y el SHA256 de los cinco productos. Se sincronizaron maestro y especificaciones 0.1.67. La pasada completa duró 2 h 17 min 25 s según el manifiesto. Sin cambios de código. Pendiente revisar la calidad y cerrar el plan de tratamiento.
- Verificación final adicional: la consulta paginada de COMPANY_ROLE_UNVERIFIED coincide con el recuento del informe. La suma de registros de desgloses.csv coincide con las 13.057.514 filas interpretadas.
- Ampliación documental solicitada al cierre: «registra todo en documentacion». Contrastados maestro, diario, especificaciones, manifiesto e informe. Se incorporó el inventario de los cinco productos, su validación, la distinción entre filas e incidencias y los límites para cobertura, fuente e identidad. Se dejó explícito que Yahoo se auditará por separado y que el siguiente paso es revisar incidencias y confirmar el plan. Especificaciones 0.1.68 y huella de la sección 15 verificadas. Sin nueva ejecución ni cambios de código.

## T089 - Diagnóstico de lentitud en Impacto

- Fecha: 15 de noviembre de 2026. Petición literal: «se ha quedado congelada».
- Con Codex, PowerShell y Python se consultaron Git, AGENTS, maestro, diario, especificaciones, configuración del borrador T088 y el backend. El borrador conserva cuatro decisiones. Se localizó repetición de consultas de incidencias en Impacto y ausencia de avance periódico durante las consultas largas.
- Backend materializa el efecto por fila en SQLite temporal, lo reutiliza y muestra tiempo transcurrido por etapa. Se salta el recuento de rechazos si el informe declara cero. Una prueba sintética con tres filas y dos reglas devolvió tres interpretadas, una consolidada y dos conservadas. No se midió la simulación completa con el índice de FNSPID. Maestro y especificaciones 0.1.69 sincronizados.

## T090 - Etiqueta de la opción de duplicados exactos

- Fecha: 15 de noviembre de 2026. Petición literal: «pon borrar duplicados que es mas sencillo».
- Con Codex y Python se consultaron AGENTS, Git, maestro, diario y especificaciones. En frontend.py se cambió la etiqueta de deduplicate_exact a «Borrar duplicados». Se mantiene el significado de exclusión de copias adicionales de la muestra analítica. Maestro y especificaciones 0.1.70 sincronizados y huella verificada.

## T091 - Barra de auditoría y registro de operaciones

- Fecha: 15 de noviembre de 2026. Peticiones literales: «podemos poner una barra de progreso para la auditoria?» y «seria estupendo en vez de los datos en crudo un log con las operaciones que se hacen».
- Con Codex, PowerShell y Python se consultaron Git, AGENTS, diario, maestro, especificaciones y ambos módulos. El backend comunica bytes aproximados y etapas de auditoría. El frontend muestra avance durante lectura y animación en etapas sin porcentaje. Archivo muestra un registro de operaciones y un resumen de inspección.
- Compilación de ambos módulos, JSON y huella de la sección 15 comprobados. Especificaciones 0.1.71. Sin nueva auditoría completa ni comprobación visual de la ventana.

## T092 - Alcance de revisión y derivación a Qwen

- Fecha: 16 de noviembre de 2026. Petición literal: «A ver, el problema es que si en el titular se menciona una sola empresa, la noticia va de esa empresa. Entonces sí se puede deducir el sentimiento para esa empresa. No hay nada que desambiguar. El problema es cuando se mencionan más empresas, que entonces hay que leer el contexto, contexto, contexto, para saber si esa empresa es a la que hay que atribuirle el sentimiento o no. Pero no entiendo por qué marca el 100%. Creo que eso es un error. Insisto.»
- Con Codex, PowerShell y Python se consultaron AGENTS, Git, maestro, diario, especificaciones y el enrutamiento. Se separó el alcance de revisión del recuento de candidatas. Una candidata se propone directamente y Qwen queda reservado para varias. Está presente llama.cpp con los pesos Qwen y falta el catálogo operativo.
- Compilación y huella documental comprobadas. Especificaciones 0.1.72. No se recalcularon los resultados completos.

## T093 - Catálogo operativo y detección de varias empresas

- Fecha: 16 de noviembre de 2026. Petición literal: «Arregla todo para que el diccionario pueda reconocer las empresas, a qué se refieren, pueda sacar el ticker y también que en el caso de que el titular pues aparezca una sola empresa, pues esa noticia se refiera a esa empresa. No hay nada que desambiguar. El problema es cuando aparezcan dos o más empresas. Eso tiene que detectarlo el motor con el diccionario. Entonces implementalo ya.»
- Se consultaron Git, AGENTS, maestro, diario, especificaciones y la instantánea SEC de T082. Se creó datos/catalogo_empresas.json con 7.965 entidades, 13.329 alias y tres cotizaciones de 2020 referidas a formularios SEC. SHA256 08f5495eccf77430753a696c975f21f0f6bd5b9304c85b634f142cc760870ba1. El motor prioriza el nombre más largo y distingue símbolo SEC de cotización histórica. Impacto muestra símbolos SEC de referencia para los ejemplos sin ticker histórico.
- Comprobación con cinco titulares sintéticos y Qwen real local: 1 sin candidata, 3 con una y 1 con varias, con una sola consulta al modelo. Apple resolvió AAPL, Google mantuvo ticker histórico pendiente y Apple Hospitality REIT se identificó independientemente. La primera comprobación tenía una expectativa incompleta de símbolos de Alphabet. Se corrigió la comprobación a partir del inventario SEC y pasó. Compilación y huella documental verificadas. Especificaciones 0.1.73. Pendiente ampliar la cobertura histórica y medirla en FNSPID. Sin auditoría completa nueva ni DuckDB.

## T094 - Ampliación de la cobertura histórica de símbolos

- Fecha: 16 de noviembre de 2026. Petición literal: «La identificación de las empresas tiene que ser automática. Y la cobertura histórica de los tickers debería ser total. Haz lo que tengas que hacer para que se identifiquen los, las empresas con sus tickers».
- Se consultaron AGENTS, Git, maestro, diario, catálogo, SEC, Nasdaq y fuentes de históricos. Se descargó el historial público lawcal/sp500-components-history a datos/catalogo_sp500_hist.csv. Se incorporaron 1.006 intervalos de 899 emisores, además de las tres entradas previas. Se conservaron procedencia y huellas. El historial de pertenencia no documenta periodos fuera del índice. Se documentó el cambio FB a META con Nasdaq y SEC. SHA256 del catálogo: 6e3b670c6d10a0dbf9b20eb6eff3643e63cd50fc476a67255fdddfa535454ab2.
- Backend resuelve automáticamente un símbolo fechado único, acepta símbolo explícito para distinguir clases vigentes del mismo emisor y tolera mercado desconocido sin inventarlo. Se verificaron ambas fechas límite de FB/META, clase explícita de Alphabet, abstención con clases sin aclarar, Monsanto y Apple.
- Aplicado a la muestra de 1.000 filas T082 sin inferencia ni ticker original: 874 sin candidata, 104 con una y 22 con varias; 64 con ticker histórico resuelto directamente. No se ha medido cobertura total ni exactitud de los 64. Falta incorporar una fuente de referencia histórica más amplia que incluya emisores pequeños y bajas fuera del S&P 500. Especificaciones 0.1.74 y huella verificadas. Sin publicación ni nueva auditoría completa.

## T095 - Mitigación global de empresa y ticker

- Fecha: 16 de noviembre de 2026. Petición literal: «no, implementalo como mitigacion».
- Con Codex y Python se consultaron Git, AGENTS, maestro, diario, especificaciones y la conexión entre Decisiones e Impacto. Se hizo explícito el nombre de la opción en frontend.py y su alcance en backend.py; conserva la clave interna para los borradores. El motor existente es el que ejecuta la mitigación. Ambos módulos compilan, JSON y huella comprobados. Especificaciones 0.1.75. No se ejecutó el flujo completo en esta intervención.

## T096 - Ejecución de la normalización desde Impacto

- Fecha: 16 de noviembre de 2026. Petición literal: «tiene que existir tambien un boton para ejecutar la normalizacion de datos antes de duckdb y que se ejecuten las decisiones tomadas despues de valorar el impacto».
- Con Codex, PowerShell y Python se consultaron AGENTS, Git, maestro, diario, especificaciones y código de simulación y confirmación. Se añadió el botón en frontend.py y su operación en backend.py, con comprobación del borrador vigente, exclusiones de copias exactas, marcas, limpieza HTML, exclusiones por alcance y conservación de decisiones pendientes. No ejecuta DuckDB.
- Prueba temporal con tres filas sintéticas: dos filas normalizadas, una copia separada con representante, limpieza HTML, marca de cuerpo ausente, original conservado y rechazo de un impacto obsoleto. Frontend compilado. Especificaciones 0.1.76 y huella verificadas. No se ejecutó la normalización del original completo ni se comprobó la ventana visualmente.

## T097 - Revisión integral del proyecto

- Fecha: 16 de noviembre de 2026. Herramienta: OpenCode (LongCat 2.5 Free), con PowerShell y Python 3.11.9 local.
- Petición literal: «puedes revisar el proyecto».
- Información utilizada: AGENTS.md, DOCUMENTO_MAESTRO.md, DIARIO_IA.md, ESPECIFICACIONES_TECNICAS.json, software/backend.py, software/frontend.py, `datos/procedencia.json`, `datos/catalogo_empresas.json`, manifiestos y productos de `output/runs/`, y el estado de Git.
- Acciones de solo lectura: estado de Git y diff; compilación de ambos módulos con `py_compile`; ejecución de las suites internas `contratos`, `auditoria`, `fuente` e `integracion`; reproducción de la huella SHA256 de la sección 15; hashes de los ocho CSV y del catálogo; verificación de los productos ligeros de T088 y de la ejecución `ff71642ad1af493c9cc7821301de684a`; inspección de manifiestos; lectura dirigida del backend (adquisición, publicación, mitigación, simulación, confirmación y normalización) y del frontend (ciclo de llama.cpp y botón de normalización). No se modificó código ni datos; únicamente se añade esta entrada.
- Comprobaciones ejecutadas:
  - Git: último commit `557d880` (T040, 14 de noviembre de 2026); siete archivos modificados y `.agents/` sin versionar. El trabajo T041–T097 está sin commitear: 2.142 inserciones en código y 893 en documentación. `git diff --check` sin errores.
  - `py_compile` correcto en `backend.py` y `frontend.py`. Suites: `contratos` OK; `auditoria` OK; `fuente` FALLA de forma determinista; `integracion` es un placeholder documentado como tarea P12.
  - La huella de la sección 15 del maestro coincide con el JSON (`a5e34e2f…`), reproducida con la convención vigente desde T006 (del encabezado `## 15` hasta el final del archivo, que incluye «Biblioteca local de artículos»).
  - Los ocho CSV de `datos/` y el catálogo coinciden con las huellas registradas en `procedencia.json` y T094.
  - Los cuatro productos ligeros (`informe_auditoria.json`, `muestra_aleatoria.csv`, `muestra_incidencias.csv`, `desgloses.csv`) de T088 y de `ff71642…` coinciden con `publicacion.json`; los `audit.sqlite` no se hashearon por tamaño.
- Hallazgos:
  1. Riesgo de pérdida: todo el trabajo desde T040 sigue sin commitear.
  2. La suite `fuente` está rota por aislamiento del propio test: las fases anteriores publican el mismo `fixture.csv` en el mismo `data_dir` derivado y la aserción espera que el productor sea uno de los dos ejecución concurrentes. Reproducido con un escenario sintético equivalente: el productor devuelto es el de la primera descarga. Es un defecto del test, no necesariamente del producto.
  3. Existe una ejecución completa adicional `ff71642ad1af493c9cc7821301de684a` (16 de noviembre de 2026, 07:19–08:59 UTC, Python 3.14.7) sin entrada en el diario ni referencia en los documentos. Duplica T088 con los mismos recuentos (13.057.514 filas, 45.954.777 incidencias) y los mismos productos salvo `audit_id`. `output/runs/` ocupa unos 107,2 GB, con T088 (~34,8 GB), `ff71642…` (~35,9 GB) y T075 incompleto (~29,2 GB).
  4. Documentación rezagada respecto al diario: AGENTS se queda en T088/T074; el maestro abre con «Resumen vigente (T088)» y su encabezado dice «investigación empírica no iniciada»; el JSON registra T096 pero con fecha 2026-11-15; no hay entradas M051 en adelante; el texto de T092 afirma que falta el catálogo que T093 ya creó (historial acumulativo, pero contradictorio si se lee como vigente).
  5. Los manifiestos consignan `git_commit` y `git_dirty` nulos. T088 se ejecutó con Python 3.11.9, aunque el proyecto fija 3.14.7; el entorno local tiene uv 0.11.32 y no 0.13.7 como se decidió en T010.
  6. La arquitectura de dos archivos se respeta; el backend usa solo la biblioteca estándar y el frontend declara `customtkinter==5.2.2`; no se encontraron rutas absolutas del equipo ni secretos en el código.
  7. Sigue pendiente del estudio: el borrador de T088 tiene cuatro decisiones guardadas pero sin confirmar ni simular (`impact_ref` nulo); no hay DuckDB, modelos de sentimiento, validación humana ni análisis; Yahoo sigue sin auditar y el catálogo histórico es limitado.
  8. `.agents/` (67 archivos, ~2,2 MB) está sin versionar y sin regla en `.gitignore`; conviene decidir si se conserva local o se ignora.
- Limitaciones: no se abrió la GUI; no se hashearon los `audit.sqlite` (~35–38 GB cada uno); no se ejecutó Qwen; no se corrió la normalización sobre el original completo; no se auditó Yahoo.
- Pendiente de decisión del usuario: corregir la suite `fuente`, limpiar o conservar las ejecuciones duplicadas e incompletas, commitear el trabajo acumulado y actualizar AGENTS/maestro/JSON para T089–T097.

## T098 - Correcciones de la revisión integral

- Fecha: 16 de noviembre de 2026. Herramienta: OpenCode (LongCat 2.5 Free), con PowerShell y Python 3.11.9 local.
- Petición literal: «arregla todo».
- Referencias: T097 y sus hallazgos; maestro 15.16, 15.23 y 15.24; suites internas de `backend.py`.
- Trabajo ejecutado:
  - Suite `fuente` corregida en `backend.py`: el test de descargas concurrentes y la fase de recuperación del manifiesto del productor usan ahora destinos de ejecución anidados que aíslan el `data_dir` derivado de la publicación plana; sin ese aislamiento, las publicaciones previas de la propia suite hacían imposible la aserción del productor. La comprobación del manifiesto simulado admite escrituras sin campo `status` (`value.get`). Se trataba de dos fallos del test enmascarados, no de un defecto del producto.
  - `git_state()` en `backend.py`: los manifiestos de diagnóstico y de etapas de datos consignan `git_commit` y `git_dirty` reales; sin Git disponible permanecen nulos.
  - `.gitignore`: `.agents/` excluido de Git como copia local de herramientas de agentes.
  - Registro documental de la reauditoría redundante `ff71642ad1af493c9cc7821301de684a` (mismos recuentos y productos que T088 salvo `audit_id`).
  - AGENTS.md: bloque de actualización T098 al frente del estado actual.
  - Maestro: apertura y resumen vigente a T098 con filas nuevas de ejecuciones, verificación interna y manifiestos; estado vigente en la sección 12; introducción de la sección 15 actualizada; nota T098 en 15.23; entrada M051 en el control de cambios.
  - Especificaciones 0.1.77: metadatos (versión, fecha 2026-11-16, registro T098, estado), historial, introducción de la sección 15 y bloque 15.23 sincronizados con el maestro; huella SHA256 de la sección 15 recalculada y verificada.
  - Registro en el diario de esta entrada y del commit acumulado T041–T098.
- Validación ejecutada: `py_compile` correcto en `backend.py` y `frontend.py`; suites internas `contratos`, `fuente` y `auditoria` superadas; JSON estricto sin claves duplicadas ni constantes no estándar; huella de la sección 15 coincidente (`b59e4aaf…`); introducción y bloque 15.23 del JSON idénticos al maestro; `git diff --check` sin errores.
- Archivos: `software/backend.py`, `.gitignore`, `AGENTS.md`, `DOCUMENTO_MAESTRO.md`, `ESPECIFICACIONES_TECNICAS.json` y este diario.
- Resultado posterior con confirmación expresa del usuario: se eliminaron `output/runs/ff71642ad1af493c9cc7821301de684a` y `output/runs/T075-fnspid-completo`; `output/runs/` pasó de ~107 GB a ~37 GB. Se conservan T088, la verificación de 5.000 y los pilotos T080–T084. Documentación (AGENTS, maestro y JSON 0.1.77 con nueva huella) actualizada y commiteada.
- Pendiente: la suite `integracion` sigue siendo la tarea P12; y continúan pendientes del estudio la confirmación del borrador de T088, DuckDB, modelos de sentimiento, validación humana y análisis.

## T099 - Revisión con superrevisión y correcciones

- Fecha: 16 de noviembre de 2026. Herramienta: OpenCode (LongCat 2.5 Free) con PowerShell, Python 3.11.9 y ruff vía uvx.
- Petición literal: «puedes revisar con @superrevision».
- Método: revisión en tres pasadas con las seis lentes (arquitectura, calidad, corrección, tests, DevOps y documentación) sobre `backend.py` y `frontend.py`, con lectura completa del backend y dirigida del frontend, suites internas, ruff y reprodución de fallos.
- Hallazgos y resolución:
  - REV-1-001 🔴 Tests: el pipeline de tratamientos (borrador → simular → confirmar → normalizar → propuestas de empresa) carecía de cobertura automatizada; solo existían comprobaciones ad hoc (T087, T096). Corregido con la nueva suite interna `tratamientos` en `verificar_sistema`: auditado sintético de cuatro filas, borrador con mitigación de empresa y deduplicación, catálogo y Qwen3 simulados, una sola consulta al modelo ante varias candidatas, recuentos de impacto y propuestas, rechazo de un impacto manipulado, plan confirmado con huella de propuestas, informe de normalización con recuentos exactos, `company_id`/`ticker_inferred` por fila, pendientes por fila y copia exacta con representante en `exclusiones_analiticas.jsonl`.
  - REV-1-002 🔴 Corrección: un cursor de sqlite3 iterado parcialmente retiene el bloqueo del fichero en Windows incluso tras `Connection.close()` (reproducido con un caso mínimo). Una interrupción a mitad de `preview_company_assignments`, `normalizar_auditoria` o `export_audit_samples` dejaba el directorio temporal sin borrar y enmascara el error original. Corregido cerrando expresamente el cursor en los tres recorridos; la suite verifica implícitamente la limpieza al terminar sin residuos.
  - REV-2-001 ⚠ Tests: el fixture de catálogo debe entregar los alias ordenados por longitud, como exige el contrato de `load_company_catalog`; el primer fixture no los ordenaba y producía falsas multicandidatas. Corregido dentro de REV-1-001.
  - REV-2-002 ⚠ Calidad: `except Exception` en el worker del frontend (BLE001) registra y muestra el error al usuario; justificado como frontera de interfaz.
  - REV-2-003 🟢 Corrección: B023 sobre la lambda de `parse_calendar_value` se evalúa dentro de la misma iteración; sin defecto real.
  - REV-2-004 🟢 Arquitectura: funciones de pipeline con más de 50 líneas (`index_audit`, `simular_impacto`, `normalizar_auditoria`), justificadas por la arquitectura de dos archivos (T011).
  - REV-2-005 🟢 DevOps: sin CI ni pytest; la verificación interna por suites y los manifiestos con estado Git (T098) cubren la trazabilidad local.
  - REV-2-006 🟢 Corrección: la caché de verificación del índice por (ruta, huella, mtime/tamaño) no protege ante falsificación deliberada; ya documentado en 15.18.
- Validación ejecutada: `py_compile` correcto; suites internas `contratos`, `fuente`, `auditoria` y `tratamientos` superadas; ruff (selectores de errores reales E9/F63/F7/F82/F401/F811) sin hallazgos; `git diff --check` sin errores; sin directorios temporales residuales tras las suites.
- Archivos: `software/backend.py`, `DOCUMENTO_MAESTRO.md`, `ESPECIFICACIONES_TECNICAS.json`, `AGENTS.md` y este diario.
- Pendiente: la suite `integracion` (P12) y las pendientes del estudio (confirmación del borrador de T088, DuckDB, modelos, validación humana, análisis). La cobertura cuantitativa no se mide por la ausencia deliberada de pytest (arquitectura de dos archivos).

## T100 - Carga inicial a DuckDB (P06)

- Fecha: 16 de noviembre de 2026. Herramienta: OpenCode (LongCat 2.5 Free), con PowerShell, Python 3.11.9, uv (CPython 3.14.7) y ruff vía uvx.
- Peticiones literales: «para hacer la carga a duck db deberiamos implementar duck db no?» y «despues hacemos el test con duckdb implementado». Decisión aceptada en la misma conversación: implementar P06 ahora conforme a 15.20, validado con base sintética temporal, con la carga real de T088 condicionada a confirmar el plan.
- Comprobación previa: rueda de `duckdb 2.0.0` para CPython 3.14.7 verificada con `uv run`; `pytz 2026.6` necesaria para materializar `TIMESTAMPTZ` en Python; tipos JSON, TIMESTAMPTZ y DATE comprobados en memoria.
- Implementación en `backend.py`:
  - `cargar_datos_validados(manifest, normalizacion_dir, ctx, work_root=None)` y CLI `cargar <manifest> <normalizacion>`; la operación es la etapa `cargar/revision` de `run_data_stage` (manifiesto de ejecución con estado Git).
  - `_verificar_carga`: auditoría completa abierta con huellas, plan confirmado cotejado contra borrador, informe e índice, huellas de `datos_normalizados.jsonl`, `exclusiones_analiticas.jsonl`, informe de normalización y archivo de propuestas.
  - Escritor único: `output/publicacion.sqlite` con `BEGIN IMMEDIATE` de timeout cero durante toda la operación; un competidor recibe `E_DATABASE_LOCKED` y la conexión se cierra en el camino de error.
  - Revisión inmutable: construcción en staging con transacciones por lote, `CHECKPOINT`, traslado a `output/bases/<revision_id>/datos.duckdb` con `revision_manifest.json` (huellas de entrada y salida), registro y puntero activo en la misma transacción SQLite; el commit es el único punto de activación; ante cualquier fallo se hace ROLLBACK y no se altera el puntero.
  - Esquema v1 completo de 15.20 (incluidas las tablas futuras vacías). Carga inicial: `dataset_revision`, `source_rows` (campos originales del índice y rol analítico o `provenance_only`), `news` (título original, copia limpia, `published_date` del día observado y `time_precision` con la causa temporal), `news_provenance`, `row_dispositions` (solo exclusiones y pendientes; ausencia equivale a conservada), `companies` y `assignments`.
  - `news_id` = `sha256_revision_representante_v1` sobre revisión y fila representante; las copias exactas comparten la noticia del representante. `assignments` añade `ticker_inferred` junto a `ticker_observed` (decisión T076). Estados provisionales documentados: `catalog_rule` aceptado (`accepted`/`catalog_verified`) y propuestas de Qwen o sin ticker (`pending_review`/`pending`), sin vínculo a precios, pendientes de la decisión de identidad.
  - Dependencias inline `duckdb==2.0.0` y `pytz==2026.6` en los encabezados de `backend.py` y `frontend.py` (requisito T017); el resto del backend sigue importando solo la biblioteca estándar (import perezoso).
- Suite interna `duckdb`: flujo sintético completo (auditado → simulación con catálogo y Qwen falsos → confirmación → normalización), carga correcta con huellas y puntero, recuentos por tabla (4/3/4/2/2), rol de copia con representante, fecha y precisión temporal, asignaciones aceptada y pendiente, empresas registradas, rechazo de datos manipulados sin alterar el puntero, segunda revisión con puntero actualizado e inmutabilidad de la primera, bloqueo con segundo escritor y cancelación sin nuevas revisiones.
- Hallazgos corregidos durante la prueba: `news_id` derivaba del ordinal en copias (procedencia sin noticia); asignaciones duplicadas del mismo grupo exacto violaban la PK; las validaciones de huérfanos se ejecutaban antes del volcado de `companies`; conexión sin cerrar en el camino de `E_DATABASE_LOCKED`. Todos verificados por la propia suite.
- Validación ejecutada: `py_compile` correcto; suites `contratos`, `fuente`, `auditoria`, `tratamientos` (Python local) y `duckdb` (uv, CPython 3.14.7, duckdb 2.0.0) superadas; ruff con selectores de errores reales sin hallazgos; JSON estricto, bloques 15.20 e introducción idénticos al maestro y huella de sección 15 recalculada y verificada.
- Archivos: `software/backend.py`, `software/frontend.py`, `DOCUMENTO_MAESTRO.md`, `ESPECIFICACIONES_TECNICAS.json`, `AGENTS.md` y este diario.
- Pendiente: conexión de la carga al frontend (P06 parcial), la suite `integracion` (P12), simular/confirmar el plan de T088 para la carga real, y las etapas P07–P12 del estudio.

## T101 - Revisión y correcciones de la carga inicial a DuckDB

- Fecha: 16 de noviembre de 2026. Petición literal: «revisa los nuevos cambios, arregla los bugs que encuentres y commit».
- Se consultaron AGENTS, Git, maestro, diario y especificaciones. La revisión partió de T100, commit 3e722c2, con árbol limpio. Con Codex, PowerShell, Python y uv se revisaron normalización, confirmación y carga inicial.
- Corregido en backend.py: respetar la acción de duplicados del plan, admitir cero empresas, conservar el alcance de revisiones analíticas, distinguir fechas inválidas o desconocidas, verificar la huella del impacto e integridad de los ficheros, rechazar diferencias de longitud y limpiar una revisión movida si su registro falla. Solo se clasifica como bloqueo SQLite la contención real.
- Ampliada la suite existente duckdb con rechazo de impacto alterado y carga sin empresas con duplicados pendientes de revisión. Pasaron tratamientos, duckdb y compilación de ambos módulos. Especificaciones 0.1.80 sincronizadas y huella verificada. No se cargaron datos reales.

## T102 - Revisión del recorrido de auditoría, interfaz y carga

- Fecha: 16 de noviembre de 2026. Petición literal: «A trata de revisar exhaustivamente el código. Quiero que todo funcione bien».
- Se consultaron AGENTS, Git, maestro, diario, especificaciones y el código de ambos módulos, desde selección e inspección hasta auditoría, impacto, normalización y carga. En frontend.py se eliminó el estado de la auditoría anterior al seleccionar un CSV y se añadió el identificador de ejecución a Decisiones.
- En backend.py se admite auditar un CSV con titular y sin columna de ticker. La carga retiene en revisión los vínculos sin ticker histórico. Los vínculos analíticos se toman de la fila representante al consolidar, y se elimina la tabla en memoria de asignaciones vistas. Los errores del motor y estructuras ausentes o inválidas en la normalización se devuelven como fallos del manifiesto.
- Validación con Codex, PowerShell, Python, Ruff y uv: pasaron las suites contratos, fuente, auditoria, tratamientos y duckdb. Una ventana Tk automatizada y oculta abrió la auditoría sintética de un CSV sin ticker y comprobó el reinicio de estado al seleccionar otro CSV. Se verificó que un ticker histórico ausente queda pending_review y que un error DuckDB inyectado termina la ejecución como failed. Compilación de ambos módulos, diff y huella documental comprobados. Especificaciones 0.1.81.
- Pruebas temporales y sintéticas. La carga real de FNSPID, el botón de carga en el frontend y la suite integracion siguen pendientes.

## T103 - Consulta e importación del catálogo de cotizaciones históricas

- Fecha: 16 de noviembre de 2026. Petición literal: «Quiero que la parte del diccionario sea exhaustiva y que cubra todas las empresas y que haga, digamos, la conversión a ticker. Otra cosa es la parte en la que entra Quen para desambiguar o para decidir a qué se refiere o a qué empresa se refiere. Pero por el nombre de la empresa deberían poder identificarse todos los tickers y deberían convertirse automáticamente también».
- Con Codex, Git, PowerShell y Python se consultaron AGENTS, maestro, diario, especificaciones, catálogo y fuentes de ampliación. Alpha Vantage LISTING_STATUS con demo devolvió un objeto vacío y la descarga SEC de prueba devolvió HTTP 403. No se incorporaron datos históricos nuevos.
- Se añadieron los comandos resolver-ticker e importar-cotizaciones a backend.py. La consulta exacta por alias usa el catálogo y la fecha, sin Qwen. La importación incorpora intervalos documentados y rechaza la colisión temporal de un ticker entre emisores con mercado coincidente o desconocido.
- Comprobaciones: FB y META a ambos lados de su cambio, dos clases de Alphabet sin forzar elección, alta sintética y resolución por alias, ausencia fuera de vigencia y rechazo de solapamiento. Ruff sin hallazgos con los selectores de errores. Maestro y especificaciones 0.1.82 sincronizados, huella verificada. Sigue pendiente obtener una fuente con cobertura histórica de todo el universo.

## T104 - Búsqueda web de fuentes de cotizaciones históricas

- Fecha: 16 de noviembre de 2026. Petición literal: «buscalo en la web».
- Con Codex, búsqueda web y PowerShell se consultaron AGENTS, Git, maestro, diario, especificaciones y documentación oficial de WRDS/CRSP, Alpha Vantage y Sharadar. CRSP es la primera opción para exportar historial estadounidense de nombres, símbolos, identificadores y vigencia con acceso institucional.
- Se consultaron tres URL públicas de Alpha Vantage. LISTING_STATUS sin fecha devolvió 14.530 filas (8.611 Stock). El ejemplo histórico oficial de bajas a 2014-07-10 devolvió 431 filas (425 Stock). La consulta de bajas a 2023-01-01 devolvió un objeto vacío. Recuentos de respuestas de demostración, no de cobertura de FNSPID.
- Queda por obtener una exportación completa de la fuente elegida y medir cobertura. Sin cambios de código, catálogo ni especificación.

## T105 - Comprobación de acceso a la exportación CRSP

- Fecha: 16 de noviembre de 2026. Petición literal: «descargalo para usarlo en el diccionario».
- Con Codex, búsqueda web y PowerShell se consultaron AGENTS, Git, maestro, diario, especificaciones, el producto oficial de WRDS y la guía universitaria de exportación. Una petición al área de datos de WRDS redirigió al formulario de inicio de sesión. No se localizó una exportación CRSP en el proyecto.
- Acceso institucional o exportación del usuario pendientes. No se descargaron datos CRSP ni se modificó el catálogo.

## T106 - Descargas gratuitas de referencia para el diccionario

- Fecha: 16 de noviembre de 2026. Petición literal: «no hay nada gratis que se pueda descargar directamente».
- Con Codex, búsqueda web y PowerShell se consultaron Git, AGENTS, maestro, diario y especificaciones. Se comprobó descarga directa del JSON público YLiu95/delisted-equity-data (HTTP 200, 1.267.579 bytes), con 514 registros de mercado US. Es una colección de bajas, con fecha de salida cuando se conoce, sin inicio de vigencia general.
- Se recuperaron los resultados de las demostraciones Alpha Vantage de T104 y se verificó HTTP 403 de la lista SEC de nombres, símbolos y mercados en esta sesión. No se incorporaron fuentes al catálogo ni se guardaron archivos del proveedor. Cobertura histórica total pendiente.

## T108 - Carpeta de pruebas y limpieza del repositorio

- Fecha: 16 de noviembre de 2026. Herramienta: OpenCode (LongCat 2.5 Free) con PowerShell.
- Petición literal: «crea una carpeta con las pruebas que se llame pruebas, mantengamos el repositorio lo mas limpio posible».
- Trabajo ejecutado:
  - Creada `<raiz>/pruebas/` y trasladado a ella el material de la prueba real T107: `pruebas/T101-muestra-real-duckdb/` (57,3 MB en 16 ficheros: muestra, auditoría, simulación, confirmación, normalización, base DuckDB, registro de publicaciones y registro de operaciones). La carpeta conserva el nombre `T101-muestra-real-duckdb`, creado antes de la renumeración a T107.
  - Copiados a `pruebas/scripts/` los tres guiones de prueba usados (extraer muestra, estimación de candidatas y controlador del flujo), tal como se ejecutaron; son registro histórico, no código del proyecto, y las rutas absolutas que registran corresponden a la ubicación de origen.
  - Añadida `pruebas/` a `.gitignore`: ni datos ni guiones entran en el repositorio, conforme a la petición de limpieza.
  - Corregido en 15.15 la ruta de la base publicada (`datos.duckdb`, como implementa T100) donde la tabla decía `estudio.duckdb`.
  - Las rutas absolutas registradas en manifiestos y en el registro de publicaciones describen la ubicación de origen; tras el traslado la identidad sigue siendo la huella, que no cambia. No se re-ejecutó nada.
- Validación ejecutada: traslado íntegro verificado por recuento de ficheros (16) y ausencia del origen; `.gitignore` actualizado; JSON estricto y huella de la sección 15 recalculada y verificada. Sin cambios de código; no se ejecutaron suites (nada de código modificado).
- Archivos: `.gitignore`, `DOCUMENTO_MAESTRO.md`, `ESPECIFICACIONES_TECNICAS.json`, este diario y el traslado de los materiales bajo `pruebas/`.
- Pendiente: conexión de la carga al frontend; simular/confirmar el plan de T088 y su normalización/carga reales; P07–P12 del estudio.

## T109 - Limpieza de pruebas, muestra 20000.csv y botón de carga a DuckDB

- Fecha: 16 de noviembre de 2026. Herramienta: OpenCode (LongCat 2.5 Free) con PowerShell, Python 3.11.9 y uv (CPython 3.14.7).
- Peticiones literales: «paralo todo, voy a hacerlo a traves del interface yo», «borra todas las pruebas anteriores, separa la muestra de 20000 en un archivo llamado 20000.csv en la carpeta del proyecto, agrega el boton para cargar a duckdb y comprueba la integracion.voy a hacer la prueba completa e2e».
- Detención: se abortó la cadena T109 de carga real en curso (simulación masiva sobre T088) a mitad de la etapa de simulación, matando el proceso; se eliminaron sus restos parciales (`T109-sim`, `T109-conf` y el registro). No tocó nada: la simulación es de solo lectura y no llegó a confirmar ni normalizar.
- Borrados, por petición expresa del usuario: la carpeta `pruebas/` completa (muestra, productos y guiones de T107), las cinco inspecciones y simulaciones nombradas por huella, el diagnóstico, la auditoría de la muestra T107 (`62da8466…`), la verificación de 5.000 de T088 y los pilotos T080, T081, T082 y T084. Se conservan `T088-fnspid-completo` (auditoría real), `56df4ab0…` (manifiesto de adquisición FNSPID) y `output/runs/.gitkeep`. Las cifras de los pilotos sobreviven como registros en el diario y el maestro.
- Muestra: copiada la muestra de T107 a `<raiz>/20000.csv` con huella verificada (`583107d5e920a3c805fb3b789bba476b334cfcf5b7f9c711bc2f098bcc4b195c`, idéntica) y excluida de Git.
- Frontend (`frontend.py`): botón «Cargar a DuckDB» en Impacto junto a «Ejecutar normalización». Estado `normalizacion_dir` fijado al terminar una normalización, limpiado al simular de nuevo o abrir otra auditoría; el botón queda habilitado solo entonces y llama a `backend.cargar_datos_validados` con el manifiesto de la auditoría y la carpeta `normalizacion/`, publicando en la raíz operativa por defecto; el resultado muestra identificador de revisión, recuentos y ruta de la base. Además, `known_records` reconoce `20000.csv` con alcance «Archivo completo» y precarga mapeo, formato de fecha y semilla de FNSPID al seleccionarla.
- Validación ejecutada: `py_compile` correcto; suites `contratos`, `fuente`, `auditoria`, `tratamientos` y `duckdb` superadas; ruff (selectores de errores reales) sin hallazgos; JSON estricto y huella de la sección 15 recalculada y verificada; `git diff --check` sin errores. La ventana del frontend se reinició con el nuevo botón. La prueba e2e completa la ejecuta el usuario desde la interfaz; esta intervención no la ejecutó.
- Archivos: `software/frontend.py`, `.gitignore`, `DOCUMENTO_MAESTRO.md`, `ESPECIFICACIONES_TECNICAS.json`, `AGENTS.md`, este diario y el borrado/traslado de artefactos bajo `output/runs/` y la raíz.
- Pendiente: la prueba e2e del usuario; simular/confirmar/normalizar/cargar el plan de T088 (el borrador sigue con cuatro decisiones); P07–P12 del estudio.

## T110 - Regla de medianoche y lectura de los resultados de impacto

- Fecha: 16 de noviembre de 2026. Herramienta: OpenCode (LongCat 2.5 Free). Intervención documental y de apoyo al usuario durante su prueba e2e en la interfaz.
- Peticiones literales: «que la hora sea medianoche significa que es el dia anterior no tiene sentido cuestionar eso y podrias explicarme despacio el resto de resultados de impacto».
- Decisión aceptada del usuario y registrada en la sección 6 del maestro: una hora 00:00:00 con zona reconocida significa fin de la jornada del día anterior; la noticia pertenece al día civil anterior y queda disponible al terminar esa jornada. No se reabre la interpretación. La opción de borrador que la materializa es `use_documented_day_end`; sin calendario D05, estas filas siguen pendientes de cruce temporal en la cadena actual, igual que con la decisión vigente (`keep_sentiment_pending_time`), por lo que repetir la simulación ahora no cambiaría los productos de esta etapa.
- Estado de la prueba e2e del usuario: la simulación de la auditoría de `20000.csv` (run `a46519b1…`) terminó a las 22:31 con `llama.cpp` cerrado limpiamente. Impacto: 20.000 filas base, 0 excluidas, 0 consolidadas, 20.000 pendientes (toda fila pasa por revisión por diseño con la mitigación de empresa activa; 19.354 además con pendencia temporal por medianoche). Vínculo empresarial: 14.414 sin candidata, 4.716 con una (regla de catálogo), 870 con varias consultadas con Qwen3 (732 propuestas del modelo, 627 con ticker); 3.772 propuestas de ticker y 16.228 pendientes; razones: sin candidata 14.414, `catalog_listing_unverified` 1.494, `role_unresolved` 138, `review_required` 732, `catalog_listing_ambiguous` 77, aceptadas de catálogo 3.145. Cobertura: 14.035 intervalos desconocidos. La muestra abarca años 2009–2020 en sus estratos; la limitación de T107 que la situaba en 2013 era una suposición sin verificar y queda corregida aquí. Se explicó al usuario la lectura completa del informe.
- Sin cambios de código. El usuario continúa la prueba (normalización y carga).
- Pendiente: normalización y carga por el usuario; la regla de medianoche se aplicará en la resolución temporal (D05) y puede registrarse en el borrador cuando se repita la cadena.

## T111 - La revisión se alinea con la política de identificación

- Fecha: 16 de noviembre de 2026. Herramienta: OpenCode (LongCat 2.5 Free) con PowerShell, Python 3.11.9 y uv (CPython 3.14.7).
- Petición literal: «vamos a revisar las decisiones de diseño, las que se identifican bien no deberian marcarse para revision, son las que necesitan del diccionario?».
- Decisión de diseño del usuario aceptada e implementada: las filas que el catálogo resuelve limpiamente (una candidata con ticker histórico resuelto en la fecha) no deben marcarse para revisión; la revisión queda para lo que necesita el desambiguador (Qwen) y lo que no se resuelve. Elimina la incoherencia entre la normalización (que ya aceptaba el catálogo) y la simulación (que marcaba a todas las filas como pendientes).
- Cambios en `backend.py`:
  - `preview_company_assignments` escribe además sus resultados por fila en una tabla temporal `company_proposals` (ordinal, company_id, ticker, method) de la misma conexión, con volcado por lotes.
  - `simular_impacto` ejecuta el previsualizador **antes** del cálculo SQL; la marca de revisión de la regla de empresa consulta esa tabla y solo cubre filas sin resolución limpia (Qwen, sin candidata, sin ticker fechado); nueva columna `company_assigned` y métrica `company_assigned_count`; `pending_count` = estrictamente pendiente de revisión o sin resolución; `kept_count` incluye lo resuelto limpio.
- Cambios en `frontend.py`: el informe de impacto muestra los resueltos por catálogo sin revisión.
- Suites actualizadas y superadas: `tratamientos` añade aserciones del nuevo diseño (pendientes 2 de 4: la propuesta de Qwen y la sin candidata; 2 resueltas por catálogo, una de ellas además consolidada); `contratos`, `fuente`, `auditoria` y `duckdb` en verde. `py_compile`, ruff (selectores reales) y `git diff --check` correctos. JSON 0.1.86 con huella de sección 15 recalculada y verificada.
- Implicación para el usuario: la simulación que ya había terminado queda desactualizada con el nuevo diseño; hay que reiniciar la ventana y volver a simular (las consultas a Qwen se repiten, ~30 minutos para esta muestra; las propuestas son deterministas con semilla y temperatura 0).
- Archivos: `software/backend.py`, `software/frontend.py`, `DOCUMENTO_MAESTRO.md`, `ESPECIFICACIONES_TECNICAS.json`, `AGENTS.md` y este diario.
- Pendiente: re-simulación del usuario, normalización y carga; la cadena real de T088; P07–P12.

## T112 - Tope duro y autorrecuperación en las consultas a Qwen

- Fecha: 16 de noviembre de 2026. Herramienta: OpenCode (LongCat 2.5 Free) con PowerShell, Python 3.11.9 y uv (CPython 3.14.7).
- Peticiones literales: «falla la revision de impacto» y «trata de arreglarlo, voy a cancelar».
- Diagnóstico: la simulación del usuario (run `4e1944f2…`) se atascó: el archivo temporal de propuestas quedó congelado en 3,27 MB (~8.000 filas de 20.000) más de 15 minutos mientras el servidor Qwen consumía CPU continua (~7.226 s) sin producir propuestas; el trabajador esperaba una consulta sin respuesta. Se descartó una fase del SQL como causa (las suites cubrían el mismo flujo) y se atribuye al estado del servidor llama.cpp tras los cierres abruptos del día.
- Corrección en `backend.py`: nueva función `_inferir_con_recuperacion` — cada consulta corre en un hilo auxiliar con presupuesto de 90 s; sin respuesta, se reinicia el servidor una vez (cerrar el proceso desbloquea el socket del hilo) y se reintenta; segundo atasco → aborto con mensaje claro. Un error de transporte aborta sin reiniciar. Tras el reinicio final queda un servidor fresco. El previsualizador usa esta función en lugar de llamar a `infer_company_llama` directamente.
- Suite `tratamientos` ampliada: servidor atascado (dos reinicios, aborto con «siguió atascado») y error de transporte (aborto inmediato sin reiniciar). Pasaron `contratos`, `fuente`, `auditoria`, `tratamientos` y `duckdb`; `py_compile` y ruff (selectores reales) correctos.
- Limpieza operativa: eliminados los intentos de simulación atascados/obsoletos (`4e1944f2…` y el impacto previo `a46519b1…`, desactualizado por el diseño T111) y cerrados los dos `llama-server` (el atascado y un huérfano idle). El borrador de 6 decisiones del run `8286f50b…` queda intacto. Ventana relanzada con el código corregido.
- Archivos: `software/backend.py`, `DOCUMENTO_MAESTRO.md`, `ESPECIFICACIONES_TECNICAS.json`, `AGENTS.md` y este diario.
- Pendiente: el usuario repite la simulación (si vuelve a atascarse, el mensaje del aborto lo dirá y lo reproduciré de forma controlada); normalización y carga; cadena real de T088; P07–P12.

## T113 - Barra de progreso determinada y texto de etapa

- Fecha: 16 de noviembre de 2026. Herramienta: OpenCode (LongCat 2.5 Free) con PowerShell, Python 3.11.9 y uv (CPython 3.14.7).
- Petición literal: «quiero que el front end informe adecuadamente de lo que esta pasando, una barra de progreso o que informe con letras de lo que pasa».
- Cambios en `backend.py`: `ExecutionContext` incorpora el callback opcional `stage_progress(done, total, texto)` con ayudante `_informar`; las tres etapas largas lo usan: vínculos empresariales (total previo conocido con un recuento de la incidencia; informa filas examinadas y consultas a Qwen cada 25 filas), normalización (cada 20.000 filas, con pendencias acumuladas) y carga a DuckDB (cada 20.000 filas). Sin cambios de contratos de datos.
- Cambios en `frontend.py`: nuevo evento de cola «bar» con barra determinada (porcentaje real done/total) e indeterminada mientras no llegue avance; el texto de etapa va a la barra de estado y al registro de operaciones; las operaciones Simular impacto, Ejecutar normalización y Cargar a DuckDB activan la barra desde el inicio.
- Validación ejecutada: `py_compile` correcto; suites `contratos`, `fuente`, `auditoria`, `tratamientos` y `duckdb` superadas; ruff (selectores reales) sin hallazgos; `git diff --check` sin errores. No se ejecutó la ventana visualmente; el avance real se comprobará en la re-simulación del usuario.
- Archivos: `software/backend.py`, `software/frontend.py`, `DOCUMENTO_MAESTRO.md`, `ESPECIFICACIONES_TECNICAS.json` y este diario.
- Pendiente: re-simulación del usuario con la nueva retroalimentación; normalización y carga; cadena real de T088; P07–P12.

## T114 - Preparación para la prueba e2e del día siguiente

- Fecha: 16 de noviembre de 2026. Herramienta: OpenCode (LongCat 2.5 Free) con PowerShell. Intervención de verificación, sin cambios de código ni de datos.
- Petición literal: «mañana hago la prueba, deja todo listo para mañana».
- Verificaciones ejecutadas: repositorio limpio en `main` con T113 al frente (commit `206bf4d`); sin procesos `llama-server` activos (se cerró un superviviente, PID 27452, que escapó al cierre de la ventana del usuario) y sin ventana abierta; disco con 335,1 GB libres; muestra `<raiz>/20000.csv` íntegra (huella `583107d5…`); auditoría del usuario `8286f50b…` con su borrador de 6 decisiones (BODY_MISSING, COMPANY_ROLE_UNVERIFIED, COVERAGE_UNKNOWN, TICKER_UNVERIFIED, TIME_MIDNIGHT, TITLE_REPEAT_CANDIDATE) intacto; documentación 0.1.88/T113 con huella verificada. Las cinco suites internas quedaron en verde en T113.
- Guía de la prueba para mañana (con la ventana abierta por `uv run software/frontend.py`): 1) Abrir manifiesto → `output/runs/8286f50b464e4a8b856807ccc16621ea/manifest.json`; 2) Simular impacto (~30 min; barra determinada de vínculos empresariales y consultas a Qwen con tope duro T112); 3) revisar informe (contabilidad T111: resueltas por catálogo sin revisión); 4) Ejecutar normalización; 5) Cargar a DuckDB. El registro del día documentará el resultado.
- Archivos: este diario. Sin cambios de código ni datos.
- Pendiente: la prueba e2e del usuario; después, la cadena real de T088; P07–P12.

## T118 - Revisión meticulosa del proyecto (independiente)

- Fecha: 17 de noviembre de 2026. Herramienta: OpenCode (LongCat 2.5 Free) con PowerShell, Python 3.11.9 y uv. Revisión de solo lectura; no se corrigió ni commiteó el trabajo en curso de la otra sesión.
- Petición literal: «puedes revisar el proyecto de forma meticulosa».
- Estado recibido: la sesión paralela (Codex) trabajó de noche: T115 (catálogo Alpha Vantage 2026-11-16.3, SHA256 `34a21c95…` verificado contra el fichero), T116 (su propia revisión lógica con 7 hallazgos) y T117 en curso sin commitear (backend/frontend/documentación modificados, ~1.000 líneas; su entrada de diario queda abierta con plan de 5 puntos). El usuario no llegó a ejecutar su e2e: no hay runs nuevos de la muestra.
- Verificaciones independientes ejecutadas: compilación OK; suites `contratos`, `fuente`, `auditoria`, `tratamientos`, `duckdb` e **`integracion`** en verde (la otra sesión implementó la suite P12, antes placeholder); ruff (selectores reales) sin hallazgos; catálogo vigente 2026-11-16.3 con huella coincidente; disco: el descenso de 335 a 246 GB NO es del proyecto (las carpetas suman ~45 GB, igual que ayer); borrador del usuario `8286f50b…` intacto.
- Verificación independiente de sus hallazgos P1: (1) confirmado empíricamente que el reconocimiento léxico produce homónimos no empresariales («Amazon rainforest fires spread» → Amazon sec:1018724; «Gap between rich and poor widens» → Gap Inc sec:39911); su T117 mitiga con el atajo conservador `direct_company_reference` (ticker explícito + nombre legal + titular simple) y derivando el resto a Qwen; (2) la elegibilidad implícita por omisión en normalización/confirmación es real por forma del código (solo se procesan los códigos con regla guardada) y su T117 añade la evaluación secuencial compartida; (3) `show_load` ya está corregido en el árbol (estado y bloque de productos verificados antes de consumir).
- Consecuencia de coste no registrada por la otra sesión: con el diseño T117, casi todas las filas con candidata pasan por Qwen (solo el atajo conservador se salta la consulta). En la muestra de 20.000 serían ~5.600 consultas ≈ 4-6 horas por simulación en serie, y en T088 completo la mitigación serializada sería inviable: la paralelización de consultas pasa a ser requisito previo de cualquier carga real.
- Hallazgos propios: (a) huella de la sección 15 desincronizada respecto del maestro en el árbol (T117 en vuelo, documentación a medio sincronizar); (b) riesgo de nueva colisión de numeración por sesiones paralelas (T115 consumido por la otra sesión; esta revisión es T118); (c) ~1.000 líneas de trabajo en curso sin commit — riesgo de pérdida; se recomienda punto de control; (d) la decisión T110 (medianoche = día anterior) y la regla T117 de «fechas completas con zona = disponibilidad resuelta» convergen en la misma sesión de entrada (apertura del día siguiente) y difieren solo en la atribución del día civil; conviene documentarlo junto.
- Recomendaciones al usuario: 1) responder la pregunta abierta de T117 (¿propuestas de Qwen aceptadas automáticamente o excluidas hasta validación?); 2) decidir qué sesión termina T117 (evitar dos editores simultáneos, ya causó la colisión de T101); 3) autorizar un commit de punto de control del trabajo en curso; 4) tras cerrar T117, resincronizar huella y repetir la e2e con el catálogo 2026-11-16.3.
- Archivos: este diario. Sin cambios de código ni documentales.

## T119 - Diccionario ampliado, anotación de origen y admisión de todas las noticias

- Fecha: 17 de noviembre de 2026. Herramienta: OpenCode (LongCat 2.5 Free) con PowerShell, Python 3.11.9, uv (CPython 3.14.7) y búsqueda web.
- Peticiones literales: «revisa el diccionario para poder establecer la empresa y el ticker, busca como han solucionado este problema otras personas», «las propuestas de qwen se aceptan automaticamente.lo mas util es que no haya muchas desambiguaciones, no hay ningun problema con los homonimos ya que son noticias financieras si hablan de amazon no hablan de la selva.hay que terminar el proyecto tambien y hacer comit» y «admitir todas las noticias» (respuesta a la pregunta de diseño que se le planteó).
- Investigación (búsqueda web): el problema título→empresa→ticker se resuelve en la práctica con (a) diccionarios curados de emisiones (SEC `company_tickers.json`, directorio de símbolos de NasdaqTrader que cubre NYSE/AMEX, listas de bajas), (b) NER + entity linking con grafos propios o Wikidata (JEL de JPMorgan es el referente reciente), (c) extracción de cashtags, y (d) las anotaciones del propio dataset. FNSPID trae `Stock_symbol` en el 24,9 % del original; en la muestra de 20.000, en todas las filas.
- Diccionario: SEC sigue bloqueando el acceso automatizado desde este entorno («Request Rate Threshold Exceeded», política propia de sec.gov; alternativa: descarga manual del usuario o espejo institucional). NasdaqTrader descargado y verificado (nasdaqlisted 5.601 + otherlisted 7.682 filas): 5.385 símbolos nuevos importados al catálogo vía `importar-cotizaciones` (fusión, sin sobrescribir) → versión **2026-11-17.1**, 6.394 entradas, huella `d87c55a4…`; copia previa conservada como `datos/catalogo_empresas_2026-11-16.3.json`. Los símbolos como alias se descartaron tras medir: casan palabras inglesas comunes («Beats»→BEAT, «Fund»→FUND, «Amid»→AMID) y generan empresas falsas; solo el nombre como alias. La medición por nombres sola apenas añade coincidencias en titulares de 2013 (los listados actuales no describen ese histórico).
- Decisiones del usuario implementadas:
  - **Todas las noticias se admiten en DuckDB** (coherente con 15.20): sin vínculo la fila entra sin asignación y con `company_reason` informativo en el ledger; solo se excluye lo irrecuperable (título/texto), las fechas sin precisión suficiente (regla T117 registrada) y lo que el usuario decida excluir. El gate del 10 % aplica a esas exclusiones de calidad, no a la falta de vínculo.
  - **Homónimos aceptados**: candidata única del catálogo se vincula sin Qwen (`catalog_rule`); `direct_company_reference` retirado con sus pruebas. Qwen solo con varias candidatas, y sus propuestas se aceptan automáticamente (método `llama_cpp`, identidad `model_resolved`).
  - **Anotación de origen**: el ticker de FNSPID propone la empresa aunque el titular no la nombre (método `source_ticker`, identidad `source_annotated`; empresa del catálogo si el ticker existe en la fecha, entidad `orig:{ticker}` si no; la abstención de Qwen no anula la anotación). Esto eleva el enlace potencial de la muestra de ~50 % a ~100 % de sus filas.
- Correcciones en el pipeline: `preview_company_assignments` construye índice inverso ticker→empresa y distingue candidatas por titular de la de origen; la etapa 4 registra `company_reason` sin excluir; `normalizar_auditoria` exige titular e instante para admitir (identidad opcional); la carga traza `time_precision` con la causa temporal auditada y admite filas sin asignación, verificando que asignaciones = filas vinculadas.
- Suites reajustadas al nuevo diseño y superadas: `tratamientos` (sin vínculo se admite; 18 de 20 vinculadas en el fixture), `limpieza` (fecha sin zona excluida), `duckdb` (20 noticias, 18 asignaciones, 2 sin vínculo; pérdida del 5 % no bloquea; bloqueo provocado con 3 fechas malas), `integracion` en verde. `py_compile` y ruff (selectores reales) correctos. No se ejecutó la ventana.
- Cobertura esperada de la muestra con el diseño final: ~100 % de filas con vínculo (anotación de origen garantiza candidato en todas las filas con ticker; el resto sin vínculo informado).
- Archivos: `software/backend.py`, `software/frontend.py`, `datos/catalogo_empresas.json` (+ import, listados y copia previa), `DOCUMENTO_MAESTRO.md`, `ESPECIFICACIONES_TECNICAS.json`, `AGENTS.md` y este diario. Commits: c650fda (código+catálogo) y el de esta sincronización.
- Pendiente: la e2e del usuario con el catálogo 2026-11-17.1 y la política final; ampliar el diccionario con histórico de nombres (SEC manual o espejo) si se quiere más cobertura por nombre; P07–P12 del estudio.

## T107 - Prueba real del pipeline completo con muestra de 20.000 registros

- Nota de numeración: esta entrada se registró primero como T101 y se renumeró a T107 al detectar la colisión con la intervención paralela de corrección de la carga (diario T101, JSON 0.1.80, commit 8dea4d8). La carpeta de la prueba conserva el nombre `T101-muestra-real-duckdb`, creado antes de detectar la colisión. La prueba se ejecutó con el código de T100 (commit 3e722c2), antes de las correcciones de carga de las intervenciones T101 y T102 paralelas; los recuentos corresponden a esa versión.
- Fecha: 16 de noviembre de 2026. Herramienta: OpenCode (LongCat 2.5 Free) con PowerShell, uv (CPython 3.14.7, duckdb 2.0.0, pytz 2026.6), catálogo real y Qwen3-1.7B Q8_0 con llama.cpp b12416 en RTX 5070 Ti.
- Petición literal: «podemos probar con datos reales con una muestra mas pequeña».
- Preparación: muestra derivada con el lector estricto del backend: los primeros 20.000 registros de `datos/All_external.csv` (5.731.397.037 bytes; SHA256 5d4c0180…) → `output/runs/T101-muestra-real-duckdb/muestra_20000.csv` (4.705.582 bytes; SHA256 583107d5e920a3c805fb3b789bba476b334cfcf5b7f9c711bc2f098bcc4b195c). La auditoría del derivado declara huella del original, ruta padre y método de selección («Primeros 20000 registros del original; muestra técnica no aleatoria») con alcance completo sobre el derivado.
- Ejecución real, paso a paso:
  - Auditoría (CLI `auditar`, run `62da8466e91a48c2a8b5305fbaa88880`): 20.000 filas interpretadas, 0 rechazos. Incidencias: BODY_MISSING 20.000, COMPANY_ROLE_UNVERIFIED 20.000, TICKER_UNVERIFIED 20.000, TIME_MIDNIGHT 19.354, TITLE_REPEAT_CANDIDATE 2.486. Sin duplicados exactos ni ticker ausente en este tramo.
  - Borrador: BODY_MISSING → keep_and_flag; COMPANY_ROLE_UNVERIFIED → disambiguate_company_llama; TIME_MIDNIGHT → keep_sentiment_pending_time. Un primer intento abortado había guardado el borrador; el guardado se reconcilió con lo vigente en disco (coincidía) conforme al contrato de borradores.
  - Simulación real (`simular_impacto` con catálogo 2026-11-16.2 y Qwen3 local): impacto sobre 20.000 filas, 0 excluidas, 20.000 pendientes, 0 consolidadas. Vínculo empresarial: 20.000 filas examinadas en unos 37 minutos; 870 consultas a Qwen3 (~2,5 s cada una, en serie); 4.716 titulares con una candidata, 870 con varias y 14.414 sin candidata; 3.772 propuestas de ticker y 16.228 pendientes. Evidencia y propuestas por fila en `propuestas_empresa.jsonl`.
  - Confirmación del plan (`plan_confirmado.json` con huellas del impacto y de las propuestas) y normalización de las 20.000 filas: 19.928 con pendientes, 0 excluidas, 0 consolidadas, 0 cambios de texto.
  - Carga a DuckDB (`cargar_datos_validados`, escritor único con `BEGIN IMMEDIATE`): revisión `5d68f754097a4c6db2955128a84121b8` activada en `output/runs/T101-muestra-real-duckdb/bases/…/datos.duckdb` (21.770.240 bytes; SHA256 e8c1c7667ccafe13…) con `revision_manifest.json`. Recuentos: 20.000 source_rows, 20.000 news (sin duplicados), 20.000 procedencias, 5.448 asignaciones (aceptadas de catálogo y pendientes de revisión) y 374 empresas.
  - La prueba vive aislada: su `publicacion.sqlite` y su base están dentro de la carpeta de la prueba; no publica la base del proyecto. Tras un intento abortado se cerró el `llama-server` huérfano a mano; en los cierres normales el runtime lo detiene solo.
- Validación ejecutada: encadenamiento íntegro por huellas (índice, borrador, impacto, propuestas, plan, normalización y base); la carga re-verificó auditoría, plan, propuestas, informe y datos antes de publicar; cuadre de recuentos en la revisión. Sin cambios de código en esta intervención.
- Limitaciones: muestra técnica no aleatoria (primeros registros del original); no equivale a la auditoría del original completo ni habilita el análisis; las propuestas de Qwen requieren la revisión prevista; el titular de 2013 concentra las fechas de este tramo; los recuentos de carga corresponden al código de T100, anterior a las correcciones de las intervenciones T101 y T102.
- Pendiente: conexión de la carga al frontend; simular/confirmar el plan de T088 y su normalización/carga reales; P07–P12 del estudio.

## T115 - Incorporación de las referencias de Alpha Vantage

- Fecha: 16 de noviembre de 2026. Petición literal: «adelante, incorpora los datos de alpha vantage».
- Con Codex, PowerShell, curl y Python se consultaron AGENTS, Git, maestro, diario y especificaciones. Se descargaron a datos/ alpha_vantage_activas.csv y alpha_vantage_bajas_2014.csv. Se verificaron esquema, estados y huellas. De 9.036 filas Stock, 6.498 se admitieron, 2.300 se descartaron por conflicto, 150 por nombre corto sin respaldo y 88 por formato o metadatos inválidos.
- Catálogo 2026-11-16.3, SHA256 34a21c95a5cad7d96cddb50553abba590d6b12f0a8c2cb39d9672e1d68f8d553. Aportó 1.679 entidades nuevas, 2.497 alias nuevos y 2.132 altas de referencias de símbolos por entidad. Los 1.009 intervalos históricos previos permanecieron idénticos. Impacto indica símbolos de referencia sin calificarlos de actuales.
- Comparación antes/después con 1.000 filas elegidas con semilla 42 del export estratificado de T088: cero candidatas 830/829, una 145/146, varias 25/25 y ticker histórico directo 107/107. Estadística en output/runs/T115-alpha-vantage/estadistica.json. Se verificaron carga del catálogo, invariancia de intervalos, compilación frontend y huella documental. Especificaciones 0.1.89. Falta cobertura histórica completa.


## T116 - Revisión lógica y conceptual del pipeline

- Fecha: 16 de noviembre de 2026. Herramienta: Codex, PowerShell, Python y uv. Petición literal: «haz una revision a fondo del proyecto y busca sobre todo errores logicos y conceptuales».
- Alcance ejecutado: lectura de AGENTS, Git (main, 2b77ffd, limpio al inicio), maestro, especificaciones, diario y revisión de las rutas de auditoría, catálogo, inferencia, impacto, confirmación, normalización, carga y callbacks del frontend. Revisión, sin correcciones de código ni cambios del catálogo; sin publicación de datos reales ni piloto del proyecto.
- Hallazgos, pendientes de corregir:
  1. P1 — Reconocimiento léxico presentado como vínculo semántico aceptado. Con el catálogo real 2026-11-16.3 y fecha 2020-05-01, `Amazon rainforest fires spread` produce sec:1018724/AMZN y `Gap between rich and poor widens` sec:39911/GPS. `Apple loses market share to Xiaomi` produce únicamente Apple/AAPL. `company_candidates` reconoce cadenas, y `preview_company_assignments` acepta automáticamente una candidata; no detecta entidades ausentes del catálogo ni homónimos no empresariales. La regla acordada «una sola empresa» se implementa como «una sola empresa reconocida», que no es equivalente. Propuesta: conservar la automatización para menciones inequívocas y añadir detección de homónimos/entidades no cubiertas que derive los casos dudosos a revisión. Ampliar alias por sí solo no resuelve este problema. Los ejemplos son sintéticos y no estiman tasa de error real.
  2. P1 — Elegibilidad implícita al omitir decisiones. `normalizar_auditoria` consulta solo incidencias con regla guardada; `confirmar_plan` acepta un subconjunto no vacío sin exigir tratamiento de las incidencias críticas restantes. Reproducción con `_flujo_tratamientos_sintetico`: cuatro fechas sin hora, primera fila normalizada sin pendientes; carga aislada exitosa y tres noticias con TIME_CLOCK_MISSING sin disposición temporal. El contrato declara que ausencia de disposición equivale a conservada. Propuesta: derivar restricciones mínimas de la auditoría independientemente de las reglas elegidas y verificar elegibilidad por alcance antes de publicar. No se ejecutó análisis temporal ni se afirma contaminación de resultados existentes.
  3. P1 — Fallo de carga/cancelación rompe el consumidor del frontend. `show_load` accede a `result.artifacts[1]` sin comprobar status. `run_data_stage` devuelve StageResult sin artefactos para FAILED, CANCELLED o BLOCKED. Reproducción de la función extraída por AST para los tres estados: IndexError. El callback se invoca fuera del bloque del trabajador y antes de reprogramar `poll`, por lo que puede dejar de atender la cola. Propuesta: tratar estado y blockers antes de consumir salidas y mantener el sondeo aun ante errores de callbacks. No se ejecutó GUI visual en esta revisión.
  4. P2 — Impacto y normalización usan universos distintos para pendientes. En la reproducción sintética de cuatro filas con deduplicación y revisión temporal, Impacto informa 3 pendientes y 1 excluida, mientras normalización informa 4 pendientes porque incluye la copia consolidada. La carga solo coteja el total de filas, no esta partición con el impacto revisado. Propuesta: distinguir incidencias brutas de pendientes analíticos y reutilizar/cotejar la misma evaluación por fila.
  5. P2 — La recomendación para TICKER_MISSING no ejecuta la resolución. `resolve_company_from_title` solo añade pendiente; el motor efectivo se activa mediante COMPANY_ROLE_UNVERIFIED/disambiguate_company_llama. Si se seleccionan ambas, la primera mantiene assignment pendiente incluso cuando la segunda consigue ticker inequívoco. La opción manual tampoco dispone de captura/aplicación de evidencia. Propuesta: unificar la mitigación empresarial y sus dependencias o explicar/deshabilitar las alternativas no implementadas, evitando recomendar una acción que no resuelve.
  6. P2 — Alias de entidades sin vigencia. `load_company_catalog` incorpora todos los alias de entities con date.min/date.max, aunque entries sí estén fechadas. Un alias actual puede identificar retrospectivamente una empresa; la vigencia del ticker no valida por sí sola la vigencia del nombre ni el papel en el titular. Propuesta: separar alias históricos verificados y referencias actuales, con evidencia temporal y estado de incertidumbre.
  7. P2 — Reproducibilidad incompleta de la mitigación. Impacto registra versión/huella del catálogo y prompt, pero no hash del GGUF, compilación efectiva de llama.cpp ni snapshot de código de simulación/normalización. El catálogo se sobrescribe localmente y está excluido de Git. Una huella identifica un insumo pero no permite recuperarlo. Propuesta: manifiesto y conservación local por versión de catálogo/modelo/código para reproducir cada simulación, sin subir pesos ni datos masivos al repositorio.
- Límites conceptuales: una protagonista empresarial no basta para atribuirle automáticamente la polaridad global de un titular comparativo; la clasificación de sentimiento por empresa sigue pendiente. La cobertura de emisores con intervalos de pertenencia al S&P 500 es selectiva y no representa todo FNSPID. Las cifras de evaluaciones diagnósticas previas no son exactitud humana independiente del pipeline completo. La regla T110 de medianoche se conserva como decisión del usuario; su validez empírica exige evidencia de la fuente antes de interpretar resultados temporales, no la demuestra el formato 00:00:00.
- Validación ejecutada: suites contratos, fuente, auditoria, tratamientos y duckdb superadas con uv; integracion devuelve salida 1 indicando que está pendiente de implementación. Reproducciones adicionales por stdin, con archivos sintéticos en TemporaryDirectory y carga en raíz temporal aislada; se eliminan al cerrar. El primer intento uv dentro del sandbox no pudo persistir su caché; las verificaciones válidas se ejecutaron con acceso al entorno instalado. Una primera extracción AST de show_load carecía del import json del harness; se corrigió el harness y se reprodujo IndexError en los tres estados. No se atribuye ese NameError al producto.
- Resultado: la auditoría de calidad no puede considerarse cerrada. Los tests actuales cubren casos felices e integridad, pero no los contraejemplos semánticos ni todos los contratos entre etapas. No se corrigieron fallos ni se recalculó FNSPID en esta intervención. Actualizados maestro y JSON documental 0.1.90 para registrar el diagnóstico y su estado pendiente.


## T117 - Mitigaciones secuenciales y admisión limpia en DuckDB

- Fecha: 17 de noviembre de 2026. Herramienta: Codex. Petición literal: «implementa los cambios acordados». Diseño aceptado en la conversación: resolver o excluir antes de DuckDB; más del 10 % de exclusiones sobre noticias únicas bloquea carga automática; duplicados aparte; concentración por empresa informativa para selección posterior antes de correlaciones. No publicación piloto.
- Plan de implementación (ejecución directa, arquitectura existente de dos archivos):
  1. [ ] Añadir pruebas sintéticas de contrato: 10 % permitido, más del 10 % bloqueado, cero pendientes, exclusiones fuera de DuckDB, coincidencia impacto/aplicación y cancelación.
  2. [ ] Backend: generar una evaluación trazable compartida en etapas secuenciales (limpieza/revalidación, duplicados, empresa, ticker/tiempo, elegibilidad), con progreso; confirmar por huellas y materializar ese resultado sin repetir inferencia.
  3. [ ] Backend: cargar solo admitidas y validar umbral, integridad y ausencia de pendientes antes de activar una revisión; mantener exclusiones externas y desglose por empresa/fuente/año.
  4. [ ] Frontend: mostrar cadena, recuentos y bloqueo; corregir estados fallidos/cancelados y callbacks.
  5. [ ] Ejecutar suites y revisión final, sincronizar maestro y especificaciones con política nueva.
- Decisión de implementación: conservar fechas completas con zona como disponibilidad resuelta; fechas sin precisión suficiente requieren D05 todavía pendiente y se excluyen, sin inventar calendario. Se conserva el catálogo original. Se consulta al usuario si las propuestas de Qwen pueden aceptarse automáticamente o deben excluirse hasta validación.
- Estado: en curso. Se preservan los cambios documentales T116 previos.

## T117 (completada en T119) - Nota de cierre

- Los cinco puntos del plan quedaron implementados y verificados con las suites: evaluación secuencial compartida con progreso (5 etapas, ledger `evaluacion_filas.jsonl` por fila), confirmación por huellas sin repetir inferencia, carga que materializa exactamente el ledger con el umbral del 10 % y exclusiones externas, frontend con cadena/recuentos/bloqueo y estados fallidos corregidos, y suites en verde (incluida `integracion`, que ya no es el placeholder P12).
- Las dos decisiones pendientes las tomó el usuario el 17 de noviembre: (1) las propuestas de Qwen se aceptan automáticamente (suprime la revisión prevista de T096/T085 para el vínculo empresarial; la validación humana de la sección 7 sigue referida a la medición del sentimiento); (2) los homónimos no se desambiguan: el corpus es financiero y las coincidencias léxicas se aceptan como referencias a la empresa, por lo que la candidata única del catálogo vuelve a vincularse sin Qwen (el atajo conservador `direct_company_reference` se retiró con sus pruebas). Registro: cierre en T119 del diario.

## T121 - Uso de GPU (CUDA) para Qwen3 en el vinculo empresarial

- Fecha: 17 de noviembre de 2026. Herramienta: OpenCode.
- Peticion literal: "si me gustaria que usara la gpu si es posible, tengo una 5070 ti".
- Cambio en `software/backend.py`: `_resolver_llama_server()` busca un build de llama.cpp con soporte CUDA (variable `LLAMA_CUDA_DIR`, ubicaciones conocidas como hermes y, si no, el bundled/PATH) y lo prefiere sobre el build CPU/Vulkan de `output/modelo/`. Si el build tiene `ggml-cuda.dll`, arranca con `-ngl 99` para descargar las capas a la GPU. La identidad registra `backend: cuda|cpu`. Verificado: smoke test con la RTX 5070 Ti arranca en ~1.7 s, una consulta en ~0.13 s (frente a ~1.6 s en CPU) y las suites `tratamientos`, `duckdb` y `contratos` pasan. El build CPU sigue como respaldo si no hay CUDA.
- Impacto esperado: la fase de vinculo empresarial (896 consultas Qwen en la muestra de 20.000) pasa de ~12 min a ~1-2 min; el corpus completo de ~585.000 consultas de ~5,4 dias a ~1 dia.
- Archivos: `software/backend.py`. Sin cambios de datos ni de documentacion estructural.

## T122 - Revisión y corrección del flujo local

- Fecha: 17 de noviembre de 2026. Herramienta: Codex, PowerShell y uv. Petición literal: «revisa el proyecto entero y arregla los problemas que encuentres, commit».
- Revisados Git, documentación, contratos y rutas de auditoría, normalización, DuckDB y FinBERT. Corregidos el sondeo de eventos mal indentado, el punto de entrada duplicado, el flujo de progreso/cancelación y la escritura de FinBERT sobre una revisión publicada. Se pasa la máscara de atención y se puntúan solo asignaciones aceptadas.
- Verificados callbacks y suites contratos, fuente, auditoria e integracion (incluye limpieza, tratamientos y DuckDB). Quedan pendientes la inferencia real de FinBERT, publicación de revisiones hijas y etapas científicas restantes.

## T123 - Preparación de prueba muestral

- Fecha: 17 de noviembre de 2026. Herramienta: Codex. Petición literal: «revisa todo para ver si podemos probar con una muestra». Git limpio al inicio. Verificados callbacks y suites contratos, fuente, auditoria e integracion. Huella documental correcta. Muestra 20000.csv íntegra, SHA256 583107d5e920a3c805fb3b789bba476b334cfcf5b7f9c711bc2f098bcc4b195c. Catálogo 2026-11-17.1 y pesos locales presentes. Auditoría 8286f50b464e4a8b856807ccc16621ea succeeded y borrador de seis decisiones conservado.
- Limitación comprobada en código: TIME_MIDNIGHT sigue causando temporal_unresolved incluso con keep_sentiment_pending_time. La muestra registra 19.354 medianoches de 20.000 filas. El límite del 10 % impedirá su carga con la política actual. COVERAGE_UNKNOWN y TITLE_REPEAT_CANDIDATE conservan pending_review, que también excluye filas. Se puede probar auditoría e impacto, pero falta resolver el tratamiento temporal para completar la carga de esta muestra. No se modificaron decisiones ni se publicó una base.

## T124 - Atribución de medianoche al día anterior

- Fecha: 17 de noviembre de 2026. Petición literal: «las fechas de medianoche han de ser atribuidas al dia anterior, es arbitrario, implementalo».
- Implementada la regla en evaluación y carga DuckDB. El día atribuido retrocede uno y se conserva el instante original como disponibilidad al terminar ese día. Marcador midnight_previous_day_end. Se respetan exclusiones explícitas. Pruebas de cambio de año, año bisiesto y fecha sin zona. Suite integracion superada. Maestro y especificaciones 0.1.94 sincronizados. Es necesario repetir impacto y normalización anteriores.

## T125 - Exclusión total por cobertura desconocida

- Petición literal: «porque se excluyen todas por calidad, puedes revisarlo». Fecha: 17 de noviembre de 2026. Codex. Impacto 3ebcbcda4c2b403aad4cb6533b893402: coverage_restriction_unresolved 20.000, TITLE_REPEAT_CANDIDATE pendiente 2.486, cero motivos temporales. Corregido pending_review de ambas advertencias a marca informativa. Las exclusiones explícitas siguen vigentes. Suite integracion superada. Documentación sincronizada. Hay que reiniciar frontend y repetir impacto por cambio de código.

## T126 - Comprobación de la prueba del usuario

- Fecha: 17 de noviembre de 2026. Petición literal: «revisa que ha pasado». Codex. Impacto 406e245970f14036b517b484a57fd1bf conserva 20.000 noticias, cero exclusiones y gate habilitado. Carga 3ac8b02767544fa3a53a21bbf3266366 succeeded, sin errores. Revisión 0f296d5f5d51408aa07b4d6ba532ec1a con 20.000 noticias/procedencias, 17.842 asignaciones y 253 empresas. Carpeta posterior 3e366381e1d34bd5b5ff404196b83093 vacía, sin producto ni registro que explique el intento. No se verificó inferencia FinBERT.

## T127 - Dependencias ausentes de FinBERT

- Fecha: 17 de noviembre de 2026. Petición literal: «se ha bloqueado, dice que no hay transformers instaladoo o algo asi». Codex. Causa verificada: metadatos inline omitían torch y transformers en ambos puntos de entrada. Añadidos torch 2.11.0 y transformers 4.57.6, descargados mediante uv. Importaciones AutoTokenizer/AutoModelForSequenceClassification correctas y contratos superados. PyTorch instalado +cpu, CUDA False. Inferencia real y descarga de pesos FinBERT pendientes.

## T128 - Visualización de resultados FinBERT

- Fecha: 17 de noviembre de 2026. Petición literal: «finbert no da ningun resultado». Consulta DuckDB read_only confirma 17.842 resultados en output/runs/248264411b394474b4803073feec7d6a/sentimiento.duckdb: 3.782 negativos, 9.316 neutros, 4.744 positivos. Añadida distribución y doce ejemplos al resultado del backend y al panel Impacto del frontend.

## T129 - Consulta de sentimiento guardado

- Fecha: 17 de noviembre de 2026. Petición literal: «genial , continuemos con el desarrollo». Codex. Implementados consultar_sentimiento y botón Ver resultados. Lectura de base existente verificada con 17.842 asignaciones y distribución coincidente. Callbacks de interfaz superados. Maestro y JSON 0.1.97 sincronizados. Selección de esta siguiente tarea propuesta por la IA para completar la consulta de FinBERT.

## T130 - Validación y procedencia de FinBERT

- Fecha: 17 de noviembre de 2026. Petición literal: «adelante con los proximos pasos». Codex. Implementado control de etiquetas/probabilidades antes de exponer la salida y manifiesto con huellas de base fuente y resultado, código y dispositivo. Suites integracion y callbacks superadas. No se repitió inferencia real. La integración de revisión hija, calendario y precios siguen pendientes. Maestro/JSON 0.1.98 sincronizados.

## T131 - Exportación de resultados

- Fecha: 17 de noviembre de 2026. Petición literal: «adelante con los proximos pasos». Codex. Añadidos exportar_sentimiento y botón Exportar CSV. Verificación temporal sobre base real: 17.842 filas, 14 columnas, cabecera y lectura CSV correctas. Callbacks de interfaz superados. Documentación 0.1.99 sincronizada. La selección de esta tarea incremental corresponde a la IA; revisión hija y calendario/precios siguen pendientes.

## T132 - Calendario NYSE

- Fecha: 17 de noviembre de 2026. Petición literal: «adelante con los proximos pasos». El usuario aprobó calendario NYSE America/New_York y apertura estrictamente posterior. Implementado CSV por noticia y manifiesto con fuentes/huellas. Prueba real 20.000 filas en output/runs/T132-calendario; callbacks UI superados. Primer harness omitió pytz, corregido al ejecutar con dependencias completas. Integración en revisión hija y precios pendientes. Documentación 0.1.100 sincronizada.

## T133 - Arranque para preprocesamiento manual

- Fecha: 18 de noviembre de 2026. Herramienta: Codex y PowerShell. Petición literal: «arranca la app y vamos con el preprocesameinto, cuando termine te aviso y lo revisas».
- Arrancado el frontend con uv y código actual; comprobada ventana TFM · Noticias y mercado. Sin cambios de código ni ejecución automática del preprocesamiento. Registros de arranque en output/app_stdout.log y output/app_stderr.log.
- Pendiente: el usuario ejecuta el preprocesamiento y avisa para revisar sus productos y registros.


## T134 - Diagnóstico de cierre durante preprocesamiento

- Fecha: 18 de noviembre de 2026. Herramienta: Codex, PowerShell y lectura de ventanas. Petición literal: «ha petado no se que pasa».
- Comprobado: inspección 3a20c57221024ee7aea014a11589008c y auditoría a7619f4a0bef4d889e246068547c74cc terminadas con status succeeded y errors vacío. Registros de arranque vacíos; no hay ventana TFM ni proceso principal activo al inspeccionar. No se ha localizado todavía la causa del cierre; eventos Windows consultados sin evidencia atribuible al TFM.
- Reabierta una ventana TFM con registros separados app_recovery_stdout.log y app_recovery_stderr.log, sin errores iniciales. Sin modificar código ni repetir auditoría. Preguntado al usuario por último botón y mensaje; diagnóstico pendiente de reproducción.

## T135 - Preparación en un botón y plan de calidad para FinBERT

- Fecha: 18 de noviembre de 2026. Herramientas: Codex, PowerShell, Python, uv, SQLite y DuckDB. Petición literal: «si y registra en el documento maestro el plan para mejorar la calidad.despues ejecutalo hasta el final sin preguntas de confirmacion».
- Implementados en backend/frontend el flujo de preparación con decisiones guardadas y la selección automática de la revisión activa verificada para FinBERT. Añadido recuento de cobertura y excluidos los titulares vacíos de la inferencia. Plan de calidad en el maestro 15.26.12 y especificaciones 0.1.101.
- Validación: el primer recorrido sintético detectó que la etapa de carga necesita un directorio nuevo. Se corrigió con una subejecución de carga. Superadas integración y verificaciones de callbacks. Vista de cobertura comprobada en lectura de la revisión muestral activa: 20.000 noticias, 17.842 aptas y 2.158 sin vínculo aceptado. Sin repetir inferencia real ni cambiar la revisión activa durante la verificación.
- Pendientes del plan de calidad: diagnóstico de idioma, validación humana y contrato para persistir puntuaciones por titular al margen de su vínculo.

## T136 - Calidad automatizada y FinBERT por titular

- Fecha: 18 de noviembre de 2026. Herramientas: Codex, Python, uv y DuckDB. Petición literal: «implanta el plan de calidad no puedes haber revision humana, seria muy lento».
- Implementada puntuación única por titular apto, incluidos titulares sin empresa, y proyección a asignaciones aceptadas. Consulta y exportación conservan compatibilidad con mediciones anteriores. Diagnóstico automático de indicios de idioma, truncamiento y desacuerdos de tickers por método, con reconciliación de cobertura y probabilidades. No se exige revisión humana para completar el flujo.
- Verificación: integración, callbacks y compilación superados. FinBERT real en CPU sobre una base sintética temporal: 20 titulares puntuados, 18 asignaciones, 20 filas exportadas. Los 20 titulares sintéticos quedaron en idioma indeterminado y ninguno se truncó. Sin volver a puntuar la muestra real. Maestro 15.26.13 y especificaciones 0.1.102 sincronizados.

## T137 - Arranque de la aplicación

- Fecha: 18 de noviembre de 2026. Herramientas: Codex, PowerShell y uv. Petición literal: «arranca la app». Se abrió el frontend de la versión local y se verificó la ventana «TFM · Noticias y mercado», sin errores en el registro inicial. No se inició FinBERT.
## T138 - Completar entregables P07-P11 y pruebas cientificas

- Fecha: 18 de noviembre de 2026. Herramientas: Codex, PowerShell, Python (venv) y uv.
- Prompt literal: (intervencion del usuario en esta sesion: completar la implementacion del software del TFM conforme al alcance vigente).
- Implementados en backend.py: poblar_news_sessions, importar_precios, construir_panel (agregados + panel con retornos a 1 y 20), aplicar_sentimiento_diccionario (Loughran-McDonald), analizar_asociaciones (OLS + contraste de simetria + ventanas solapadas), entrenar_ridge (particion temporal, condicional), registrar_anotacion y adjudicar. Conectados en frontend.py con botones y callbacks.
- Pruebas: todas las suites (contratos, fuente, auditoria, tratamientos, duckdb, limpieza, integracion) superadas; integracion ampliada con prueba sintetica de las etapas cientificas. Compilacion de ambos archivos correcta.
- No se ejecuto el estudio completo ni se publico revision activa; se uso destino aislado para pruebas.
- Decisiones cientificas pendientes (metodo principal, formulas de agregacion, inferencia) permanecen como en el maestro; no se inventaron.
- Limitaciones: Ridge solo ejecutable con muestras suficientes; anotacion humana requiere evaluadores reales; precios deben aportarse por CSV.

## T139 - Revisión integral del código y correcciones

- Fecha: 18 de noviembre de 2026. Herramientas: Codex, PowerShell y Python (venv con dependencias del proyecto).
- Petición literal: «revisa todo el codigo del proyecto».
- Alcance: lectura completa de `software/backend.py` (4.900+ líneas) y `software/frontend.py`, contraste con las suites y el maestro.
- Hallazgos corregidos en backend.py:
  1. Bloque científico P07-P11 duplicado por una doble inserción (438 líneas repetidas); eliminada la copia redundante.
  2. `registrar_anotacion` insertaba 9 valores en una tabla de 8 columnas (fallo garantizado); corregido y probado.
  3. `construir_panel` borraba aggregates y panel completos; ahora borra solo la medición solicitada (aislamiento entre mediciones).
  4. `analizar_asociaciones` calculaba «ventanas solapadas» con un recuento sin sentido; ahora usa solapamiento real dentro de la ventana de 20 sesiones por empresa, y documenta que el estimador/controles dependen de D10 y que el contraste de simetría omite la covarianza.
  5. `consultar_sentimiento` filtraba por system='finbert' y exigía la clave 'scope'; ahora consulta cualquier sistema y usa valores por defecto, por lo que la medición del diccionario es consultable y exportable.
  6. `aplicar_sentimiento_diccionario` no guardaba puntuación por titular; ahora escribe en sentiment_titles (misma muestra que FinBERT), crea la tabla si falta y declara negación pendiente y escala nativa en rules_json.
  7. `entrenar_ridge` particionaba por recuento de filas; ahora particiona por fechas completas (fronteras cronológicas) y documenta lambda fijo pendiente de D11.
- Verificaciones ejecutadas: compilación de ambos archivos; las siete suites (contratos, fuente, auditoria, tratamientos, duckdb, limpieza, integracion) superadas tras cada corrección; `--verificar-ui` superado con customtkinter 5.2.2 instalado en el venv de prueba.
- Prueba integrada ampliada: registra anotación y adjudicación sobre la copia de trabajo sintética.
- Pendiente documentado en el código: estimador/controles/inferencia (D10), lambda de Ridge (D11), regla de negación del diccionario y método principal; ninguna decisión científica se inventó.
- Estado: revisión completa y correcciones verificadas; sin datos reales afectados y sin publicar revisiones.

## T140 - SUPERREVISIÓN en tres pasadas con seis lentes

- Fecha: 18 de noviembre de 2026. Herramientas: Codex, PowerShell, Python (venv del proyecto), uvx ruff 0.17.4.
- Petición literal: «@superrevision».
- Spec aplicada: DOCUMENTO_MAESTRO.md + ESPECIFICACIONES_TECNICAS.json 0.1.104 (ya aprobada; no se crea spec nueva). Arquitectura de dos archivos y dependencias inline se mantienen. Validación adaptada: suites internas en lugar de `pytest tests/`, ruff con selectores de errores reales en lugar de check general.

PASADA 1 — revisión profunda y fixes críticos:
- REV-1-001 🔴 Corrección — `software/backend.py:874` — `preview_company_assignments` usaba `qwen_path` y `fallidas` sin inicializar cuando `qwen_tasks` está vacío (catálogo inequívoco): `NameError` garantizado en la fusión de propuestas. Fix: inicializar ambas variables antes de la rama condicional. Verificado con ejecución real sin consultas Qwen (0 consultas, sin error) y añadido test de regresión a la suite `tratamientos`.
- REV-1-002 ⚠ Arquitectura — `software/frontend.py:131` — las cuatro pestañas científicas mostraban «Pendiente de implementación» mientras sus botones estaban en Auditoría·Impacto. Fix: distribuir los botones en Noticias y tickers / Modelos / Asociaciones / Resultados, eliminar los textos de placeholder y llevar el foco a Auditoría·Impacto al mostrar resultados.
- REV-1-003 ⚠ Corrección — `software/backend.py:3794` — `construir_panel` asumía que la primera sesión de precios era la de entrada; sin cotización en esa sesión calculaba r_1 sobre la sesión 2. Fix: exigir `sessions[0] == entry_session`, insertar fila sin retorno y contar `without_entry_price`.
- REV-1-004 🟢 Calidad de código — `software/backend.py:3670,3708,3761,3278,3723` — tres variables `stamp` sin uso y dos cierres sobre variables de bucle (B023). Fix: eliminar asignaciones muertas y fijar el valor por defecto en los closures.

PASADA 2 — re-revisión y fixes residuales:
- REV-2-001 ⚠ Corrección — `software/backend.py:4055` — `entrenar_ridge` calculaba `fechas[i2]` con solo dos fechas (`IndexError`) y podía dejar particiones vacías. Fix: exigir al menos tres fechas y particiones no vacías, con prueba de regresión en la suite `integracion`.
- REV-2-002 🟢 Corrección — `software/backend.py:3950` — `aplicar_sentimiento_diccionario` podía sobrescribir su salida dentro de una misma ejecución. Fix: comprobar existencia y usar la ruta calculada, como en FinBERT.

PASADA 3 — verificación final:
- Compilación de ambos archivos: correcta.
- Suites internas contratos, fuente, auditoria, tratamientos, duckdb, limpieza e integracion: todas superadas.
- `--verificar-ui`: superada.
- ruff con selectores de errores reales (E9,F63,F7,F82,F841,B023): limpio.
- Hallazgos 🔴 abiertos: 0. Hallazgos ⚠: 0 abiertos (todos corregidos).
- Puntuaciones: Arquitectura 8,5 · Calidad de código 8,0 · Corrección 9,0 · Tests 8,5 · DevOps 7,5 (Docker/CI/CD fuera de alcance por decisión T011, no es defecto) · Documentación 8,5. Promedio 8,33/10.
- Cobertura: las suites cubren los caminos críticos de auditoría, tratamientos, DuckDB, FinBERT sintético y etapas científicas; no se mide cobertura pytest porque la arquitectura prohíbe archivos de prueba adicionales.
- Deuda documentada: 42 hallazgos de estilo de ruff (UP017, BLE001, SIM*, etc.) sin impacto en errores reales; estimador/controles D10, lambda D11, negación del diccionario y método principal siguen como decisiones pendientes del maestro, no como defectos de implementación.
- Estado: SUPERREVISIÓN cerrada; sin datos reales modificados ni revisiones publicadas.

## T141 - Revisión integral del proyecto y correcciones de ejecución

- Fecha: 18 de noviembre de 2026. Herramientas: Codex, PowerShell, Python (venv local de `C:\Users\hugoo\AppData\Local\Temp\opencode`), uvx ruff 0.17.4; dos revisores independientes de solo lectura sobre `backend.py` y `frontend.py`.
- Petición literal: «revisa el proyecto».
- Spec aplicada: `DOCUMENTO_MAESTRO.md` (sección 15, en especial 15.26.1) y `ESPECIFICACIONES_TECNICAS.json` 0.1.105. Arquitectura de dos archivos y dependencias inline PEP 723 sin cambios. Quedan fuera del alcance el estudio empírico completo y cualquier publicación o mutación de la revisión DuckDB activa; las pruebas usaron destinos aislados.
- Propuesta de la IA aceptada por el trabajo ejecutado: corregir los defectos verificados y dejar constancia explícita de lo pendiente, sin elegir decisiones científicas ni estimadores en nombre del usuario.

Correcciones en `software/backend.py` (evidencia verificada antes de editar):
- `construir_panel` calculaba `r_1`, `r_20` y `r_1_20` con un desplazamiento de una sesión. Ahora aplica la convención canónica de 15.26.1/V13 (`r1=C_s/O_s−1`, `r20=C_{s+19}/O_s−1`, `r1_20=C_{s+19}/C_s−1`), con la entrada como primera sesión. Regresión V13 añadida a `integracion`: 100/102/110 debe dar 0,02 / 0,10 / 110/102−1 y cumplir la identidad exacta.
- `consultar_sentimiento` hacía `json.loads(selected[2])`, es decir, parseaba `model_revision` en lugar de `rules_json`: toda lectura real fallaba. Corregido a `selected[3]` con guarda para nulo; regresión añadida que comprueba `system`, `model`, `by_title` y `news`.
- `poblar_news_sessions` insertaba `company_id=None` en una columna `NOT NULL` porque el CSV de `asignar_sesiones` no contiene esa columna. Ahora deriva la empresa de las asignaciones aceptadas, omite noticias sin vínculo (sin perder la noticia), limita el borrado a `mapping_revision='mapping_v1'` y devuelve `without_company`. Regresión añadida con CSV sin `company_id`.
- Nueva función `_exigir_copia_trabajo`, aplicada a `poblar_news_sessions`, `importar_precios`, `construir_panel`, `registrar_anotacion` y `adjudicar`: rechaza escribir sobre la revisión publicada aunque el usuario seleccione su ruta en un diálogo.
- `construir_panel` usa `SELECT DISTINCT session` para no confundir revisiones de precio con sesiones distintas.
- `analizar_asociaciones` y `entrenar_ridge` incluyen `measurement_id` en el `JOIN`, evitando mezclar escalas FinBERT y Loughran–McDonald cuando coexisten mediciones.
- `aplicar_sentimiento_finbert` conserva el `device` real en el valor devuelto; se eliminaron la expresión muerta `range(col, n if False else k)` y la variable `n` sin uso.
- Worker de Qwen: captura solo `OSError`/`ValueError` como fallo de transporte (los errores de configuración ya no se disfrazan de caída del servidor); los contadores `proposed`/`pending`/`proposed_by_model` se ajustan tras el reintento para que el modelo nunca parezca proponer más de lo contabilizado; se actualiza `resultados` y se suprime una lectura no-op.
- `_iterar_normalizados` pasa a ser generador con `try/finally` que cierra los ficheros si el consumidor aborta, evitando que un error de integridad quede enmascarado por `PermissionError` en Windows.

Correcciones en `software/frontend.py`:
- La cancelación voluntaria de etapas que lanzan `StageError(E_CANCELLED)` deja de mostrarse como error rojo; usa un evento `cancelled` solo en estado y registro.
- «Preparar datos» queda deshabilitado si la última simulación marcó bloqueo por calidad; se conserva `impact_gate` y se reinicia con cada nueva simulación.
- `action_name` ya no evalúa ávidamente `ACTIONS[action]`; `issue_levels` se inicializa en `__init__`.
- El metadato `sample_method` deriva el recuento del nombre de archivo en vez de interpolar una etiqueta visual.
- Validación `is_file()` antes de inspeccionar, auditar y abrir manifiestos.
- Token de generación en la paginación de incidencias y guardas defensivas en «Anterior/Siguiente», para que una consulta en vuelo no sobrescriba una ventana recién abierta.
- `show_load` y `show_sentiment` reciben título según la operación (preparar/cargar, consultar/aplicar) y ya no reasignan `self.finished`, que `poll` ya limpia.
- Añadidas las entradas de interfaz «Registrar anotación» y «Adjudicar desacuerdo» en Asociaciones, con formulario modal, selección de copia de trabajo y registro en el registro de operaciones; el backend ya exponía ambas funciones.

Comprobaciones ejecutadas: `py_compile` de ambos archivos; suites internas `contratos`, `fuente`, `auditoria`, `tratamientos`, `duckdb`, `limpieza` e `integracion` superadas; `software/frontend.py --verificar-ui` superado; ruff 0.17.4 con `E9,F63,F7,F82,F841,B023` limpio (tras corregir dos regresiones detectadas por el propio linter); parseo JSON estricto y `git diff --check` sin hallazgos (solo aviso de normalización LF/CRLF en este diario). No se ha ejecutado FinBERT con pesos reales ni consultado Qwen en esta intervención.

Pendiente y limitaciones materiales: no se ha ejecutado el estudio completo ni un recorrido real de extremo a extremo con `datos/20000.csv`; las decisiones científicas D08–D11, el método principal, la agregación, la inferencia, la población analítica, la referencia de mercado y el origen de precios siguen sin decidir. Faltan recursos externos (diccionario Loughran–McDonald, precios, pesos FinBERT y segundo evaluador humano). Se documenta como deuda menor no corregida la semántica de `revisions.status='active'` (el puntero es la autoridad) y el código muerto `clasificar_impacto`, `direct_company_reference` y la tabla temporal `company_proposals`. Ninguna de estas deudas invalida las correcciones anteriores.


## T142 - Auditoría de completitud de la implementación

- Fecha: 19 de noviembre de 2026. Herramienta: Codex, PowerShell y Python del venv local de Temp/opencode. Petición literal: «revisa que la implementacion de software este completa».
- Consultados AGENTS.md, maestro, JSON, diario, estado Git y funciones/contratos de ambos archivos. Git ya tenía cambios en los cinco archivos principales y productos no versionados; se conservaron.
- Resultado: implementación incompleta frente al contrato. Ausentes evaluación macro F1/matriz/acuerdo y gestión verificada de tandas; agregación fija con cobertura no comprobada; análisis clásico sin covarianza ni gates científicos; Ridge con lambda fijo sin selección ni tres variantes; integración sin acreditación completa V01–V58 ni recorrido real final. El requisito humano histórico requiere reconciliación con T136. No se eligen decisiones científicas.
- Comprobaciones frescas: contratos, auditoria, tratamientos, duckdb, limpieza e integracion devuelven 0. Fuente falla dos veces en la primera publicación del fixture con E_PUBLISH; no se diagnosticó la causa ni se atribuye todavía a un defecto funcional. AST de ambos archivos correcto y --verificar-ui superado, con aviso gráfico de fuente CustomTkinter.
- Archivos afectados: solo diario, nota acumulativa del maestro y metadatos/huella de sección 15 del JSON 0.1.107. Sin cambios de código, inferencia real ni publicación de revisión. Pendiente: completar contratos y diagnosticar fuente.


## T143 - Completar P08: medición y evaluación opcional

- Fecha: 19 de noviembre de 2026. Herramienta: Codex. Petición literal: «adelante con p8».
- Diseño y plan de ejecución: se conserva la arquitectura de dos archivos y la decisión T136 de flujo sin revisión humana obligatoria. Se implementa evaluación automática por titular, con cobertura, integridad y comparación entre métodos sin tratar un modelo como verdad. Las métricas predictivas solo se calculan con referencias explícitas; se implementan tandas opcionales trazables, importación transaccional, acuerdo original y adjudicación. Una tanda piloto o incompleta no produce métricas finales. No se modifica P09–P11 ni se ejecuta el estudio real.
- Alternativas consideradas: exigir anotación humana contradice T136; usar otro modelo como etiqueta real confunde acuerdo y precisión. Se adopta informe automático con evaluación de referencia opcional. Convención implementativa para clases ausentes: F1 cero con denominador cero, tres clases fijas y soportes explícitos; no representa precisión validada sin referencias.
- Plan: (1) añadir suite medicion con ejemplos V15/V16/V17/V34 y pruebas de tandas, integridad y escala; observar fallos; (2) implementar métricas, diagnóstico, tandas e importación/evaluación; (3) corregir trazabilidad del diccionario y etiquetas de FinBERT, conectar interfaz/CLI; (4) ejecutar suites, revisión y sincronización documental. Pruebas sintéticas en destinos aislados. Se mantiene el árbol local con cambios previos; sin commits ni restauraciones.
- Estado: en ejecución.

- Resultado T143: implementados diagnóstico automático, métricas de tres clases con soportes, tandas opcionales ciegas con reservas de fase, importación transaccional y evaluación con referencias/adjudicaciones verificadas. Interfaz y CLI conectadas. Diccionario con huella del recurso, validación de formato y not_scored ante ausencia/cero tokens. FinBERT con revisión resuelta, caché exacta, lote adaptativo y alternativa CPU registrada. Guarda de inmutabilidad ampliada a revisiones inactivas/raíces aisladas; la prueba científica integrada ahora trabaja sobre copia.
- Ciclo de pruebas: suite nueva falla primero por métricas ausentes; luego pasa. Pruebas adicionales detectan recurso vacío y etiqueta manual inválida antes de corregir. Revisión independiente de solo lectura detecta reutilización de piloto y métricas ante proyección corrupta; ambas reproducidas con regresiones que fallan antes del arreglo y pasan después. La reserva de fases se guarda en annotation_batch_items dentro de la copia de trabajo. No se garantiza separación entre copias divergentes no reconciliadas.
- Validación final: contratos, auditoria, tratamientos, duckdb, limpieza, medicion e integracion devuelven 0; fuente falla E_PUBLISH. Reproducción mínima independiente de os.link entre dos temporales: PermissionError, WinError 5 (también falla con temporales dentro del proyecto). No se ha ejecutado fuente fuera de ese entorno. Logs locales en pruebas/T143/verificacion_final.txt. AST/compilación, callbacks UI ampliados y ruff E9,F63,F7,F82,F841,B023 correctos; UI conserva aviso gráfico de fuente.
- Modelo de prueba real, diminuto y aleatorio creado localmente (torch.manual_seed(42)): sin red ni pesos de ProsusAI. Lotes 1/4 equivalentes, truncamiento y caché comprobados, entrada intacta. Entorno final: Python 3.14.7, DuckDB 2.0.0, torch 2.11.0, transformers 4.57.6 y CustomTkinter 5.2.2, mediante Python del entorno uv existente. Durante desarrollo se usó también venv auxiliar con torch 2.15.0 y transformers 5.23.0. uv run --offline falló al escribir su caché del sandbox; no se instalaron dependencias. GPU/OOM no probado físicamente.
- Decisiones de implementación de la IA, no atribuidas al usuario: macro F1 en tres clases fijas con zero_division=0, soporte visible y null sin muestra; acuerdo observado sin umbral de aceptación; bloqueo de métricas finales ante cualquier referencia requerida ausente; etiquetas léxicas por comparación de recuentos, sin negación (exploratorio pendiente D07). El flujo principal no exige etiquetas humanas y no estima precisión sin referencias.
- Archivos afectados: backend.py, frontend.py, AGENTS.md, diario, maestro y JSON 0.1.108; sección 15 sincronizada por contenido y SHA256. Sin commits, cambios de datos reales, inferencia de pesos reales, activación de revisiones ni implementación de P09–P11. Pendiente: validación empírica/recursos reales y condiciones científicas D07; el software global sigue incompleto según T142.


## T144 - P09–P12: agregación, inferencia, Ridge y acreditación

- Fecha: 19 de noviembre de 2026. Herramienta: Codex, PowerShell y Python. Petición literal: «- **P09:** agregación configurable y comprobación real de cobertura.
- **P10:** contraste con covarianza completa y bloqueo cuando falten decisiones metodológicas.
- **P11, opcional:** selección de `lambda` en validación y comparación de variantes.
- **P12:** acreditar todos los casos V01–V58 y el recorrido real completo.»
- Diseño/plan: ampliar exclusivamente backend/frontend. Configuraciones científicas explícitas y versionadas; sin configuración confirmada no ejecutar P09/P10/P11 como estudio. P09: dos agregaciones nativas, rejilla empresa–sesión y evidencia de cobertura independiente (nunca deducir complete de presencia), ventanas por calendario y transacción. P10: matriz y covarianza completas, contraste por nombres/incrementos, detección de rango, inferencia parametrizada y manifiestos. P11: partición por fechas, purga de disponibilidad, escalado solo entrenamiento, selección lambda en validación y tres variantes sobre mismas claves. P12: pruebas sintéticas nombradas y mapa honesto por caso, recorrido real separado sin fabricar recursos ni decisiones. Registrar bloqueos pendientes.
- Plan de verificación: primero tests que fallen por funcionalidad ausente, implementar y ejecutar suite científica + suites existentes; revisión independiente y documentación/JSON sincronizados. Dos revisiones paralelas de solo lectura inventarían recursos y mapean aceptación. Configuraciones sintéticas no equivalen a decisiones del usuario. Estado: en ejecución.

- Aclaración del usuario en la misma intervención: «Preparar propuesta metodológica para aprobar» e «Investigar fuentes públicas y proponer adquisición». Decisión aceptada: preparar propuesta e investigar; no aceptar implícitamente sus parámetros ni ejecutar adquisición/estudio oficial. Se creó maestro §16.1 y plantillas sin confirmar en pruebas/T144/propuesta/. Falta aprobación.
- Ejecutado: P09 configurable, evidencia de cobertura por CSV, sesiones unknown sin ceros inventados y política condicional observed_news_only; snapshots de resultados e insumos (incluido calendario); ventanas XNYS y precios transaccionales/validados. P10 rango por SVD, covarianza completa clásica/HC1/empresa/empresa-fecha, contraste cVc, muestras comunes por horizonte, soporte y gates de referencia/metodología. P11 tres variantes exactas con validación, purga/escala/refit; publicación física hija y control de padre. CLI y frontend conectados; NumPy 2.5.5 declarado en ambos scripts.
- Dos agentes aportaron inventario/mapa en lectura y después helpers acotados: pruebas de auditoría/tratamientos, Ridge y publicación hija. Otro pase de revisión de P09/P10 detectó calendario fuera del snapshot, mappings pendientes aceptados, muestras distintas por horizonte y soporte no diagnosticado; corregidos con regresiones. Ridge y publicación hija tuvieron pruebas verdes después de implementación; no se observó RED funcional previo en esos dos componentes y no se afirma lo contrario. Sí se observaron fallos previos en contraste ausente, precio NaN aceptado, muestras no comunes y categoría LM retirada rechazada.
- Corrección relevante de guarda: registry.path es carpeta; la comparación previa contra fichero no rechazaba publicados. Ahora se compara path/datos.duckdb y se prueban activos/inactivos. La revisión operativa 6590e47fe09d43fda149c96d03161918 conserva huella válida al consultar base_duckdb_activa. No se publicó revisión real. Hijas de prueba conservan dataset_revision como origen y usan manifest para identidad física/padre; elección técnica explícita.
- Aceptación de entrega: once suites contratos/fuente/auditoria/tratamientos/duckdb/limpieza/medicion/ciencia/ridge/publicacion/integracion y tres helpers de casos superados. Resultado48 passed/10 partial/0 not_verified, hash de código coincidente con entrega; CLI sale sin éxito al quedar aceptación incompleta. Informes en pruebas/T144/aceptacion_entrega/. Se conservan informes intermedios. Parciales: V10,V23,V24,V33,V37,V41,V42,V50,V52,V58; no se cuentan como aprobados. Conflictos de duplicados/procedencias y exclusión por alcance con política limpia se mantienen explícitos, sin cambiar decisiones anteriores para pasar tests.
- Suite fuente pasa fuera del sandbox mediante escalación automática autorizada para temporales; dentro, os.link falla WinError5. Pruebas incluyen segundo proceso real y otro cwd, fallos/cancelación antes/después de mover y recuperación tras commit. Compilación de los dos archivos, callbacks UI y Ruff E9,F63,F7,F82,F841,B023 correctos; continúa aviso gráfico de fuente CustomTkinter y falta revisión visual actual (V24 parcial). Entorno final Python3.14.7/DuckDB2.0.0/torch2.11.0/transformers4.57.6/exchange-calendars4.11.3/NumPy2.5.5; sin instalación persistente nueva.
- Recursos reales: noticias y FinBERT cacheados; consulta readonly de revisión muestral:20.000 noticias, fechas abril2009–junio2020, sin inferencia nueva. No se encontró recurso LM ni OHLC auditable local. Consultadas fuentes oficiales NotreDameSRAF, documentación yfinance y AlphaVantage. LM indica retiradas con año negativo (corregido lector: solo >0 activa); página consultada, CSV no descargado y enlace503 en servicio de búsqueda. Yahoo propuesto para piloto; acceso/condiciones/cobertura no validados por descarga. AlphaVantage DAILY_ADJUSTED figura Premium; no compra ni contratación.
- Archivos: backend.py, frontend.py, AGENTS.md, diario, maestro, JSON0.1.109, nueva propuesta raíz; informes y configuraciones de prueba excluidos de Git. Sin commits ni restauración de cambios previos, sin datos reales alterados ni modelos reales ejecutados. Propuesta no aprobada y recorrido real P12 bloqueado por aprobación, adquisición y casos pendientes. Intervención en fase de revisión del usuario; software global no completo.


## T145 - Revision integral e2e del codigo

- Fecha: 19 de noviembre de 2026. Herramienta: Codex. Peticion literal: «puedes revisar todo el codigo e2e».
- Alcance: ambos archivos, conexiones UI/CLI y etapas de datos/ciencia, pruebas sinteticas aisladas y revision independiente. No se aprueba metodologia ni se ejecuta estudio real ni descargas. Git contiene cambios previos que se conservan. Estado: en ejecucion.

- Resultado: revisión distribuida por responsabilidades de ambos módulos, con reproducciones sintéticas y correcciones. Corregidos exclusión temporal por VOLUME_SPIKE, importación destructiva/de claves ajenas, exportación multimétodo y not_scored, pérdida de source_ticker al abstenerse/fallar Qwen, cancelación de cola, ruta de publicación susceptible a carrera, huella tardía de cobertura, temporal_gap por noticias fuera del periodo, snapshot sin membership, paginación y presentación del diccionario. Tres revisores colaboraron; los parches se integraron y verificaron juntos.
- Pruebas: RED/GREEN observados en varias regresiones, incluidos volumen, exportación, cobertura, publicación, importación y callbacks. Se corrigieron también errores de adaptación del harness (retornos dict frente a0 y fixture que atribuía empresa a noticias sin vínculo); no se atribuyen al producto. Logs intermedios preservados. Entrega final: 12 suites y3 grupos de aceptación pasan, 48/58 casos aprobados y10 parciales; hash del código coincide con informe. Compilación, Ruff y callbacks UI correctos; aviso de fuente persiste. Pruebas fuera sandbox para enlaces duros y procesos, destinos temporales.
- Documentado en maestro §16.2: no se recalcula primera apertura para cada fila de CSV manual; cancelación no aborta de inmediato transporte Qwen activo; sin revisión visual actual. P12 y recorrido científico real siguen pendientes; no se alteró la política de duplicados para hacer pasar casos antiguos. No se aprueba metodología T144 ni se descargan recursos ni se ejecutan modelos reales.
- Archivos afectados: backend.py, frontend.py, diario, maestro, JSON0.1.110, AGENTS y nuevo informe de revisión; pruebas/T145 excluido deGit. Sin commits ni publicación de datos reales. Estado: revisión y correcciones verificadas, con límites explícitos; no certifica software global completo.


## T146 - Commit de cambios pendientes y solicitud de push

- Fecha: 19 de noviembre de 2026. Herramienta: Codex y Git. Petición literal: «commit y push».
- Revisados estado, rama main y remotos: no hay remoto configurado. Se solicitó al usuario URL de destino; no se inventa repositorio ni se crea uno.
- Alcance del commit local: los dos archivos de código y seis documentos (AGENTS, diario, maestro, especificaciones, propuesta T144 e informe T145). Se excluyen explícitamente logs, bases DuckDB, registro SQLite, datos y productos de ejecución no versionados. Incluye los cambios pendientes desde HEAD T122; no se alteran decisiones científicas.
- Validación previa: hash del código coincide con informe T145; todas sus suites figuran superadas, aceptación48/58 sigue parcial; huella de sección15 y JSON correctos. Ejecutados de nuevo py_compile, suite e2e y Ruff E9,F63,F7,F82,F841,B023: correctos. git diff --check sin errores (solo aviso LF/CRLF del diario).
- Resultado: cambios incluidos en el commit local de esta intervención. Push pendiente de URL/configuración del remoto; no se afirma envío.


## T147 - Revision multiagente de codigo y logica

- Fecha: 19 de noviembre de 2026. Herramienta: Codex. Peticion literal: «usa varios agentes para revisar el codigo y la logica».
- Lectura de AGENTS, maestro/especificaciones y diario; Git parte de b93ff28, sin cambios versionados al iniciar. Tres revisores independientes de solo lectura (datos/trazabilidad, logica cientifica, UI/CLI) y coordinador para contratos e integracion. Sin aprobar metodologia ni ejecutar modelos/estudio reales, descargas o publicacion operativa. Estado: en ejecucion.

- Resultado de tres revisores independientes: datos identificó pérdida de ticker fuente en multiclase/exceso de candidatas/titular largo y contadores; ciencia reprodujo referencia obsoleta por adjudicación posterior y precio innecesario para objetivos; coordinación confirmó incoherencia de conteos léxicos; UI reprodujo detalle de otra auditoría, controles sin refrescar, escala léxica y NULL heredados. Después se autorizaron parches separados y se integraron.
- Corregidos los hallazgos con regresiones: fuente histórica única conservada; gate coteja hashes actuales de anotaciones/adjudicaciones y tanda; integridad coteja token_count/truncamiento y recuentos/frecuencias LM, también antes de agregar; retornos independientes por precios necesarios; al abrir auditoría se invalida/cierra detalle y refresca controles; presentación distingue frecuencias de probabilidades y admite valores ausentes. No cambian decisiones metodológicas.
- RED/GREEN observado para reproducciones principales; suite ciencia, medicion y e2e con helpers T147 y callbacks pasan. Ejecución final: 12 suites +3 grupos en verde, 48/58 acreditados y10 parciales. Compilación, Ruff y callbacks correctos; aviso gráfico conocido. Evidencia ligada a SHA del código en pruebas/T147/entrega/. Una prueba intermedia durante ediciones concurrentes dio E_PLAN_STALE y se repitió con código estable; no se desactivó la guarda.
- Informe maestro §16.3; maestro/JSON0.1.111/AGENTS sincronizados. Se conservaron políticas y cambios previos. No se ejecutaron datos/modelos reales, descargas o publicación operativa. Sin nuevo commit/push. Revisión cerrada con límites explícitos; aceptación completa, validación temporal del CSV manual, transporte Qwen activo, revisión visual y recorrido científico siguen pendientes.

## T148 - Superrevisión en tres pasadas y seis lentes

- Fecha: 20 de noviembre de 2026. Herramienta: OpenCode. Petición literal: «puedes revisar el codigo con @superrevision».
- Lectura de AGENTS, maestro/JSON/diario y estado Git: HEAD b93ff28 con trabajo T123–T147 sin commitear (documentación, ambos archivos de software y artefactos/output sin versionar). Línea base en verde: compilación, doce suites, `--verificar-ui` y Ruff E9/F63/F7/F82/F841/B023; JSON 0.1.111/T147 y huella `56d9ea78…` coherentes. Sin metodología aprobada, sin datos/modelos reales, sin descargas, sin publicación operativa y sin commit/push.
- Tres revisiones independientes de solo lectura (corrección científica de backend, interfaz/integración y suites/documentación) más re-revisión del diff. Hallazgos confirmados: V39 aprobado sin depender de `ciencia` (🔴); cancelación SQLite mal clasificada en `simular_impacto`, botón «Revisar impacto» sin guarda y `reset_impact()` antes de fallar, E/S de DuckDB sin registro en `choose_measurement`, rutas de diálogo sin validar con `initialdir` obsoleto y reintento Qwen sin éxito cubierto con reescritura no atómica (⚠); doble revisión activa en metadatos y cobertura parcial de `verificar_interfaz()`/selector libre de medición (🟢).
- Correcciones ejecutadas: V39 se deriva únicamente de la suite `ciencia` con detalle propio; `simular_impacto` reclasifica la interrupción SQLite como `E_CANCELLED` y limpia el manejador de progreso; `_publicar_revision` demueve la revisión anterior a `retained` en la misma transacción; `preview_company_assignments` extrae `proponer_item` y reemplaza el fichero Qwen de forma atómica en reintentos. Nuevas regresiones en `e2e`, Qwen y carga doble. En la interfaz: guarda temprana y botón `review_impact` regulado, `reset_impact()` solo en éxito, `choose_measurement()` con registro de errores, helper `existing_file()` con `parent` y validación, `initial_db_dir()` para bases publicadas, selector real de medición en panel/análisis/Ridge y ampliación de `verificar_interfaz()`.
- Re-revisión independiente del diff: sin defectos de corrección de datos; residual ⚠ en `run_prepare`, donde una preparación exitosa no refrescaba los controles y la prueba no invocaba el callback `done`. Corregido con `refresh_controls()` al final de `prepared()` y regresión que afirma `reset → load → refresh`.
- Validación: doce suites y tres grupos de aceptación en verde; `--verificar-ui`, compilación y Ruff limpios; aceptación 48/58 con diez parciales y `status=incomplete` por diseño, con V39 acreditado solo por `ciencia`. JSON estricto, `git diff --check` sin errores de contenido y arquitectura de dos archivos intacta. Informe maestro §16.4; maestro 15.26.18 y JSON 0.1.112/T148 sincronizados con huella recalculada.
- Límites: no se certifica recorrido científico real ni se elevan los parciales; la propuesta T144 sigue sin aprobar. Persisten el CSV manual de sesiones, el transporte Qwen, la revisión visual interactiva y los recursos externos (LM real, precios/benchmark, pesos FinBERT y segundo evaluador). Quedan como deuda menor la rama inalcanzable de `known_records()` y la escala histórica T043 no expuesta en el informe de impacto. Sin commit/push ni publicación operativa.

## T149 - Revisión del software y del flujo de calendario

- Fecha: 21 de noviembre de 2026. Herramienta: Codex. Petición literal: «puedes revisar el proyecto, la parte del fortware sobre todo».
- Consultados AGENTS, maestro, especificaciones, diario e informe T148. Git en `main`, HEAD `08a8752`, con bases y logs preexistentes sin seguimiento. Revisión de backend e interfaz, centrada en el paso de asignación temporal a panel y publicación. Sin cambios de código, especificaciones ni datos operativos.
- Reproducción sintética D05: noticia disponible el 4 de mayo de 2020 a las 16:00 UTC. El exportador eligió la apertura del 5 de mayo; el importador aceptó la sesión del 4 y la guardó como `mapped` con la regla de primera apertura estrictamente posterior. El panel valida la pertenencia al calendario, pero no vuelve a cotejar la apertura asignada con la disponibilidad.
- Reproducción desde una publicación inicial sintética: el CSV generado por el exportador se importó en una copia de trabajo, con 18 asignaciones y dos noticias sin empresa. La publicación hija `calendar` devolvió `E_DATA_PENDING` porque su condición exige filas en `sessions`; el importador solo escribe en `news_sessions`. La prueba interna de publicación inserta la sesión directamente y no ejercita la secuencia anterior.
- Verificación con el entorno local de uv ya preparado, ejecutando su intérprete directamente tras observar errores de acceso a la caché con `uv run`. Callbacks de interfaz superados con aviso de fuente gráfica. Aceptación fresca: 48/58 acreditados, diez parciales; once suites y tres grupos superados; `fuente` falló con `E_PUBLISH` en este entorno, con antecedente T143. Informe local en `pruebas/T149-aceptacion-aee83897/`. Pendientes la corrección de ambos hallazgos, la revisión visual y el recorrido científico real.

## T150 - Corrección de la validación y publicación del calendario

- Fecha: 21 de noviembre de 2026. Herramienta: Codex. Petición literal: «arregla todo». Alcance técnico: los dos fallos confirmados y la incidencia de la suite `fuente` consignados en T149.
- Reproducidos en pruebas antes de corregir: importación aceptaba una sesión incompatible con D05; publicar `calendar` con el CSV producido por el programa terminaba en `E_DATA_PENDING`. El importador contrasta cada fila con la disponibilidad de la noticia en la base y la primera apertura XNYS estrictamente posterior. Si recibe instantes redundantes, los verifica. Escribe las sesiones canónicas y el mapeo en una sola transacción. El exportador comparte calendario con el importador y serializa instantes en UTC. El panel rechaza un mapeo heredado incompatible en el periodo agregado.
- Verificación final: doce suites y tres grupos de aceptación superados fuera del sandbox. `fuente` también pasó por separado fuera del sandbox, sin cambios en la adquisición. Se probaron igualdad con la apertura, festivo, asignación tardía, rollback/cancelación, rechazo de mapeo heredado y publicación hija desde el CSV exportado. Callbacks de interfaz superados con aviso de fuente gráfica. Sintaxis, Ruff, JSON estricto, huella de la sección 15 y diff verificados. Aceptación 48/58, diez parciales, en `pruebas/T150/aceptacion/`; SHA256 del backend cotejado con el informe.
- Actualizados el maestro 15.26.19 y JSON 0.1.113. D05 conserva la regla aprobada. Los productos anteriores pueden revisarse reimportando y reconstruyendo el panel sobre una copia de trabajo. Sin cambios a datos ni bases operativas. T144 sigue pendiente de aprobación, al igual que el recorrido científico real y la revisión visual.

## T151 - Superrevisión en tres pasadas y seis lentes

- Fecha: 21 de noviembre de 2026. Herramienta: OpenCode con MiMo (revisión por agentes y verificación local); versión exacta del modelo no registrada. Petición literal: «@superrevision» y continuación «sigue». Alcance: el estado actual del software sobre `main` (HEAD `08a8752`) con los cambios de T150 aún sin commit; sin ejecutar el estudio empírico.
- Línea base verificada antes de empezar: compilación, doce suites, callbacks de interfaz, Ruff (`E9,F63,F7,F82,F841,B023`), `git diff --check` y huella de la sección 15 coherente con el JSON 0.1.113 (`bb94f713…`). Aceptación 48/58, diez parciales, V39 acreditado; el código 2 de salida con `status=incomplete` es el diseñado (línea 6470, presente desde `08a8752`).
- Pasada 1 (manual, revisión del diff completo de T150): sin severidad crítica. Revisados el invariante de publicación (democión, `INSERT` y `pointer` en un solo `BEGIN IMMEDIATE`), el guard de `simular_impacto`, los callbacks de la interfaz y la validación D05 del importador. Notas menores de memoria y de mensaje sin alcanzabilidad por el flujo oficial.
- Pasada 2 (revisor independiente sobre el mismo diff): cinco hallazgos, ninguno crítico. F1 ⚠ memoria: `availability` materializa `news_id`/`published_at` de toda la tabla `news` (≈ +1 GB a 13M filas). F2 🟢 la etapa `calendar` solo exigía `sessions`. F3 🟢 mensaje de remediación imposible cuando `published_at` es nulo. F4 🟢 sin prueba negativa de la verificación de `availability_utc`/`open_utc`. F5 🟢 envoltura latente de `calendar[index - 1]` con `index == 0`. Verificado además que el chequeo del panel usa aperturas, que `published_at` es `TIMESTAMPTZ` en ambos lados y que el orden del `INSERT OR REPLACE` de `sessions` es correcto.
- Micro-spec aplicada (solo `backend.py`): F2 — la etapa `calendar` exige ahora `sessions` y `news_sessions`, con regresión que publica sin mapeos y espera `E_DATA_PENDING` dejando el puntero intacto. F3/F5 — el panel distingue la falta de disponibilidad del conflicto con D05 y protege `index == 0`. F4 — dos casos negativos de instantes en `_verificar_importacion_sesiones` (caso `instant_mismatch`). F1 queda como deuda justificada: misma clase que `por_noticia` en la misma función, importación a escala real pendiente de la aprobación T144; el sustituto por unión SQL se programará entonces.
- Pasada 3 (verificación final): compilación, doce suites y tres grupos de aceptación, callbacks de interfaz, Ruff y `git diff --check` en verde. Aceptación `286fab5d…`: 48/58 acreditados, diez parciales, cero sin probar, V39 `passed`, `status=incomplete`; huella del backend `8ac679c49892366a9997ec1e49aa5b8c5137298288828709e1b74f222805e285`.
- Actualizados el maestro 15.26.20, el JSON 0.1.114/T151 (huella de la sección 15 `0238cbf6…`), este diario, AGENTS y el informe maestro §16.5. Sin descargas, inferencia real, publicación operativa ni mutación de la revisión DuckDB activa; sin cambios de datos ni commit/push (el push sigue pendiente de la URL del remoto). T144 sigue pendiente de aprobación, al igual que el recorrido científico real, la revisión visual de interfaz y los límites T145.

## T152 - Superrevisión en tres pasadas y seis lentes (revisión de solo lectura)

- Fecha: 21 de noviembre de 2026. Herramienta: OpenCode con MiMo (revisión manual; el revisor automático falló por límite de uso gratuito); versión exacta del modelo no registrada. Petición literal: «puedes hacer otra pasada con @superrevision». Alcance: re-revisión del estado vigente sobre `main` (HEAD `08a8752`) con los cambios de T150+T151 aún sin commit; sin ejecutar el estudio empírico.
- Línea base verificada: compilación, doce suites, callbacks de interfaz y Ruff en verde; aceptación `52ed5d1b15314f4d87cfd5d0f794dd63` 48/58, diez parciales, V39 `passed`, `status=incomplete` (código 2 diseñado).
- Pasada 1 (manual): revisión del diff completo de `backend.py` y zonas adyacentes de frontend. Verificada la coherencia D05 entre `asignar_sesiones`, `poblar_news_sessions` y `construir_panel` (bisect sobre aperturas, igualdad con apertura, festivos, instantes redundantes, guarda `index == 0`), la transacción atómica de importación y la guarda de la etapa `calendar` (`sessions` + `news_sessions`). Sin hallazgos nuevos verificables.
- Pasada 2 (re-revisión manual): sin falsos negativos identificados; se comprobó la PK de `news_sessions` (duplicados en CSV causan rollback seguro, preexistente), la comparación aware de instantes y el alcance de la guarda de índice. Sin hallazgos nuevos.
- Pasada 3 (verificación final): compilación, doce suites, `--verificar-ui`, Ruff y `git diff --check` en verde. Aceptación 48/58, diez parciales, V39 `passed`, `status=incomplete`. No se modificó código.
- Actualizados el maestro 15.26.21, el JSON 0.1.115/T152 (huella de la sección 15 recalculada), este diario, AGENTS y el informe maestro §16.6. Se mantienen como deudas justificadas REV-1-001 de T151 (memoria `availability`/`por_noticia` a escala 13M, pendiente de T144) y las deudas menores de T148 (`known_records()`, escala T043 no expuesta). Sin descargas, inferencia real, publicación operativa ni mutación de la revisión DuckDB activa; sin cambios de datos ni commit/push. T144 sigue pendiente de aprobación, al igual que el recorrido científico real, la revisión visual de interfaz y los límites T145.

## T153 - Revisión de estado y exportación D05 en la muestra real

- Fecha: 22 de noviembre de 2026. Herramienta: Codex. Petición literal: «revisa el estado actual del proyecto y vamos a seguir avanzando».
- Consultados AGENTS, maestro, diario, especificaciones, propuesta T144, Git y el registro operativo en solo lectura. HEAD `13ade90` en `main`, sin remotos configurados. Se conservó el diff preexistente de `software/backend.py` que modifica V50. El puntero señala `6590e47f…`; otra fila del registro figura como `active`. La revisión señalada tiene 20.000 noticias y cero filas de mediciones, sesiones, mapeos, precios y panel. Huella de la base cotejada con el manifiesto.
- Pasaron la suite `integracion` y el grupo `_verificar_aceptacion_datos` con Python del entorno local de uv y DuckDB disponible. V50 figura como `passed` en el grupo local con las aserciones preexistentes, que solo comprueban la salida de `parse_audit_date`. No se recalculó la matriz completa. La invocación de uv dentro del sandbox encontró un error de escritura en caché; la ejecución directa del entorno existente permitió completar estas verificaciones.
- Se ejecutó `asignar_sesiones` sobre la revisión real en solo lectura. Productos `sesiones_noticias.csv` y `sesiones_manifest.json` en `pruebas/T153/calendario_muestra/`. 20.000 identificadores distintos, 2.624 sesiones XNYS, apertura posterior a disponibilidad en todas las filas, huellas verificadas (`47cbb7dc…`, `b541371f…`) y puntero conservado. Sin importación, descargas, inferencia, cambios en bases operativas ni decisiones metodológicas nuevas. Actualizados maestro 15.26.22 y JSON 0.1.116. T144 sigue pendiente de aprobación.

## T154 - Aprobación de T144 y piloto gratuito de adquisición

- Fecha: 22 de noviembre de 2026. Herramienta: Codex. Petición literal: «si, adelante». Responde a la pregunta de si aprobaba T144 tal como está, incluido el piloto gratuito. Aprobadas D04/D06/D07/D08/D10 y D11 como ejercicio opcional; D05 sigue vigente. Las plantillas históricas conservan su estado inicial y las configuraciones ejecutables quedan pendientes de sus insumos concretos.
- Notre Dame SRAF: el enlace al CSV directo respondió con HTML de cuota en Google Drive. Se exportó el CSV de la hoja oficial de la misma edición, se comprobaron esquema y unicidad y se registraron procedencia, tamaño y SHA256. La exportación oficial contiene entradas con `Seq_num=0`, por lo que se verificó la unicidad de las palabras. El backend puntuó 20.000 titulares y 17.846 vínculos aceptados en una copia aislada (cero vínculos sin puntuación). La huella de la base operativa coincidió con la anterior.
- Yahoo Finance: la consulta HTTP directa para AAPL devolvió 429. Con yfinance 1.8.0 en un entorno aislado, `auto_adjust=False` y `actions=True`, se adquirieron cuatro series diarias USD del 01-12-2009 al 28-02-2020. AAPL, MSFT y JNJ se identificaron por CIK en el catálogo histórico; SPY se usó como referencia. Se guardaron y cotejaron las respuestas originales y los CSV del cliente. Se verificó 100 % de 2.578 sesiones XNYS en cada serie mediante las etiquetas de sesión del calendario, después de que `sessions_in_range` devolviera `DateOutOfBounds` en el entorno local. Se comprobaron unicidad y OHLC y se derivaron precios aplicando `Adj Close / Close` a todo el OHLC.
- Artefactos con huellas en `pruebas/T154/piloto/`. Actualizados AGENTS, propuesta T144, maestro 15.26.23 y JSON 0.1.117. Sin compras, cambios de código, publicación operativa ni análisis de rendimientos. El piloto no determina la población definitiva ni comprueba disponibilidad de instrumentos retirados. Quedan pendientes la materialización y congelación de la muestra del estudio, mediciones y prueba a escala real.

## T155 - Revisión de extremo a extremo y pruebas reales acotadas

- Fecha: 22 de noviembre de 2026. Herramienta: Codex con dos revisores por responsabilidad. Petición literal: «revisa el software y que todo funcione end to end». Fuentes: maestro, estado de Git, catálogo y precios piloto T154, muestra de la revisión activa y entorno local de uv.
- Revisados el recorrido de datos, el calendario, los precios, las mediciones, el panel, los controles de interfaz y la matriz de aceptación. Se reprodujo que una noticia sin `published_at` abortaba toda la exportación. La regresión pasó después de conservar esas noticias sin mapeo, registrar `without_availability` y tratar correctamente el caso de todas desconocidas. Aserciones adicionales de V50 verifican conversión UTC de offsets y ausencia de resolución sin zona. Los cuatro comandos CLI nuevos pasan entradas explícitas a los servicios existentes. La matriz ya no afirma que T144 o el piloto sigan sin aprobar/adquirir.
- Frontend: creación de una copia verificada, importación sobre copia con revisión de precios explícita, y FinBERT con fuente seleccionable y revisión aprobada como valor inicial. Pasaron las regresiones de callbacks y se inicializó una ventana real en la que se comprobaron los controles visibles de Noticias y tickers. El entorno mostró el aviso de fuente de CustomTkinter y usó su modo alternativo de dibujo. No se recorrieron manualmente todos los diálogos.
- Pruebas reales aisladas. LM de T154 → 20.000 asignaciones D05 exportadas → 17.846 vínculos importados → 7.734 precios canónicos de tres empresas → 7.548 filas empresa–sesión con los tres retornos comprobados contra precios; D10 bloqueó por número insuficiente de grupos. La conversión del CSV piloto se hizo explícitamente con identificadores SEC verificados. En otra prueba, FinBERT `0bc2ac10…` ejecutado en CPU sin conexión puntuó 32 titulares y 32 vínculos. Se encadenaron los cuatro comandos CLI nuevos sobre 12 noticias, conservando doce sesiones mapeadas, los 7.734 precios y doce titulares puntuados.
- Doce suites y tres grupos de aceptación en verde fuera del sandbox, donde `fuente` puede usar enlaces duros. Matriz final en `pruebas/T155/aceptacion_final/`: 49 acreditados, nueve parciales, cero sin evidencia asignada. Salida 2 por estado `incomplete`. Compilación, Ruff, callbacks y `git diff --check` superados. Se verificaron puntero y SHA256 operativos. Sin descargas, compras, publicación operativa ni commit. Pendientes población definitiva, datos y recorrido científico a escala, y nueve parciales. Actualizados maestro 15.26.24 y JSON 0.1.118.

## T156 - Prueba e2e con los 20.000 registros de la muestra real

- Fecha: 22 de noviembre de 2026. Herramienta: Codex. Petición literal: «puedes hacer la prueba completa con la muestra de test de 20.000 registros y dame los resultados». Insumos: `20000.csv`, las seis reglas confirmadas anteriormente para esa muestra, catálogo histórico 2026-11-17.1, diccionario LM y precios piloto verificados en T154–T155.
- Reauditoría exacta del CSV identificado por SHA256 `583107d5…`, semilla 42, 20.000 filas interpretadas y 0 rechazos. Simulación nueva con Qwen3-1.7B local en CUDA (897 consultas; 619 vínculos propuestos por el modelo); 20.000 conservadas, 39 titulares modificados, cero exclusiones y consolidaciones. Confirmación por huellas y normalización nuevas; la llamada devolvió la ruta del informe y la carga posterior usó correctamente su directorio. Se hicieron carga y publicaciones calendar/measurement/panel en `pruebas/T156/fresco/publicacion`.
- Exportación D05 de 20.000 noticias en 2.624 sesiones, identificadores únicos y todas las aperturas posteriores. Se importaron 19.888 vínculos temporales y 7.734 precios para AAPL/MSFT/JNJ. Cada método puntuó 20.000 titulares y 19.888 vínculos. FinBERT aprobado `0bc2ac10…` se ejecutó sin conexión en GPU RTX 5070 Ti con PyTorch 2.11.0+cu128. También terminó una comprobación CPU sobre la revisión anterior de la misma muestra con idénticos recuentos de etiquetas; el intento CPU sobre la revisión recién publicada se detuvo al reanudar desde el resultado LM en GPU. Calidad de ambas mediciones sin truncamientos, filas inválidas ni errores de proyección. Desacuerdo de 7.872 titulares (39,36 %); sin referencia humana.
- Dos paneles de 7.548 filas, 45 sesiones empresa–sesión elegibles por método. Se cotejaron los tres retornos de cada fila y se comprobó el rechazo esperado de asociaciones D10 por tres empresas frente a treinta. Ridge `r_1` ejecutado y MAE recomputado desde predicciones: referencia 0,7899 pp, +LM 0,7989 pp, +FinBERT 0,7636 pp; 27/10/8 filas en entrenamiento/validación/prueba y cero fechas purgadas. Prueba de ingeniería con precios de tres empresas, no resultado del estudio definitivo.
- Se cotejaron las huellas de los productos finales, los cuatro manifiestos del registro aislado y el puntero y SHA256 de la base operativa. Resultado completo en `pruebas/T156/resultado.json`. Actualizados maestro 15.26.25, JSON 0.1.119 y AGENTS. Sin cambios de código, descargas o publicaciones operativas. Pendientes la población de 50 empresas y sus series para el estudio, y las acreditaciones parciales ya registradas.

## T157 - Correlaciones y predicción con 30 empresas en la muestra de 20.000 registros

- Fecha: 22 de noviembre de 2026. Herramienta: Codex. Petición literal: «podemos elegir 30 empresas y ejecutar de nuevo el analisis con 20000». Aclaración literal: «quiero poder encontrar correlaciones y capacidad predictiva en las 20000».
- Se reutilizaron la revisión aislada, calendario y mediciones de T156. Cruce de CIK con catálogo histórico y orden por noticias de las sesiones del periodo antes de los resultados. Se descargaron y verificaron cotizaciones Yahoo mediante yfinance 1.8.0, con reutilización de cotizaciones piloto donde estaban disponibles. Se conservaron las respuestas originales, sus huellas, el criterio, las exclusiones y la selección de 30. Se importaron 77.340 precios utilizables con el factor común Adj Close/Close y se generaron dos rejillas de 75.480 filas.
- Se cotejaron las claves coincidentes elegibles, 1491 filas en 1080 fechas. Pearson se recomputó de forma independiente en DuckDB para polaridad neta. Pearson y Spearman de positivas, negativas y netas se conservan para los tres horizontes. Resultado D10 con parámetros aprobados: finbert: La covarianza no es simétrica semidefinida positiva.. loughran_mcdonald: La covarianza no es simétrica semidefinida positiva..
- Ridge r_1 con cortes temporales aprobados. Recuento entrenamiento/validación/prueba: 809/334/348. MAE recomputado desde las predicciones: referencia 1.3427 pp, +LM 1.3465 pp, +FinBERT 1.3425 pp. Evidencia, selección y precios en pruebas/T157. Sin cambios de código ni publicación operativa. SHA256 del CSV y de la base T156 y puntero operativo conservados. Maestro 15.26.26 y JSON 0.1.120 sincronizados. Prueba exploratoria, población oficial T144 pendiente.

## T158 - Revisión integral del proyecto con ECC

- Fecha: 23 de noviembre de 2026. Herramienta: Codex con ECC (`production-audit`, `verification-loop`, `scientific-thinking-scholar-evaluation`). Petición literal: «Quiero que usando @ecc revises el proyecto en profundidad». Finalidad: identificar riesgos de implementación y de validez del recorrido científico. Insumos: `main` en `6dad7da`, documentación, auditoría T088 y artefactos T154–T157.
- Comprobación independiente de T157: mismo conjunto elegible de 1.491 claves por método, diseño de rango completo y covarianza indefinida para ambos métodos y los tres horizontes. La varianza del contraste específico fue positiva. D10 se mantuvo bloqueado. Se cotejaron huellas de selección, precios, base y muestra, 77.340 pares de cotizaciones ajustadas, retornos de 150.960 filas de panel y MAE de prueba de Ridge. El SHA256 de `All_external.csv` coincide con el manifiesto. Constatada la integridad del registro y la base operativa en modo lectura.
- Reproducciones aisladas: una medición sin puntuaciones se publicó, dos importaciones de solo cabecera sustituyeron datos existentes y la fecha sin hora se excluyó antes de la asignación D05. Se revisaron el alcance pendiente de T144, la dependencia por ventanas solapadas, la memoria a escala y el estado de la documentación. Se cotejaron las huellas de los diez PDF disponibles en el manifiesto bibliográfico.
- Verificación: doce suites superadas, incluida `fuente` tras repetir fuera del sandbox. Se comprobó `WinError 5` en el enlace duro mínimo dentro del sandbox. Tres grupos de aceptación en verde y matriz fresca 49/58, nueve parciales. Compilación, Ruff con los selectores históricos, callbacks y `git diff --check` superados. Ruff general emitió 52 avisos. No se midieron cobertura o tipado estático completo y no hubo revisión visual interactiva ni nuevo recorrido científico a escala.
- Resultado en `maestro §16.7`, con evidencia en `pruebas/T158/`. Actualizados el estado del maestro, 15.26.27, JSON 0.1.121 y AGENTS. La intervención se circunscribió a auditoría y trazabilidad documental. Pendientes la resolución de hallazgos, la población histórica de 50 empresas y el recorrido científico definitivo.

## T159 - Especificación de capacidad predictiva robusta y sencilla

- Fecha: 23 de noviembre de 2026. Herramienta: OpenCode (GPT-5.4 mini). Petición literal: «quiero explorar la solucion mas robusta y sencilla posible» y confirmación «adelante con esa solucion registra todo en diario y documento maestro». Alcance: especificación metodológica/técnica para capacidad predictiva, sin ejecutar análisis empírico ni modificar datos/revisión activa.
- Contexto: D11 ya contempla Ridge opcional. T158 dejó bloqueado D10 por covarianza two-way no PSD en el piloto T157; la capacidad predictiva se planteó como vía complementaria, con prioridad en robustez y simplicidad. No se cambian D10 ni los resultados existentes.
- Decisión registrada (confirmada por el usuario en conversación): objetivo `r_1`; modelos Ridge baseline (`intercepto + news_count`, + FE de empresa si aplica) y baseline+sentimiento (`P`,`N`) por método, LM y FinBERT por separado con mismas claves; split temporal fijo 2010–2015 / 2016–2017 / 2018–2019; lambda por MAE en validación; escalado solo con entrenamiento; reajuste train+val antes de test con purga D11; métricas MAE principal, acierto direccional complementario, mejora absoluta/relativa vs baseline.
- Reglas: features solo disponibles antes de apertura; sin leakage; sin split aleatorio; sin selección por resultado de test; sin comparación directa de magnitudes LM/FinBERT; sin interpretación causal. `r_20/r_1_20` excluidos de esta primera pasada por solapamiento.
- Actualizados maestro 15.26.28, JSON 0.1.122/T159 (huella sección 15 recalculada), AGENTS y este diario. Sin ejecución de modelos, sin cambios de código, sin descargas, sin publicación operativa ni mutación de la revisión DuckDB activa. Pendiente: configuración concreta aprobada sobre insumos T144 congelados y ejecución cuando corresponda.

## T160 - D10: ajuste PSD documentado para covarianza two-way

- Fecha: 23 de noviembre de 2026. Herramienta: OpenCode (GPT-5.4 mini). Petición literal: «adelante con los cambios, resuelve d10» y confirmación de la recomendación opción B. Alcance: diagnóstico y corrección técnica/methodológica documentada de D10, sin ejecución sobre datos reales ni mutación de la revisión activa.
- Diagnóstico en copia temporal de `pruebas/T157/analisis.duckdb` (solo lectura): 6 ajustes (FinBERT/LM × r1/r20/r1_20) con n=1491, k=33, rank 33, 30 empresas, 1080 fechas, `clusters_both==n`. `V_firm`, `V_time`, `V_firm_time` PSD; `V_final` con 15–17 autovalores negativos (min -2.34e-5 a -1.98e-4). `V_firm_time` == HC1 (max abs diff 3.39e-21 en r1). Causa confirmada: resta CGM de muestra finita, no bug.
- Implementación en `backend.py`: `ajustar_covarianza_psd` (clip a 0 + simetría), `contraste_lineal` con `covariance_adjustment` (`none` por defecto mantiene bloqueo; `clip_eigenvalues_to_zero` ajusta y reporta diagnósticos), `analizar_asociaciones` valida/registra el ajuste y convierte no-PSD en `E_MATRIX_SINGULAR` solo con `none`. Plantilla `p10_config.json` incluye el campo explícito.
- Verificación: `py_compile` OK; Ruff `E9,F63,F7,F82,F841,B023` OK; 12 suites internas en verde (incluida `ciencia`, con nuevo test de no-PSD rechazado/ajustado). No se ejecutó aceptación completa ni recorrido real.
- Límites: ajuste numérico de muestra finita; no resuelve solape de ventanas de 20 días ni sustituye decisión metodológica definitiva. Sensibilidad recomendada (cluster empresa + HAC temporal / Driscoll-Kraay) antes del panel definitivo. Actualizados maestro 15.26.29, JSON 0.1.123/T160, AGENTS y diario.

## T161 - Revisión del proyecto y de la covarianza del contraste D10

- Fecha: 23 de noviembre de 2026. Herramienta: Codex con ECC. Petición literal: «Quiero que revises todo el proyecto, especialmente la lógica de la matemática de la parte de la matriz de covarianza, para ver si ha quedado bien arreglado el bloqueante de D10». Se revisó `main` `e092a61`, la decisión T160, la evidencia T157 y el protocolo T144. Se consultaron las referencias primarias de Cameron–Gelbach–Miller y Higham.
- La CLI completó los seis ajustes con la opción B sobre T157 leído sin mutaciones. La opción `none` y el campo omitido bloquearon ambos métodos. Por QR y suma independiente por grupos se cotejaron la covarianza CGM, el término HC1 de intersección, los efectos puntuales, el recorte espectral, la varianza usada y los p-valores de Bonferroni. Los seis contrastes quedaron por encima de 0,05 en el piloto.
- Se verificaron dos matrices distintas en la salida, dependencia del recorte respecto a la empresa omitida y aceptación de una matriz indefinida de escala pequeña por la tolerancia absoluta. La variante de sensibilidad con efectos fijos absorbidos y corrección `k=33` produjo un bloque de pendientes definido positivo en los seis ajustes. Se documentaron la limitación de agrupación en ventanas solapadas, la ausencia de intervalos y el coste de recorrer las filas por cada grupo. Las alternativas quedan como propuestas de la revisión.
- Doce suites y tres grupos de aceptación pasaron. `fuente` necesitó la repetición fuera del sandbox por el error de enlace duro. Aceptación 49/58, nueve parciales. Compilación, Ruff con los selectores históricos y callbacks correctos. Se reprodujeron en copias los problemas de importaciones, publicación y fecha sin hora de T158, y se confirmó que la salida Ridge aún carece de acierto direccional. Se comprobaron las huellas operativas en modo lectura.
- Informe `maestro §16.8` y resultados en `pruebas/T161/`. Actualizados maestro 15.26.30, JSON 0.1.124 y AGENTS. Revisión y documentación técnica. Pendientes la representación inequívoca de la covarianza usada, el tratamiento de sensibilidad para el estudio definitivo y su ejecución con la población T144.

## T162 - Superrevisión del proyecto con correcciones técnicas

- Fecha: 23 de noviembre de 2026. Herramienta: OpenCode con la skill `@superrevision` (tres revisores independientes y revisión directa). Petición literal: «revisa el proyecto con @superrevision». Aclaración del usuario: «Informe + corregir fallos técnicos (Recomendado)», es decir, informe y correcciones inequívocas; las decisiones metodológicas quedan documentadas sin aplicarse. Insumos: `main` `9f4efd9`, maestro, propuesta T144, JSON 0.1.124, diario T158–T161 y matriz V01–V58.
- Pasada 1, seis lentes. Se confirmó que los siete hallazgos abiertos de T158/T161 seguían presentes. Corregidos: los importadores de sesiones y precios ya rechazan un CSV sin filas antes de borrar la revisión previa; la publicación `measurement` exige puntuaciones `ok`/`scored` por `measurement_id` y conserva el padre si faltan; D10 publica `covariance_original`, `covariance_effective` y `covariance_contract`, con la matriz efectiva siempre presente en `contraste_lineal`; el contraste se bloquea con estimación o varianza no finitas; una sesión solo se registra con asignación empresarial aceptada; el cierre de FinBERT registra `duckdb.Error` en vez de silenciarlo; `e2e` e `integracion` no aceptan retornos ausentes; Ridge publica `directional_accuracy_test` por variante según T159. Fuera del código: `.gitignore` excluye logs, bases y registros operativos; eliminada la referencia obsoleta a la versión 0.1.29 del maestro; bloques 7–9 del JSON marcados como históricos ante las decisiones de T154/T159.
- Regresiones añadidas: publicación sin puntuaciones rechazada con el padre activo, invariante `cᵀ V_efectiva c` = varianza del contraste con ajuste PSD, desbordamiento bloqueado y comprobación del acierto direccional desde las predicciones.
- Pasadas 2 y 3: Ruff con selectores históricos, compilación Python 3.14.7 y doce suites internas en verde. Matriz fresca V01–V58 en directorio aislado: 49/58, nueve parciales, salida 2. No se midieron cobertura ni tipado estático; no hubo revisión visual interactiva. Sin escrituras en la revisión activa, bases operativas ni artefactos de `pruebas/`; un manifiesto de diagnóstico creado por accidente al probar la CLI se eliminó.
- Informe `maestro §16.9`. Actualizados maestro 15.26.31, JSON 0.1.125 (huella de la sección 15 recalculada) y AGENTS. Quedan como propuestas no aplicadas, por exigir decisión: tolerancia relativa para PSD, parametrización/absorción de efectos fijos, regla de fecha sin hora (V58), sensibilidad HAC, intervalos D10 y acumulación de covarianza en una pasada. Siguen pendientes la población de 50 empresas y el recorrido científico a escala.

## T163 - Sensibilidad de la covarianza D10 y regla de inferencia

- Fecha: 23 de noviembre de 2026. Herramienta: OpenCode. Petición literal: «adelante con tus recomendaciones», en respuesta a la explicación de que una muestra mayor no garantiza una covarianza definida positiva y a la oferta de sensibilidad numérica. Insumos: seis `matriz_analisis.json` de T161, `analisis.duckdb` de T157 (solo lectura), decisiones T160–T162 y plantilla `p10_config.json`.
- Sensibilidad reconstruida de forma independiente (semilla 42): al 100/75/50 % de las filas y con 30/20/10 empresas, los autovalores negativos persisten en los seis ajustes (de 17 a 12 al reducir filas, de 17 a 5 con diez empresas) y no son monotónicos. El reescalado por `1e-12` confirma que el umbral absoluto `−1e-10` deja de detectarlos; la tolerancia relativa `1e-10·max|λ|` los detecta en las tres escalas. El bloque `P`/`N`/`news_count` con efectos absorbidos y `k=33` es definido positivo en los seis casos. Evidencia en `pruebas/T163/sensibilidad_covarianza.json`.
- Decisión del usuario aplicada: regla preespecificada con contraste principal de efectos absorbidos + two-way sin recorte, sensibilidad con dummy+recorte y con `cluster_firm_hac` (`hac_lags=5`), y `psd_diagnostics` obligatorio. Implementada en `backend.py`: tolerancia relativa y simetría por escala, `fixed_effects="absorb_company"` con `correction_k`, estimador HAC con pesos de Bartlett, diagnósticos y regresión `_verificar_covarianza_t163()`; plantilla `p10_config.json` actualizada sin confirmar.
- Ejecución CLI sobre T157 sin mutar la base: seis ajustes terminaron con cero negativos (mínimo `2,02e−08` a `3,02e−06`); p de Bonferroni 0,864809 en `r_1` y 1,000000 en los horizontes largos, sin rechazo; la HAC duplicó la varianza de `r_1`. Configuraciones, informes y matrices en `pruebas/T163/`.
- Verificación: Ruff con selectores históricos, compilación y doce suites en verde; matriz fresca 49/58 con nueve parciales. Sin cambios en la revisión activa, bases operativas ni base de T157; los productos nuevos quedaron en `pruebas/T163/` y en un directorio aislado del sistema.
- Informe `maestro §16.10`. Actualizados maestro 15.26.32, JSON 0.1.126 (huella recalculada) y AGENTS. Los resultados del piloto son exploratorios; siguen pendientes la población de 50 empresas, los intervalos explícitos, la fecha sin hora y el recorrido a escala.

## T164 - Revisión metodológica de la regla D10

- Fecha: 23 de noviembre de 2026. Herramienta: OpenCode. Petición literal: «quiero que revises esto a nivel metodologico» y, tras los hallazgos, «sí» a registrar T164, fijar 20 rezagos HAC para horizontes largos y añadir notas de transparencia. Insumos: maestro, plantilla `p10_config.json`, informes T161/T163 y evidencia de `pruebas/T161/` y `pruebas/T163/`.
- Verificado: el contraste es `0,01(β_P + β_N)` conforme a la sección 8 del maestro; absorber efectos preserva los coeficientes a ocho decimales y reproduce la varianza del bloque original sin recortar (`3,97e−10` frente a `4,30e−10` con dummies y recorte en FinBERT `r_1`). Con 5, 20 y 40 rezagos HAC los p ajustados del piloto permanecen en 1,000000; la varianza de `r_20` sube cerca de un 20 % al pasar a 20 rezagos.
- Correcciones: `hac_lags_long=20` para `r_20`/`r_1_20` (5 para `r_1`), con validación y registro del valor efectivo por objetivo y regresión en `_verificar_covarianza_t163()`; plantilla actualizada. Se recalculó `sensibilidad_covarianza.json`, que en T163 había empleado por error `(+0,01, −0,01)` en lugar de la suma; los recuentos de autovalores no cambiaron. Se regeneraron la configuración y los informes HAC de `pruebas/T163/` con la regla vigente.
- Documentado: preespecificación posterior a los pilotos, justificación de `k=33`, condición de signos esperados (`expected_signs`), primacía del contraste principal sobre las sensibilidades, carácter numérico de la tolerancia PSD y uso exclusivo de la desmedia en inferencia, no en Ridge. Quedan pendientes el cotejo del HAC con una implementación canónica de Driscoll–Kraay y una sensibilidad con críticos `t(G−1)` o bootstrap wild.
- Informe `maestro §16.11`; nota de actualización en `maestro §16.10`. Actualizados maestro 15.26.33, JSON 0.1.127 (huella recalculada) y AGENTS. Ruff, compilación y doce suites en verde; aceptación 49/58 con nueve parciales. Sin escrituras en bases operativas ni en la base del piloto.

## T165 - Cierre metodológico: HAC canónico y críticos por clúster

- Fecha: 23 de noviembre de 2026. Herramienta: OpenCode. Petición literal: «adelante» a los dos hallazgos pendientes de T164. Insumos: tres DGP sintéticos, `linearmodels 7.1`, `scipy.stats.t` en entornos efímeros de verificación y la base del piloto T157 en solo lectura.
- Cotejo HAC: en tres diseños (8×60 con 5 rezagos, 12×40 con 10, 6×80 con 20), los coeficientes del backend y de `PanelOLS(cov_type=kernel, kernel=bartlett)` coinciden dentro de 3,3e−16 y el ratio entre covarianzas es constante elemento a elemento (desviación máxima 7,8e−13). La relación es `cov_backend = cov_DK × [G/(G−1)] × [(n−1)/n]`: el factor adicional es la corrección conservadora de muestra finita del backend. Evidencia en `pruebas/T165/dk_comparacion.json`.
- Críticos `t(G−1)`: implementados con fracción continua de beta incompleta sin añadir dependencias al software; `_p_t_bilateral` coincide con SciPy a 12 decimales en cinco contrastes. `contraste_lineal` acepta `reference_distribution="t_clusters"` y `df_clusters=min(G_empresa,G_fecha)−1`, publicados en `psd_diagnostics`. Nueva plantilla `p10_t_config.json` y regresiones en `_verificar_metodo_t165()`.
- Aplicación al piloto con `t(29)`: p ajustados 0,891100 en `r_1` y 1,000000 en los horizontes largos; sin rechazo. Configuración e informe en `pruebas/T165/`. No se mutaron bases operativas ni la base de T157.
- Informe `maestro §16.12`. Actualizados maestro 15.26.34, JSON 0.1.128 (huella recalculada) y AGENTS. Ruff, compilación, doce suites, callbacks de interfaz y aceptación 49/58 con nueve parciales, todo verificado. La regla de inferencia queda completa; siguen pendientes la población definitiva, los intervalos explícitos, V58 y el recorrido a escala.

## T166 - Revisión técnica con Superpowers

- Fecha 24 de noviembre de 2026. Herramienta Codex con el plugin Superpowers. Petición literal «revisa el proyecto con [@Superpowers](plugin://superpowers@openai-curated-remote)». Se interpretó como una revisión con informe y registro, con las correcciones pendientes de aplicar.
- Insumos y alcance. Código en `main` `273dc7e`, con foco en los cambios desde `6dad7da`, maestro T165, JSON 0.1.128, protocolo T144 aprobado en T154, decisiones D10 y D11, matrices T163 y piloto T157. Tres revisores independientes examinaron inferencia, integridad de datos y Ridge/interfaz. Se reprodujeron los efectos en fixtures aislados y se consultó el piloto en modo lectura.
- Resultado. HAC depende del orden de las filas en un panel no balanceado. El cotejo con `linearmodels 7.1` recupera la equivalencia de T165 al ordenar fechas. La varianza HAC de `r_20` del piloto FinBERT baja un 9,3 % al reordenar las fechas observadas y los tres p ajustados permanecen en 1. La publicación desde una copia con WAL omitió una cotización confirmada. Se reprodujeron además fallos en las guardas de medición/panel, importaciones vacías o truncadas, consistencia del panel, purga y periodo de Ridge, e informes de D10.
- Comprobaciones. Compilación de ambos archivos y callbacks de interfaz con Python 3.14.7, más Ruff 0.16.6 con los selectores históricos. DuckDB 2.0.0 y NumPy 2.5.5. Aceptación fresca con 49/58, nueve parciales y salida 2. Once suites y tres grupos pasan en sandbox. `fuente` pasó fuera del sandbox después de reproducir WinError 5 en un enlace duro mínimo. No se hizo revisión visual interactiva ni se ejecutó el recorrido científico definitivo.
- Archivos. Informe `maestro §16.13`, maestro 15.26.35, JSON 0.1.129 con la huella de la sección 15, `AGENTS.md` y este diario. Evidencia local en `pruebas/T166/`. Sin cambios en los dos archivos de software, publicaciones, bases operativas ni datos de origen. Pendientes las correcciones, la población de 50 empresas, los insumos congelados y el recorrido a escala.

## T167 - Corrección de los hallazgos de Superpowers

- Fecha 24 de noviembre de 2026. Herramienta Codex con Superpowers. Petición literal «arregla todo, commit y push». Alcance de implementación y validación: hallazgos reproducidos en T166 y publicación de la corrección en la rama actual.
- Insumos: `main` en `273dc7e`, revisión T166, protocolo T144/T154, decisiones D10 y D11, suites internas y piloto T157 en solo lectura.
- Acciones. HAC cronológico en la rejilla XNYS, diagnóstico del bloqueo PSD y distribución de referencia correctos. Copias DuckDB protegidas por lectura compartida y guarda de WAL, validación de mediciones y huellas de paneles antes de activar. Importaciones con validación de ancho, cobertura y cardinalidad efectiva, y panel con instantánea transaccional. Informes de panel y cobertura preparados antes del commit y publicados después. Ridge purga según las aperturas de calendario y valida el protocolo T159 para `study`. Diálogos de consulta y exportación multimétodo.
- Revisión final independiente. Añadidas regresiones de terminación abrupta antes del commit, fallo del movimiento del informe tras el commit, desbordamiento en el contraste por CLI y opciones incompatibles con T159 en `study`. Los JSON de bloqueo registran valores no finitos como nulos. Se preserva la ruta provisional si el movimiento del informe falla después de confirmar DuckDB.
- Comprobaciones. Regresiones para panel no balanceado y bloqueo PSD en la CLI, cierre abrupto DuckDB con recuperación posterior, mediciones huérfanas y sin vínculos, panel obsoleto, CSV vacíos o truncados, cancelación, cambio concurrente de precio y frontera Ridge con etiquetas ausentes. Con Python 3.14.7, DuckDB 2.0.0 y NumPy 2.5.5, pasaron las doce suites y tres grupos de aceptación fuera del sandbox. Estado `incomplete`, salida 2, 49/58 acreditados, nueve parciales históricos. Ruff 0.16.6 con selectores históricos, compilación, callbacks e inicialización de ventana correctos, con aviso de renderizado de respaldo de CustomTkinter.
- Piloto T157. HAC FinBERT a 20 sesiones con varianza 2,4535433e−8 y sin rechazo tras Bonferroni en los tres horizontes. Ridge `r_1` reproduce las predicciones y el MAE archivados con 348 observaciones de prueba. Pasan las guardas nuevas sobre ambos paneles y mediciones del piloto en solo lectura.
- Archivos. `software/backend.py`, `software/frontend.py`, maestro 15.26.36, JSON 0.1.130, instrucciones, diario e informe de T166. Evidencia local en `pruebas/T167/`. Sin descargas ni cambios en datos operativos. Permanecen pendientes la población de 50 empresas, V58, los intervalos explícitos y el recorrido a escala.

## T168 - Recorrido del FNSPID completo

- Fecha 24 de noviembre de 2026. Herramienta Codex. Petición literal «adelante con el siguiente paso, vamos con el flujo completo y la interpretacion posterior de los datos.hacemos la prueba con fnspid completo».
- Insumos. Auditoría completa T088, borrador de tratamientos existente, catálogo histórico, protocolo T144/T154, D05, D10 y D11. Copiados los artefactos de T088 al espacio de T168 y relocalizadas las rutas del manifiesto con referencia y huella del manifiesto original. SHA256 de `datos/All_external.csv` comprobada contra su procedencia.
- Ejecución. Iniciada la simulación de 13.057.514 registros en la copia aislada. La resolución Qwen usa lotes acotados y conserva el orden y la publicación atómica de las propuestas. El SQLite de la simulación guarda sus tablas temporales en disco. La configuración concreta del estudio se fijará con los 50 instrumentos, su cobertura y las huellas de los insumos, antes de examinar resultados.
- Comprobaciones iniciales. Qwen3-1.7B cargado con CUDA. Pasaron las suites `tratamientos`, `integracion`, `limpieza` y `duckdb`, junto con Ruff (selectores históricos). En una regresión sintética de 600 filas se verificaron orden, mezcla de vínculos, recuentos y SHA256 al cruzar la frontera de lote. Consulta de solo lectura del índice: 10.198.884 registros de fechas civiles 2010–2019, 3.039.840 con ticker original. Prueba de conectividad al proveedor de precios: Yahoo devolvió 2.578 filas para SPY entre diciembre de 2009 y febrero de 2020. Exportación e importación XNYS probadas en una copia de T156. Clasificación por empresa e instrumento y desempate probados en solo lectura sobre T157. Se identificaron por huella el diccionario LM, el FinBERT local y los datos de SPY del piloto. Una muestra aleatoria de ingeniería de 20.000 ordinales del índice (semilla 42) detectó 271 consultas ambiguas, que extrapolan aproximadamente 177.000 consultas para planificar la duración.
- Evidencias. `pruebas/T168/`, `software/backend.py`, maestro 15.26.37 y JSON 0.1.131. Estado en curso. La continuación de calendario y clasificación queda encadenada a una publicación aislada exitosa. Faltan el control de calidad completo, carga, calendario, población, precios, modelado e interpretación sobre el corpus definitivo.

## T169 - Verificación anticipada de cotizaciones piloto

- Fecha 24 de noviembre de 2026. Herramienta Codex. Petición literal «vamos adelantando cosas». Alcance técnico acordado por contexto: verificar precios que podrían reutilizarse y preparar la revisión de empresas mientras avanza T168.
- Insumos. Respuestas JSON y CSV históricos de Yahoo de T154/T157, manifiestos de adquisición, precios canónicos de T157 y catálogo histórico. Se cotejaron huellas, símbolo, moneda, clase, calendario XNYS, unicidad y consistencia OHLC. Se reprodujeron las 30 series canónicas desde los CSV históricos.
- Resultado. De 43 instrumentos o intentos, 37 acciones y SPY tienen 2.578 sesiones verificadas cada uno. ACN y AAL conservan el descarte del piloto; ABBV y ZTS quedan bajo el 95 % de cobertura; ABMD carece de serie. El cierre ajustado de AAPL, JNJ, MSFT y SPY difiere ligeramente entre el JSON archivado y el CSV histórico, con un máximo de 0,000214 USD. El derivado de trabajo usa exclusivamente los JSON para el ajuste, con ambas huellas y diferencias conservadas en el inventario.
- Comprobaciones. Las 97.964 filas se importaron en DuckDB aislada y se cotejaron por instrumento y clase. Ruff superó los selectores históricos en el guion local. T168 seguía en vinculación empresarial durante la comprobación.
- Archivos. Inventario y derivado, guion local, comprobación de importación y ficha de verificación en `pruebas/T169/`; maestro 15.26.38, JSON 0.1.132 e instrucciones. Sin descarga nueva ni cambio del software de producción. Pendiente cruzar el inventario con la clasificación y verificar las 50 empresas definitivas.

## T170 - Verificación y apagado al terminar T168

- Fecha de petición 24 de noviembre de 2026. Herramienta Codex. Petición literal «cuando termine puedes guardar los resultados y apagar el pc?».
- Punto de cierre comunicado al usuario. Terminar el recorrido T168 ya en ejecución hasta la clasificación de candidatas, verificar los archivos guardados y solicitar el apagado normal de Windows. La selección definitiva de 50 empresas y el análisis del estudio quedan para la intervención posterior.
- Estado inicial comprobado. A las 23:24, la vinculación empresarial había alcanzado el ordinal 11.274.266 de 13.057.514. La carga y la continuación del calendario y la clasificación mantenían sus sesiones abiertas. Verificación final y apagado pendientes.
- Hito del 24 de noviembre. Qwen, simulación y normalización completados: 13.042.040 filas admitidas, 15.421 copias exactas y 53 exclusiones de calidad. El primer intento de carga recibió el archivo de informe en lugar de su carpeta. Se corrigió el lanzador local y se usó un contexto nuevo, `carga-reintento`, con los productos guardados. La carga y el calendario siguen pendientes.
- 25 de noviembre. Activada una solicitud temporal de actividad del sistema tras verificar el temporizador de suspensión. La carga estándar seguía operativa. Se comparó una inserción por lotes con el camino estándar sobre 20.000 filas de T156: 1,14 s y 31,61 s, respectivamente, e igualdad de valores en todas las tablas. Se inició `carga-lotes` en un registro aislado con la misma normalización, sin cambiar `backend.py` ni la huella del plan. Se conservó el intento estándar como respaldo.
- Hito de las 03:04 del 25 de noviembre. Publicada y verificada la revisión por lotes `d5f4f21690c848999577a33368948427`, con 13.042.040 noticias y 3.752.275 vínculos, sin WAL pendiente. La carga estándar redundante se detuvo tras verificar el resultado por lotes. Su manifiesto de intento conserva el estado previo a la interrupción y carece de publicación. El calendario y la clasificación por lotes siguen en marcha.
- Cierre de preparación del 25 de noviembre. Verificadas y guardadas la base publicada, la copia con calendario, la exportación XNYS y ambas clasificaciones por sus huellas y recuentos. Resultado en `pruebas/T168/resultado_preparacion_verificado.json` y clasificación en `pruebas/T168/poblacion-lotes/`. Quedan 7.037 identificadores de empresa y 7.083 pares empresa–instrumento por evaluar conforme al protocolo. La población final y el análisis científico quedan pendientes. Tras guardar esta evidencia se procede a la solicitud de apagado normal.

## T171 - Cierre reproducible de la población del estudio

- Fecha 25 de noviembre de 2026. Herramienta Codex. Petición literal «adelante con esa parte del software». Alcance: recorrido ordenado, evidencia de elegibilidad, cálculo de cobertura y congelación D04/D06.
- Entradas: clasificación T168, calendario XNYS, inventario de precios T169, protocolo T144/T154 y manifiesto de insumos. Se implementaron el comando `cerrar-poblacion`, el informe con motivos, la publicación conjunta de población y precios, y el argumento `--poblacion` del lanzador local. La validación documental consulta los dictámenes y archivos aportados en los expedientes.
- Comprobaciones. Pasaron las suites `poblacion`, `ciencia` e `integracion`, y Ruff con selectores históricos. Se comprobó el 95 % inclusivo, el descarte al 90 %, el bloqueo por una candidata anterior pendiente, el rechazo de una clasificación alterada y la importación en DuckDB del CSV congelado. La CLI leyó la clasificación real de 7.037 identificadores con las cotizaciones T169 y un expediente vacío. Salida 2 con informe de revisión y sin población congelada.
- Archivos. `software/backend.py`, lanzador local T168, evidencia de revisión en `pruebas/T171/` y documentación sincronizada en maestro 15.26.40 y JSON 0.1.135. Pendientes los expedientes verificados, las cotizaciones que falten, la selección real y el análisis.

## T172 - Selección definitiva desde cotizaciones originales

- Fecha 25 de noviembre de 2026. Herramienta Codex. Petición literal «implementa en el backend la seleccion definitiva». Aclaración literal «crea el codigo para que se haga la seleccion definitiva».
- Implementación. El backend acepta originales Yahoo archivados, verifica metadatos, correspondencia de símbolo y huellas, aplica el factor de ajuste y decide cobertura a partir de sus sesiones. Conserva la ordenación, los motivos y el bloqueo por expediente anterior pendiente de T171. El ejecutor local exige el informe de cierre y comprueba su correspondencia con el manifiesto.
- Ejecutado. Archivo de 44 respuestas Yahoo de 50 solicitudes. Seis peticiones quedaron pendientes. Del cruce por símbolo de estas respuestas y los originales T169 se obtuvieron 70 series de entrada, incluido SPY. Entre las primeras 50, 42 alcanzan el mínimo de precios utilizables en este ensayo. La CLI leyó 7.037 identificadores y generó informe bloqueado, con los expedientes históricos aún vacíos.
- Comprobaciones. Suite población para los modos CSV y originales, selección idéntica, ajuste de apertura y cierre y rechazo de manifiesto manipulado. Suites ciencia e integración y Ruff histórico. Evidencias locales en `pruebas/T172/`. Cambios en `software/backend.py`, el ejecutor local y documentación sincronizada en maestro 15.26.41 y JSON 0.1.136. Pendientes el cierre empírico y el análisis definitivo.

## T173 - Población real FNSPID congelada

- Fecha 25 de noviembre de 2026. Herramienta Codex. Petición literal «continua». Finalidad de la intervención: aplicar el selector T172 a los datos completos de T168 conforme a T144/T154.
- Ejecutado. Se archivaron 67 registros de presentaciones SEC y se cotejaron portadas e informes de emisores. Se cerraron 65 expedientes y se prepararon 76 series de entrada de Yahoo, incluido SPY. Se documentaron cambios de ticker, reorganizaciones, exclusiones por domicilio, clase de instrumento y precios. Para Nordstrom se usaron la retirada oficial y las respuestas 404 de los dos hosts para documentar la indisponibilidad en Yahoo. Los dictámenes de Broadcom y Baker Hughes recogen la fecha de inicio del instrumento estadounidense y la distinción entre BHI y la serie del nuevo emisor, respectivamente.
- Resultado. El cierre real leyó 7.037 identificadores, revisó 61, excluyó 11 y congeló las primeras 50 elegibles en `pruebas/T173/cierre-validado/`. El corte fue DUK. El lector del backend validó la huella de la población y la lista del informe. Se comprobaron las huellas de los insumos, la igualdad de fechas de las 51 series, la ausencia de fechas duplicadas por instrumento y los precios positivos. Quedaron guardadas 131.478 filas de precios. Evidencias y verificación en `pruebas/T173/`. Documentación en maestro 15.26.42 y JSON 0.1.137. Pendiente el análisis definitivo.

## T174 - Revisión del proyecto, lógica, matemáticas y posibles alucinaciones

- Fecha 25 de noviembre de 2026. Herramienta Codex. Petición literal «revisa el proyecto , la logica, las matematicas las posibles alucinaciones».
- Estado e información utilizada. Leídos AGENTS, maestro, diario, JSON, protocolo aprobado y revisiones previas; Git mostraba cambios locales en seguimiento y backend sobre `aa7215a`. Se revisó el árbol actual sin sobrescribirlos. Guías utilizadas: Superpowers de revisión de código y verificación, con tres revisores independientes sobre matemáticas, población y flujo.
- Ejecutado. Revisión de tratamiento, calendario, mediciones, panel, D10, Ridge, publicación y callbacks; inspección de expedientes T173 y reproducción de 131.478 precios desde 51 originales Yahoo. Se confirmaron cinco hallazgos: inmutabilidad eludible tras traslado, acreditación histórica insuficiente de T173, rutas C: congeladas no resolubles desde D:, muestra D10 no común entre métodos y cierre sin cobertura suficiente de SPY. Las afirmaciones históricas no se califican como falsas sin contraste adicional; el problema demostrado es la insuficiencia de evidencia archivada. El cierre se conserva como artefacto técnico pendiente de reacreditación, sin cambiar la población.
- Comprobaciones. Doce suites superadas (contratos, auditoria, tratamientos, duckdb, limpieza, medicion, ciencia, ridge, publicacion, e2e, integracion y poblacion), tres grupos de aceptación, callbacks de interfaz, Ruff y sintaxis. OLS dos vías, Ridge y t(df=1,2) coinciden con fórmulas independientes; semilla sintética 174. Precios: cero discrepancias de ajuste/origen y cero huellas incorrectas; SPY real completo. `fuente` falló en sandbox con E_PUBLISH y uv offline por caché; no se reintentó fuera. El primer fixture matemático en disco falló con WinError 5 y su ejecución escalada fue rechazada por revisión automática; se completó el cotejo del SQL real en memoria sin reintentar esa acción. No se generó una nueva matriz V01–V58 completa.
- Resultado y archivos. Informe `maestro §16.14`, guiones y resultados en `pruebas/T174/`, maestro 15.26.43, JSON 0.1.138 con huella sincronizada y estado en AGENTS. Sin cambios del código de producción, bases reales o productos congelados; sin ejecución de modelos/estudio definitivo, nuevas descargas, commit ni push. Pendientes las correcciones y la reacreditación señaladas en el informe.

## T175 - Acreditación histórica y validación de expedientes

- Fecha de petición 25 de noviembre de 2026. Herramienta Codex. Petición literal «adelante», en respuesta a la propuesta de completar los expedientes históricos de las 61 candidatas, archivar fuentes y pasajes, endurecer el selector y repetir el cierre del punto 2 de T174.
- Estado inicial. Git conserva los cambios locales T168–T174 sobre `aa7215a`. Se leyeron instrucciones y seguimiento antes de editar. Se conservan los expedientes y el cierre T173 como antecedentes; las nuevas adquisiciones y ejecuciones se aíslan en `pruebas/T175/`.
- Trabajo en curso. Descarga y extracción de originales históricos con procedencia y huellas; implementación y regresiones del control de originales/pasajes del selector. La prueba inicial reprodujo que cincuenta expedientes con fichas propias permitían congelar la población; tras la corrección esos expedientes quedan pendientes. Se revisan inclusiones y exclusiones con el mismo criterio de continuidad. Resultado final, validación y sincronización documental pendientes.

- Continuación del 26 de noviembre de 2026. Peticiones literales «como queda el proyecto?» y «adelante con lo que queda pendiente». Se comunicó el estado parcial y se amplió la corrección a los otros hallazgos de T174. Regresiones reproducidas en rojo y verde para la protección tras traslado y SPY; D10 compara ahora las mismas claves de métodos y horizontes y el lanzador construye ambos paneles previamente. Ciencia y población superadas con los cambios correspondientes. El cierre parcial real quedó bloqueado; conserva CI elegible, siete exclusiones y 53 pendientes entre los primeros 61. Inventario documental parcial de 40 documentos para 45 empresas, más casos y fuentes tempranas. Tres agentes se detuvieron por límite de uso. El nuevo intento BHI2009 devolvió404 y se registró, sin inventar descarga. Diario, maestro15.26.44 y JSON0.1.139 sincronizados con estado en curso. Integración histórica, revisión independiente final, comprobaciones globales y cierre definitivo pendientes; no se certifica intervención terminada.
- Avance posterior T175 del 26 de noviembre. Revisión independiente completada sobre los cambios de código; corregida su observación de SHA256 en mayúsculas con regresión de cierre/lectura. Población, publicación y e2e superadas con las correcciones correspondientes. Investigación documental reanudada cuando los agentes estuvieron disponibles de nuevo; aún no hay cierre definitivo ni finalización de la intervención.

## T176 - Criterio de cierre de la población (en curso)

- Fecha de petición 26 de noviembre de 2026. Herramienta OpenCode. Petición literal «ayudame con el criterio de cierre», en continuidad de la valoración crítica del estado T175.
- Insumos consultados: `software/backend.py` (`_validar_expediente_historico` 4502–4639, `leer_poblacion_definitiva` 4642–4680 y `cerrar_poblacion_estudio` 4683–4953), maestro 15.26.43–44 y estado T175. No se han modificado código, datos ni documentación distinta de esta entrada. No hay decisión del usuario aceptada todavía.
- Hallazgo de la lectura del código: `cerrar_poblacion_estudio` degrada a `pending` cualquier candidata con `identity_status` distinto de `pending` cuando su `historical_validation` no está `complete` (líneas 4834–4836) y bloquea el cierre si queda cualquier pendiente anterior al corte (`unresolved_higher_ranked_candidates`, 4895–4899). El bucle se detiene al llegar a 50 elegibles (4892–4893), por lo que solo bloquean las pendientes revisadas antes de ese corte. El propio selector ya permite resolver cada pendiente sin rebajar la política: como elegible con cuatro atributos acreditados (identity, instrument, domicile, continuity) o como descartada con `identity_status="rejected"` y dos atributos (identity, exclusion). Por tanto la vía estricta no exige cambiar el código.
- Propuesta de la IA (sin aceptar): (A) mantener la regla y resolver por orden cada pendiente como elegible o descarte documentado, conservando 50 empresas; (B) preespecificar un presupuesto de investigación y, agotado, permitir pendientes no resueltas como «omitidas» con registro y sesgo declarado, manteniendo 50; (C) aceptar N<50 solo como último recurso, con revisión de potencia y del crítico `t(G−1)`. Queda descartada la relajación a fichas propias o snapshots actuales, que reproduciría el hallazgo 2 de T174.
- Decisión del usuario aceptada el 26 de noviembre de 2026: opción A. Se mantiene la regla vigente sin cambios de código; cada candidata pendiente se resuelve por orden de clasificación como elegible (cuatro atributos acreditados) o como descarte documentado (`identity_status="rejected"`, identidad y causa), conservando el requisito de 50 empresas y la política `archived_passages_v1`. No se acepta la omisión de pendientes ni la reducción de N. La elección queda preespecificada antes de examinar asociaciones bursátiles. Al no cambiar alcance, datos, método ni especificaciones, el maestro 15.26.43–44 y el JSON 0.1.139 siguen vigentes y no requieren nueva versión documental.
- Plan de ejecución propuesto: (1) inventariar las 53 pendientes con su motivo exacto en el informe `revision_poblacion.json` de `pruebas/T175/cierre-parcial/`; (2) resolver cada una en estricto orden de rango, empezando por las que no tienen original en el inventario parcial de 40 documentos para 45 empresas; (3) para cada elegible, completar los cuatro atributos con pasajes literales reproducibles y periodo 2010–2019, y para cada descarte, los dos atributos y su causa; (4) repetir `cerrar-poblacion` en directorio nuevo sin sobrescribir T173, verificando que `leer_poblacion_definitiva` acepte el manifiesto y que SPY supere el 95 % de cobertura; (5) detenerse en la candidata donde aparezca la elegible número 50. Limitación: `pruebas/` y `datos/` no están presentes en esta copia de trabajo, por lo que la ejecución debe realizarse en el entorno que conserva esos artefactos.
- Trabajo ejecutado: creada `maestro §16.16` en la raíz del proyecto. Documenta la estructura exacta del JSON de expedientes, los campos de una candidata, el esquema de `historical_review`, los atributos exigidos para elegibles y descartes, las reglas de extracción de pasajes de `archived_passages_v1`, dos plantillas completas, los códigos de error del validador, las reglas de lectura preespecificadas, el flujo por candidata y una tabla de seguimiento. Se elaboró leyendo `_validar_expediente_historico`, `cerrar_poblacion_estudio`, `leer_poblacion_definitiva` y el fixture válido de `_verificar_cierre_poblacion`; los siete bloques JSON de la guía se comprobaron sintácticamente. Es documentación de trabajo: no modifica `software/`, los datos ni las especificaciones, por lo que no procede cambio de versión del JSON técnico.
- Continuación del 26 de noviembre de 2026. Petición literal «adelante» para implementar el prevalidador. Se siguió TDD: primero se añadieron aserciones al fixture de `_verificar_cierre_poblacion`, que fallaron con `NameError: verificar_expedientes`; después se implementó `verificar_expedientes` y el subcomando `verificar-expedientes` en `software/backend.py`. El preflighter reutiliza `_validar_expediente_historico`, comprueba huellas de originales, estado de identidad, evidencia de identidad, domicilio, clase de instrumento, ticker histórico y continuidad, y emite un informe con `counts`, `candidates[id].status`, `missing` y `errors`. No abre DuckDB, no lee precios ni depende de `transformers`, y declara explícitamente que no sustituye a `cerrar-poblacion`.
- Regresiones añadidas: caso válido con 51 inclusiones y 1 descarte, pasaje inventado, SHA256 en mayúsculas, ausencia de `identity_evidence`, domicilio vacío, expediente no objeto y reconstrucción del fixture tras cada caso. Las tres últimas revelaron falsos verdes y se corrigieron antes de pasar la suite: contar el expediente inválido como pendiente, exigir `identity_evidence` y distinguir domicilio/clase vacíos de un descarte legítimo.
- Validación de esta intervención: `poblacion` en verde; smoke real de la CLI con un expediente sintético y un HTML archivado devolvió `status=complete`, `counts={'ready_to_include': 1, ...}` y código 0; `py_compile` de los dos archivos y `ruff check --select E9,F63,F7,F82` sin hallazgos. Las once suites ejecutables con `duckdb` siguen en verde. Ruff completo muestra 16 avisos de estilo preexistentes (lambdas en pruebas y una sentencia con punto y coma), no introducidos ni corregidos aquí. Sin datos reales, commit ni push.
- Sincronización documental: ampliada `maestro §16.16` con el apartado 11 de uso del prevalidador; añadido el maestro 15.26.45 y actualizado el JSON a 0.1.140 con la huella recalculada de la sección 15. El cambio es de herramienta de verificación y registro de estado, no de regla científica: la opción A y la política `archived_passages_v1` permanecen intactas.
- Comprobaciones ejecutadas en esta copia sin datos reales. `uv` no pudo crear el entorno declarado (no hay intérprete 3.14.7 ni acceso offline a `duckdb`), por lo que se creó un entorno aislado fuera del proyecto con Python 3.11.14 y `duckdb==2.0.0`, sin modificar dependencias ni archivos de código. Pasaron once suites: `contratos`, `fuente`, `auditoria`, `tratamientos`, `duckdb`, `limpieza`, `ciencia`, `ridge`, `e2e`, `integracion` y `poblacion`. `medicion` no se pudo ejecutar por ausencia de `transformers` en ese entorno. `publicacion` falló en el verificador con «Se ignoró cancelación entre move y commit»: reproducido con un script mínimo que en macOS `TemporaryDirectory` devuelve `/var/folders/...` mientras `Path.resolve()` da `/private/var/folders/...`, de modo que la comparación de rutas del parche `cancel_after_move` (backend.py 4266–4270) no dispara la cancelación; no se encontró indicio de defecto en `publicar_revision_cientifica`. Matriz fresca V01–V58 en `output/runs/90220c18…`: 41 `passed`, 10 `partial` y 7 `not_verified`, coherente con esas dos suites. `git status` mostró únicamente `DIARIO_IA.md` modificado por esta intervención. No se aplicó ninguna corrección de código.

- Continuación posterior del 26 de noviembre de 2026. Petición literal «adelante» para seguir avanzando sin la máquina del proyecto. Se corrigió `_verificar_publicacion_cientifica`: `root = Path(temporary).resolve()` antes de usar la ruta en el parche de cancelación. Causa verificada: en macOS `TemporaryDirectory` entrega `/var/folders/...` y `resolve()` da `/private/var/folders/...`, por lo que la comparación del parche no disparaba. No se modificó `publicar_revision_cientifica`. La suite `publicacion` pasó.
- Para `medicion` se instaló `transformers==4.57.6` solo en el entorno aislado temporal, sin tocar los metadatos PEP 723 ni instalar en el proyecto. La importación cargaba TensorFlow del sistema, compilado contra NumPy 1.x, y chocaba con NumPy 2.4.6 del entorno; ejecutando con `USE_TF=0 TRANSFORMERS_NO_TF=1` la suite pasó. El modelo diminuto se genera localmente con semilla 42; no hubo descarga ni se afirma calidad predictiva.
- Verificación final: trece suites en verde —`contratos`, `fuente`, `auditoria`, `tratamientos`, `duckdb`, `limpieza`, `medicion`, `ciencia`, `ridge`, `publicacion`, `e2e`, `integracion` y `poblacion`—. Matriz fresca `output/runs/a7dc6ace…/aceptacion_V01_V58.json`: 49 `passed`, 9 `partial`, 0 `not_verified`, código de salida 2 previsto por los parciales. Los nueve parciales son V10, V23, V24, V33, V37, V41, V42, V52 y V58, todos por límites ya documentados de verificación visual/manual, procedencias, idempotencia entre ejecuciones distintas o fecha sin hora desde el origen. `py_compile` y `ruff check --select E9,F63,F7,F82` sin hallazgos.
- Sincronización documental adicional: maestro 15.26.46 y JSON 0.1.141 con la huella recalculada de la sección 15. La corrección es de verificador y entorno de prueba, no de método científico ni de política de evidencia. Sin datos reales, commit ni push.

## T177 - Resolución documental de las 53 candidatas pendientes

- Fecha 26 de noviembre de 2026. Herramienta Codex. Petición literal «vamos a resolver las 53 candidatas».
- Información inicial: instrucciones AGENTS, maestro hasta 15.26.46, JSON 0.1.141, diario T175–T176, guía de expedientes T176 y materiales locales T175. Git en `main` actualizado a `b164c57`, con cambios locales previos en maestro y revisión T174 y resumen T175 sin seguimiento; se conservan.
- Trabajo autorizado y en curso: inventariar y contrastar originales y pasajes, completar dictámenes por orden de clasificación conforme a la opción A de T176, verificar expedientes y repetir el cierre en una carpeta nueva. No se modifica la regla de evidencia ni se sobrescriben T173/T175. Resultados, comprobaciones y limitaciones se completarán con lo efectivamente ejecutado.
- Ejecutado. Inventario de los originales y registros T175, adquisición adicional con URLs, respuestas y SHA256 en T177 y redacción de los 53 dictámenes en `dictamenes.json`. Se distinguen originales útiles, índices, respuestas no documentales y fallos 403/404/429; la primera tanda a AnnualReports se interrumpió al comenzar a responder 429 y se continuó con emisores y otros archivos documentales. El inventario detectó una referencia antigua de MSFT-2010 cuyo SHA256 no correspondía al archivo actual; esa referencia no se utilizó para acreditar el periodo y se archivó un 10-K completo distinto. La comparación documental usa los originales históricos, no las fichas propias de T173; las inferencias entre extremos se expresan como tales. Se inspeccionaron visualmente 18 páginas PDF, incluidas portadas con logotipos, formularios conjuntos y evidencia de reorganizaciones.
- Dictámenes específicos. Se reconciliaron el BlackRock histórico con el catálogo posterior mediante documentos 2010/2019 y canje 1:1 de 2024; CMCSA/CMCSK mediante su distinción histórica de clases y anuncio de reclasificación de 2015; BHI/BHGE/BKR mediante el original regulatorio y comunicado de 2010, el 10-K 2016, el canje 1:1 y dividendo especial de 2017 y la declaración de predecessor issuer/cambio de ticker del 10-K 2019. El JSON Yahoo BKR conserva el dividendo de 17,50 USD de 2017-07-05. Se corrige la exclusión provisional BKR de T173; no es una decisión basada en asociaciones del estudio. FB se descarta por IPO en mayo de 2012 y EWJ por naturaleza ETF documentada en 2014. JWN queda acreditada históricamente, pero sus dos respuestas originales Yahoo 404 semánticas y la retirada de cotización documentada sostienen la indisponibilidad en ese proveedor y fecha, sin afirmar inexistencia universal de datos.
- Comprobaciones y resultado. Prevalidador sobre 61: 52 documentaciones de inclusión, nueve descartes documentales, cero pendientes; las 53 pendientes previas tienen dictamen. Selector y lector de población superados en un cierre nuevo: 50 elegibles tras 60 candidatas revisadas y diez exclusiones, sin bloqueos, corte en LLY (60). BKR entra respecto de T173 y DUK queda elegible fuera del corte. Se comprobaron manifiesto y huellas, 131.478 precios de 51 series, 2.578 fechas comunes por serie, apertura/cierre positivos, ausencia de duplicados y SPY completo. Evidencias en `pruebas/T177/prevalidacion.json`, `balance.json`, `verificacion_cierre.json` y `cierre-validado/`.
- Entorno y alcance. Prevalidación con Python 3.11/pypdf 7.1.0; cierre con Python 3.14.7, DuckDB 2.0.0, pypdf 7.1.0 y exchange-calendars 4.11.3 en entorno temporal uv. El intento offline falló por pypdf ausente en caché; se preparó el entorno temporal con red. WinError 5 del sandbox al resolver rutas/usar caché se superó mediante ejecución escalada aprobada. Sin cambios de producción, bases reales u originales anteriores; sin nuevas suites globales, modelos, análisis científico, commit o push. No se presenta la reproducción automática de citas como revisión humana independiente o certificación externa diaria.
- Documentación. `maestro §16.17`, maestro 15.26.47, estado AGENTS y JSON 0.1.142 sincronizados con la sección 15 completa. Resuelta la petición documental y generado el nuevo cierre; quedan pendientes la revisión humana independiente, la validación del recorrido científico y el estudio definitivo.
- Control final guardado en `verificacion_referencias.json`: todas las rutas del manifiesto existen y se volvieron a contrastar 172 referencias de archivos menores de 500 MB, incluidos pesos/configuración FinBERT, LM, precios y originales documentales. La base de 19,75 GB fue verificada por el selector y no se repitió su lectura. Huella de población `ce10d486e004fc2a8ee89c34450292ccc4f0a3c47758df0b556d6aef9167f7b6`; huella normalizada de sección 15 `26f924c9c7d9ecb04ad1324ed04d41d21d71fe9fc8675db5b1272db40ae998a7`. `git diff --check` sin errores; cambios locales previos conservados.

## T178 - Validación del recorrido completo con el cierre T177

- Fecha 27 de noviembre de 2026. Herramienta Codex. Petición literal «vamos con la validacion del recorrido completo».
- Insumos: AGENTS, maestro 15.26.47, JSON 0.1.142, cierre T177, lanzador T168 y código en HEAD 83bc5b9; Git inicialmente limpio.
- Trabajo en curso: verificación nueva de insumos, suites y recorrido científico aislado. Se distinguirá validación técnica de estudio definitivo y revisión humana independiente. Resultados pendientes de ejecución.

- Resultado T178. 27 de noviembre de 2026. Validación técnica nueva: trece suites y tres grupos de aceptación superados, callbacks sin ventana, AST y Ruff histórico correctos. El lector reprodujo T177 y se cotejaron las huellas de base de 19,75 GB, precios, LM y FinBERT. CSV: 131.478 precios positivos/finitos, 51 series con 2.578 fechas comunes, sin duplicados.
- Recorrido aislado completado con 3.977 titulares reales de las 50 empresas y diez años: calendario XNYS, importación de precios, FinBERT y LM, evaluación, dos paneles de 125.800 filas, D10 principal y tres sensibilidades por método, y Ridge con las tres variantes T159. Muestra determinista sin usar sentimiento ni retornos; 498 pares empresa-año en los meses seleccionados, sin rellenar ausencias. Muestra común D10 de 3719 claves. Etapas bloqueadas: {}. Retornos y OLS contrastados independientemente; MAE y acierto direccional reproducidos, claves Ridge disjuntas y guardas de publicación comprobadas con la muestra. Publicación transaccional cubierta por la suite sintética, sin activación operativa de resultados de muestra. No se interpreta esta muestra como resultado del estudio ni precisión frente a etiquetas humanas. Informe `maestro §16.18`, evidencia en `pruebas/T178/`.
- No se modificó el software de producción ni las bases reales. Python 3.14.7 y torch 2.11.0+cpu: el entorno no usa la RTX 5070 Ti. Preparar y verificar CUDA antes del corpus completo; memoria a 13M y recorrido definitivo no acreditados por esta muestra. Revisión humana independiente, ejecución definitiva e interpretación pendientes. Sin nueva matriz V01–V58 completa, revisión visual, commit ni push.
- Corrección del guion de muestra: la exigencia inicial de 500 estratos fue sustituida por registrar los 498 realmente presentes; intento fallido preservado. Contraste de procedencias acotado tras detener la primera consulta de comparación masiva. Sin cambios de producción.

## T179 - Preparación de CUDA para la ejecución completa

- Fecha 27 de noviembre de 2026. Herramienta Codex. Petición literal «prepara cuda para la ejecucion completa».
- Insumos: AGENTS, maestro 15.26.48, diario T178, JSON 0.1.143 y metadatos PEP 723 de ambos puntos de entrada. Git inicialmente limpio en `de9a52f`.
- Trabajo en curso: diagnosticar la resolución CPU de PyTorch, preparar el entorno CUDA compatible y verificar operaciones reales y FinBERT en GPU; no se inicia el corpus completo con esta petición.

- Ejecutado. Fijada la variante CUDA de torch en los metadatos de los dos puntos de entrada, conservando la versión base y las demás dependencias. Índice oficial cu128 explícito para torch, con marcador Windows; instalación en cachés/entornos uv, sin instalación persistente del proyecto ni cambios del controlador. La prueba inicial con solo el índice reutilizó CPU; el pin +cu128 obligó a sustituirla.
- Validación. Verificados Python 3.14.7, torch 2.11.0+cu128, runtime 12.8, RTX 5070 Ti, capacidad 12.0 y arquitectura sm_120, controlador 621.40. Operación matricial real y FinBERT congelado en cuda:0. Lotes 4/32/64/128 sobre 128 titulares, sin cambios de etiqueta frente a CPU. El camino real del backend puntuó los 3.977 titulares T178 en una copia T179, en 17.33 s totales, sin adaptaciones ni alternativa CPU; cero etiquetas distintas respecto de T178 y diferencia máxima de probabilidad 8.5234642e-06. Guarda de publicación correcta, sin activación operativa. Contratos, medición, callbacks, Ruff histórico, AST y TOML superados; no se repitieron suites ajenas al cambio de dependencias.
- Lanzador local T168 preparado con cierre T177 por defecto, metadatos CUDA, comprobación previa y `--verificar-entorno`; probado sin lanzar el corpus. Informe maestro §16.19 y pruebas/T179/. Maestro 15.26.49, AGENTS y JSON 0.1.144 sincronizados. Pendientes RAM a 13M, estudio definitivo y revisión humana. Solo metadatos en software; sin cambios de lógica científica ni commit/push.

## T180 - Comprobación de RAM e inicio de la ejecución completa

- Fecha 27 de noviembre de 2026. Herramienta Codex. Petición literal «comprueba la ram e iniciamos la ejecucion».
- Insumos: AGENTS, maestro 15.26.49, JSON 0.1.144, cierre T177, CUDA T179 y lanzador T168. HEAD de9a52f con cambios T179 pendientes, que se conservan.
- Trabajo en curso: medir recursos y crecimiento real de memoria, resolver bloqueos de escala necesarios y arrancar el estudio autorizado con registros y productos aislados. Resultado pendiente.

- Ejecutado. 27 de noviembre de 2026. Petición de comprobar RAM e iniciar la ejecución. Con 31,06 GiB físicos y aproximadamente 20,1 GiB disponibles, se perfilaron 100.000 noticias reales por reservoir (semilla 42). El camino FinBERT sobre 13.042.040 titulares estima 11,34 GiB de estructuras Python, sin cachés/modelo/temporales/sobrecarga; no es una garantía ni medición de pico completo. Se liberan dos listas `rows` ya consumidas en FinBERT/LM, sin cambiar cálculos. Lanzador aislado T180 con límite DuckDB de 2.000 MB y cuatro hilos, temporales en disco, admisión con estimación × 1,30 + 3 GiB y monitor cada diez segundos; guarda de cancelación cooperativa si la RAM disponible cae por debajo de 1 GiB. No limita de forma dura la RAM Python ni interrumpe inmediatamente consultas en curso.
- Arranque y comprobaciones. Contratos, medición, ciencia y Ridge superados con ese presupuesto; AST y Ruff histórico correctos. Se inicia el estudio con cierre T177, CUDA T179 y configuraciones científicas vigentes, en segundo plano desde 2026-11-27T10:24:48.809597+01:00; PID Python inicial 21564. Estado al registrar: running, etapa preflight; consultar el estado vivo en pruebas/T180/ejecucion.json. Se conservan insumos anteriores y código capturado por SHA256 y copia, con Git sucio documentado. Informe `maestro §16.20`, productos en `pruebas/T180/estudio/`, progreso/RAM/logs en T180. No se afirma estudio terminado ni cabida a escala ya acreditada; validación final, revisión humana e interpretación pendientes. Sin commit ni push.
- Archivos: backend (solo dos liberaciones de listas ya consumidas), lanzador y utilidades locales T180, informe maestro §16.20, AGENTS, maestro 15.26.50 y JSON 0.1.145. El proceso sigue en curso; sus resultados se completarán con lo realmente observado.

- Comprobación posterior de arranque (2026-11-27T10:28:51.092419+01:00). Estado vivo running, etapa base-precios, PID 21564. Se superó el preflight documental/de huellas antes de entrar en base-precios. RAM disponible observada 19.29 GiB; pico residente del proceso hasta ese momento 0.85 GiB. Esto no acredita aún el pico de la inferencia completa.

## T181 - Identificación y tratamiento de titulares sin tokens FinBERT

- Fecha 27 de noviembre de 2026. Herramienta Codex. Petición literal «Vale, identifica ese titular y trata de resolver ese tratamiento integrado en el código».
- Insumos: AGENTS, maestro 15.26.50, JSON 0.1.145, fallo T180 a 3.680.199/13.042.040 titulares, modelo/tokenizador congelados y cambios previos T179/T180 conservados en Git sobre de9a52f.
- Trabajo en curso: identificar los originales causantes, integrar un estado no puntuable trazable sin etiqueta neutral artificial, comprobar cobertura/publicación/panel y regresiones. No se considera guardada la inferencia incompleta T180; su temporal se retiró al fallar.

- Identificación y alcance. 27 de noviembre de 2026. T180 abortó a las 10:58 Europe/Madrid con 3.680.199/13.042.040 noticias porque un texto producía cero tokens de contenido. No fue un bloqueo de RAM y no quedó medición final. El error no persistió el ID del primer elemento; se identificaron cinco originales que reproducen la condición, compuestos exclusivamente de DEL U+007F, sin vínculos aceptados, con ordinales 4.593.676, 4.599.403, 5.760.503, 6.355.716 y 6.621.680. Tokenizador congelado: todos dan cero IDs sin tokens especiales. La búsqueda por clase Unicode no equivale a tokenizar exhaustivamente el corpus.
- Implementado. Backend integra la política `zero_content_tokens_v1`: noticias conservadas, sin etiqueta ni probabilidad artificial; registro por noticia/medición en `sentiment_unscored_titles`, motivo `title_zero_content_tokens`, cero tokens y SHA256 del texto fuente. Proyecciones empresariales hipotéticas con status not_scored y campos de puntuación nulos. Lotes vacíos de contenido no llaman al modelo; lotes mixtos, cache, progreso y reintentos se mantienen. Consulta, CSV, frontend, cobertura y publicación incorporan el estado, comprueban trazabilidad y distinguen ausencias no explicadas. Compatible con bases antiguas; nueva tabla como extensión de medición permitida en publicación. El panel conserva score_gap y D10 la muestra común; no cambia T177 ni el tratamiento científico de las entradas válidas.
- Validación. Regresión roja/verde; trece suites, tres grupos complementarios, callbacks, AST y Ruff histórico superados. Prueba real CUDA con 3.982 titulares: 3.977 puntuados y cinco no puntuables con procedencia, exportación completa y cero errores de proyección. Dos paneles con las mismas 3.719 claves comunes de T178; etiquetas y probabilidades normales iguales a T179. Detalles y limitaciones en `maestro §16.21` y pruebas/T181/.
- Reinicio. Intento nuevo iniciado de cero el 2026-11-27T11:47:28.994791+01:00, PID Python inicial 11636, con T177, CUDA y guardas RAM de T180; estado al registrar running, etapa preflight. Estado vivo en pruebas/T181/ejecucion.json, productos en pruebas/T181/estudio/. T180 y originales se conservan; estudio definitivo/revisión pendientes, sin nueva matriz V01–V58 completa, commit ni push.
- Archivos: backend y frontend, informe maestro §16.21, maestro 15.26.51, AGENTS y JSON 0.1.146; guiones/evidencias locales T181. La regla no convierte textos corruptos en neutrales. Reinicio autorizado por la continuación del recorrido iniciado T180; sin sobrescribir el intento fallido ni recuperar su inferencia en memoria.

## T182 - Robustez del seguimiento y avisos de progreso

- Fecha 27 de noviembre de 2026. Herramienta Codex. Petición literal «Perfecto, ¿podrías informarme cada quince minutos del progreso?»; continuación del estudio completo autorizado T180/T181.
- Al comprobar el proceso durante el seguimiento se detectó que T181 abortó a las 12:12 Europe/Madrid, con 583.298 titulares, por WinError 5 al reemplazar ejecucion.json desde el callback de progreso. No fue un fallo del cálculo científico ni de RAM. Se informó de inmediato al usuario.
- Trabajo en curso: desacoplar fallos de telemetría del cálculo, reproducir bloqueo de archivo y concurrencia en Windows, y reiniciar en un intento nuevo. T181 y todos los cambios previos se conservan.

- Corrección y validación. 27 de noviembre de 2026. T181 abortó a las 12:12 Europe/Madrid, con 583.298 titulares, por WinError 5 al reemplazar ejecucion.json desde el callback de progreso. No fue un fallo de inferencia ni RAM. Se conserva el intento fallido. El módulo local de recursos T182 limita instantáneas a una por segundo, reintenta escrituras acotadamente y evita propagar fallos de telemetría al cálculo; guarda en memoria el avance y registra avisos/errores. La guarda de RAM precede al registro y no depende de que este se pueda escribir.
- Resultado de la intervención. Regresión roja/verde, bloqueo real con handle Windows, recuperación posterior y estrés de 300 actualizaciones/4.620 lecturas concurrentes: cero JSON corruptos, 245 errores tolerados. Sin cambios en los dos archivos de producción ni repetición de sus suites T181. Estudio reiniciado de cero en T182 desde 2026-11-27T11:16:16.183202+00:00 UTC, PID inicial 14624; estado vivo en pruebas/T182/ejecucion.json. Se conserva CUDA, T177 y la configuración científica. Informe maestro §16.22; seguimiento solicitado cada quince minutos en el chat activo, sin automatización de este trabajo concreto. Resultado definitivo y revisión pendientes, sin commit ni push.
- Resultado final (28 de noviembre de 2026). T182 falló a las 2026-11-28T04:42:12.858727+00:00 UTC al confirmar la transacción FinBERT, tras inferir las 13.042.040 noticias. DuckDB alcanzó su límite interno de 1,8 GiB al intentar fijar un bloque de 256 KiB; quedaban 9.200.435.200 bytes de RAM física disponibles, por lo que no fue falta de RAM del equipo. El traceback termina en `software/backend.py:2434`, `_puntuar_copia_finbert`. No se generó manifiesto/resultado final ni comenzaron LM o análisis; no se certifica que la transacción de puntuaciones quedara guardada. Se conservan intento y registros. Dos fallos de telemetría WinError 5 quedaron registrados, pero el JSON final se escribió y no fueron la causa de aborto. No se modificó código ni se reinició el estudio. El usuario autorizó apagar el equipo cinco minutos después de terminar incluso ante fallo; primero se registró este resultado y luego se inició el plazo. Resultado definitivo y revisión independiente pendientes.
- Archivos: utilidades locales y evidencia T182, informe maestro §16.22, maestro 15.26.53 actualizado, AGENTS y JSON técnico 0.1.148. Backend y frontend permanecen como en T181. Sin commit ni push.


## T183 - Recuperación FinBERT y escritura masiva

- Fecha 28 de noviembre de 2026. Herramienta Codex. Petición literal «adelante con la solucion propuesta, que se cree un archivo temporal que en caso de interrupcion se pueda retomar y otro metodo de escritura mas rapido».
- Implementación en curso: caché SQLite transaccional por texto/modelo/código, conservada fuera de la copia descartable; carga CSV masiva por bloques. Validación y documentación final pendientes.

- Ejecutado: La carga usa CSV y COPY de DuckDB por bloques de 10.000 noticias en vez de INSERT por fila, confirmando cada tabla del bloque en la copia provisional. Si falla la carga se descarta esa copia y se reconstruye desde el temporal; los avances de carga DuckDB no se reanudan directamente. La publicación y validaciones finales continúan siendo obligatorias. El progreso distingue recuperación, inferencia, guardado y validación. No cambia el límite de memoria del lanzador. Persisten las estructuras completas de noticias/resultados en RAM: su reducción a streaming queda pendiente. SQLite por lote añade coste de durabilidad; la mejora de velocidad a 13M no está medida.

Suite medicion superada con modelo diminuto local, incluidos no puntuables, carga masiva e interrupción deliberada durante guardado seguida de recuperación con forward del modelo prohibido y comparación de probabilidades. No se reinició el estudio completo. T182 no tenía este temporal y su inferencia perdida no se recupera. Para reanudar, repetir la operación con la misma carpeta de salida; si ya existe sentimiento.duckdb completo se mantiene el rechazo de sobrescritura. Revisión científica independiente y ejecución definitiva pendientes.


- Archivos: backend.py (implementación y regresión interna), AGENTS, maestro y JSON 0.1.149. Primera ejecución uv bloqueada por permisos de caché; suite ejecutada con elevación. Sin reinicio completo ni commit/push.


## T184 - Nuevo recorrido completo con recuperación FinBERT

- Fecha 28 de noviembre de 2026. Herramienta Codex. Petición literal «podemos correr de nuevo e2e con los 13.000.000 de noticias».
- Preparado intento aislado pruebas/T184 con cierre T177, CUDA, guardas RAM y código T183 capturado. Sin sobrescribir T180–T183. Arranque y validación de recursos en curso.

- Arranque observado: 28 de noviembre de 2026. Petición de repetir e2e con el corpus completo. Iniciado intento aislado en pruebas/T184 a 2026-11-28T09:03:30.945772+00:00 UTC, PID Python 18368, con código T183 capturado, cierre T177, 13.042.040 noticias y 50 empresas. CUDA verificada de nuevo: torch 2.11.0+cu128, runtime 12.8 y RTX 5070 Ti con operación real. RAM inicial disponible 18090323968 bytes frente a admisión de 19050245918 bytes; disco D con aproximadamente 2.885 GiB libres. Mantiene presupuesto DuckDB 2GB decimales y cuatro hilos, guarda de RAM y telemetría resistente T182. Temporal recuperable T183 en carpeta de etapa finbert. Estado al registrar running/preflight; no acredita finalización ni rendimiento a escala. Estado vivo y logs en pruebas/T184; intentos anteriores conservados. Resultado, validación final y revisión independiente pendientes.
- Sin cambios de producción ni repetición de suites: medicion y recuperación T183 ya superadas. No se certifica resultado definitivo. Documentación y JSON 0.1.150 sincronizados.

- Cierre observado: 28 de noviembre de 2026. T184 terminó a las 10:32:31 UTC (11:32:31 Europe/Madrid), status failed/E_CANCELLED, con 1.218.352/13.042.040 noticias. La guarda de RAM activó cancelación al caer la disponibilidad a 532.787.200 bytes (508 MiB); no se atribuye a DuckDB. Pico residente 10.924.535.808 bytes. Temporal SQLite conservado, tamaño observado 93.872.128 bytes; comprobación de integridad en curso. No hay medición final ni análisis. No se relanza automáticamente; investigar consumo global de memoria antes de reanudar con la caché T183. Seguimiento cambiado a treinta minutos por petición literal «revisalo cada 30 minutos»; fallo comunicado al detectarlo. Se conserva autorización previa de apagado tras registrar fallo y esperar cinco minutos.


## T185 - FinBERT por bloques y recuperación T184

- 28 de noviembre de 2026. Codex. Petición literal «adelante con la propuesta de mejora y despues retomamos donde se quedo por el error». Implementación y validación en curso; conservar T184 y verificar su caché antes de migrarla.

- Implementado y comprobado: 28 de noviembre de 2026. Autorizada mejora de memoria y continuación desde T184. FinBERT lee news con cursor independiente y fetchmany(10000); resuelve asignaciones del bloque, recupera o infiere sus textos, confirma la caché SQLite y carga CSV/COPY antes del bloque siguiente. Diccionarios de noticias, textos y resultados se limitan al bloque; el cómputo de textos únicos usa tabla temporal SQLite. La fila measurements se añade tras completar todos los bloques. Se mantienen revisión del modelo, tokenización/truncamiento a 512, etiquetas y política de no puntuables. La identidad de medición nueva refleja el SHA256 de código nuevo.

Suite medicion superada dos veces durante el cambio, con modelo diminuto local, no puntuables, comparación de probabilidades y recuperación tras interrupción con inferencia prohibida. No es una medición de pico RAM a escala completa. Las etapas posteriores, incluido LM, conservan su implementación previa y pueden requerir mejoras adicionales.

Caché T184 validada mediante quick_check y lectura de todas sus puntuaciones (probabilidades finitas, suma, etiqueta, longitud y tipos); copia trazada a la identidad nueva en pruebas/T185/estudio/finbert. Original T184 intacto; migracion_cache.json registra origen, SHA256, códigos antiguo/nuevo, modelo/revisión y compatibilidad explícita. Se reutiliza la base de precios T184 por huella, evitando repetir su importación. El lanzador T185 conserva preflight T177 y CUDA, añade registros de procesos de mayor memoria y mantiene cancelación cooperativa bajo 1 GiB disponible; admisión inicial 8 GiB para FinBERT por bloques, presupuesto DuckDB de 2GB decimales y cuatro hilos. La admisión no garantiza cabida de las etapas posteriores. Arranque completo pendiente de registrar.



- Arranque T185 observado a 2026-11-28T12:30:12.998384+00:00 UTC (13:30 Europe/Madrid), PID 1044, running/preflight, con 14909767680 bytes de RAM disponible. Caché migrada con 351.516 textos únicos y huella de origen deefd06acf8377b530993488407500d824a4877e149e99b29d7791f0106094ed. El contador nuevo recorre también noticias recuperadas; no representa únicamente inferencia nueva. Estado vivo pruebas/T185/ejecucion.json. Código capturado en pruebas/T185/codigo. Resultado final y pico real de memoria pendientes.
- La lectura/migración inicial desde sandbox tardaba sin completar; se detuvo únicamente su proceso de lectura propio y se completó con elevación. Sin borrar originales. Sin commit/push.


## T186 - Reanudación T185

- 29 de noviembre de 2026. Codex. Petición literal «reanuda el proceso». Reanudación autorizada desde la caché recuperable de T185, conservando la carpeta y el backend/modelo congelados.
- Comprobado antes del arranque: AGENTS, maestro, diario, especificaciones y Git; no había otro proceso de T185. Backend actual y copia T185 coinciden en SHA256 d783f40fd2bceb64ac27ab4b79ac483ff60725305b1578c4afafd1f890c9a3f8. CUDA: torch 2.11.0+cu128, runtime 12.8, RTX 5070 Ti.
- Primer relanzamiento a las 09:12 Europe/Madrid pasó CUDA/preflight, pero falló porque `guardar_plantillas_cientificas` rechazó los archivos ya existentes en `estudio/configuraciones/plantillas`. No era un error de caché ni modelo. Se preservaron esos cuatro archivos; se corrigió únicamente `pruebas/T185/ejecutar_estudio.py` para reutilizar el conjunto completo y rechazar uno incompleto. Versión anterior conservada como `codigo/ejecutar_estudio_pre_reanudacion.py`; copia activa en `codigo/ejecutar_estudio.py`.
- Segundo relanzamiento iniciado 09:17 Europe/Madrid, PID Python 7124. A las 09:23:17 estado `running/finbert`, sin contador nuevo todavía; 17.400.360.960 bytes disponibles. Caché SQLite continúa en la carpeta T185; medición y etapas posteriores aún no verificadas. Logs previos preservados como `ejecucion_pre_pausa.log`, `ejecucion_preflight_fallo.log` y sus variantes de error. Sin cambios en `software/backend.py`, sin commit ni push.


## T187 - Diagnóstico RAM y continuación

Prompt literal: «analiza porque se agota la ram y prosigue la ejecucion».

29 de noviembre de 2026. T187: análisis de cancelación RAM y continuación solicitados. Telemetría procesos.jsonl identifica node PID 872: 27.564.224.512 bytes residentes y 105.965.256.704 bytes privados en el episodio 11:14–11:15 UTC; RAM libre mínima observada 123.097.088 bytes. Tras desaparecer node, RAM libre vuelve a 27,6 GB; la cancelación cooperativa ya estaba activada. No consta la aplicación padre ni se atribuye el consumo a FinBERT. Proceso externo ausente al comprobar inventario elevado. Se conservan fallo/logs y caché SQLite; último bloque DuckDB registrado 7.650.000, contador 7.654.018. Reanudado mismo T185 a 12:59:15 UTC (13:59 Europe/Madrid), PID 13684, running/preflight, 24.104.591.360 bytes disponibles. Backend, modelo y guarda permanecen; resultado pendiente.
Sin cambios de producción ni pruebas adicionales; inspección de telemetría e inventario elevado.


## T188 - Presupuesto DuckDB y relanzamiento

29 de noviembre de 2026. T188, petición literal «arreglalo y volvemos a lanzarlo». El intento previo falló a 16:03 UTC en COPY FinBERT con 8.340.000 noticias y límite DuckDB de 1,8 GiB agotado; había 20.721.758.208 bytes físicos disponibles. Último bloque completo registrado 8.330.000; caché SQLite conservada. Se modifica únicamente recursos.py local T185: límite explícito 6GiB, dos hilos, preservación del orden mantenida y admisión inicial elevada de 8 a 12 GiB disponibles; guarda global bajo 1 GiB conservada. Backend/modelo sin cambio, misma caché y carpeta. Versión previa de recursos conservada en codigo/recursos_pre_T188.py y fallo/logs archivados. Relanzamiento observado a 16:50:59 UTC (17:50 Europe/Madrid), PID 25352, running/preflight; configuración real consultada y aserción superada: 6.0 GiB y dos hilos. RAM libre 22.719.307.776 bytes. CUDA/preflight y resultado a escala pendientes; aumentar el presupuesto evita el techo anterior pero no certifica finalización.

## T190 - Agrupación de documentación técnica y teórica

- Fecha conocida: 29 de noviembre de 2026; hora no registrada. Herramienta: OpenCode (proveedor opencode-go, modelo hy4-flash-free); versión exacta del modelo no registrada en el entorno.
- Prompt literal: «podrias agrupar todos los documentos tecnicos del proyecto para que esten en documento maestro o Diario de IA y crear una carpeta para los documentos teoricos que hablan del trabajo y la rubrica etc». Precisado por el usuario: «depende del contenido, el maestro es todo el proyecto a nivel tecnico y el diario es para justificar el uso de IA para declararlo vamos»; consolidación real con eliminación de originales y todos los teóricos en una sola carpeta.
- Objetivo técnico e información utilizada: reducir la dispersión de informes en la raíz, conservando la trazabilidad. Se revisaron los veintidós informes `.md` sueltos, los tres documentos académicos de la raíz y la carpeta `Bibliografia/`, además del contenido del maestro, el diario, `AGENTS.md`, `ESPECIFICACIONES_TECNICAS.json` y `.gitignore`.
- Decisión del usuario: el maestro recoge todo el proyecto a nivel técnico y el diario justifica y declara el uso de IA; por tanto el contenido técnico de los informes va al maestro y la declaración de prompts/herramientas/decisiones humanas ya registrada permanece en el diario. Se eliminan los originales y se unen todos los documentos teóricos en una sola carpeta.
- Propuesta y acciones de la IA: crear la sección 16 del maestro con el texto íntegro de los veintidós informes, encabezados desplazados dos niveles, una tabla de correspondencia y anclas por intervención; redirigir las referencias de archivos sueltos al anexo correspondiente en el maestro, el diario y `AGENTS.md`; trasladar la guía del TFE, la revisión bibliográfica, la bibliografía extra y la carpeta `Bibliografia/` a `Documentacion_teorica/`; ajustar `.gitignore`.
- Código y archivos afectados: `DOCUMENTO_MAESTRO.md` (nueva sección 16 y referencias), `DIARIO_IA.md` (estado y T189), `AGENTS.md` (documentos de referencia y estado), `ESPECIFICACIONES_TECNICAS.json` (versión 0.1.156 y huella recalculada de la sección 15), `.gitignore`, veintidós informes eliminados de la raíz y `Documentacion_teorica/` creada. No se modifica `software/backend.py` ni `software/frontend.py`.
- Versiones de datos, modelos y dependencias: sin cambios. La sección 15 mantiene su contenido técnico; solo cambian las referencias documentales y, en consecuencia, su huella.
- Comprobaciones efectivamente realizadas: reproducción previa de la huella SHA256 original de la sección 15 (`7461ea06…`); recálculo de la huella tras la edición para sincronizar el JSON; recuento de los veintidós informes y de los tres documentos teóricos antes de moverlos; verificación de que el texto consolidado contiene los veintidós anexos y sus anclas; búsqueda de referencias pendientes a nombres eliminados; comprobación de sintaxis JSON; `git diff --check` y revisión del estado de Git.
- Resultado, limitaciones y pendientes: raíz reducida a los documentos de seguimiento y la especificación; los informes técnicos son ahora la sección 16 del maestro y la teoría está en `Documentacion_teorica/`. No se ha ejecutado software, modelos ni estudio científico; no se certifica la corrección académica de los documentos trasladados. Sin commit ni push. Queda la revisión humana de la reorganización y la interpretación científica pendiente de las intervenciones anteriores.
- Decisiones y revisión humana: el usuario decidió el criterio de reparto y la eliminación de originales en la pregunta de confirmación. No hay revisión humana independiente del resultado de esta reorganización.
- Estado: cerrado documentalmente; sin cambios de código ni de datos; pendiente de revisión humana.


## T189 - Recuperación directa de DuckDB

29 de noviembre de 2026. T189, peticiones «para el proceso y hacemos los ajustes para poder reanudar rapido» y «adelante con los ajustes». T185 detenido a petición del usuario con caché SQLite conservada. FinBERT usa ahora una copia DuckDB persistente sentimiento_parcial.duckdb y un manifiesto de identidad ligado a fuente, huella de código, modelo, revisión, alcance y lote. Cada bloque de hasta 10.000 noticias escribe las tres tablas de sentimiento y finbert_progress en una sola transacción DuckDB; el cursor ordenado por rowid continúa después del último rowid confirmado. La caché SQLite de puntuaciones y la tabla seen se conservan; la copia previa T185 no se puede recuperar porque vivía en un directorio temporal. Se migraron 5.836.173 puntuaciones únicas desde la caché T185 al nuevo ID 3b7e4115… mediante backup SQLite; quick_check del destino devolvió ok. Original preservado y trazabilidad en pruebas/T185/migracion_cache_T189.json. La suite medicion pasó con interrupción deliberada tras confirmar un bloque, lectura de finbert_progress, reanudación sin inferencia repetida y comparación de puntuaciones. El primer arranque con este código debe construir la copia persistente una vez desde la base fuente y la caché; después la recuperación evita reconstruir bloques ya confirmados. Ejecución completa sigue pausada; rendimiento y escala real de este mecanismo pendientes.

Archivos afectados: software/backend.py, documentación y pruebas/T185/migracion_cache_T189.json. Sin relanzamiento ni commit.


## T191 - Primer arranque con DuckDB recuperable

29 de noviembre de 2026. T191, petición literal «revisa los cambios y adelante con el primer arranque». Se revisaron el punto DuckDB, el origen congelado, la identidad de código y la caché migrada: SHA256 backend 1da106cd75820310ddb5ddffd1e672b9726b416ee3da3b59aa031be4289f568f, ID de medición 3b7e4115664d0966de9803550a5c9f572d7e41ec04383bbf519ee09a99c11475, 5.836.173 puntuaciones únicas. No existía copia parcial previa de este código; se capturó el backend en pruebas/T185/codigo. La suite medicion de T189 había superado interrupción y reanudación; git diff --check y compilación Python correctos. Primer arranque a 2026-11-29T17:57:23.874111+00:00 UTC (18:57 Europe/Madrid), PID 26844, CUDA torch 2.11.0+cu128/RTX 5070 Ti verificada, DuckDB 6.0 GiB y dos hilos, 21.511.966.720 bytes RAM libres. La primera copia persistente se creó en sentimiento_parcial.duckdb y sentimiento_parcial.json; el primer bloque de 10.000 noticias quedó confirmado y registrado a las 19:14 Europe/Madrid. El proceso continúa en FinBERT; el primer arranque reconstruye desde la caché SQLite y la recuperación directa desde DuckDB se aplicará a interrupciones posteriores. Resultado final, pico RAM y etapas posteriores pendientes.

## T192 - Bloqueo SQLite y reanudación sin apagado

30 de noviembre de 2026. Codex. Peticiones literales «que siga corriendo, cuando termine asegurate de guardar todo y 15 minutos despues apaga el pc», «ok, cancela la orden de apagar cuando termine» y «como vamos?». El usuario revocó la orden de apagado; `shutdown.exe /a` comprobó que no había apagado pendiente. No se programará otro.

El intento T185 falló a las 09:41 Europe/Madrid en `checkpoint.commit()` de SQLite con `database is locked`. La última transacción DuckDB confirmada contiene 11.140.000 de 13.042.040 noticias (`last_rowid=11139999`); RAM libre al fallo 20.876.623.872 bytes. El fallo y sus logs se conservaron. Comprobación SQLite con el proceso detenido: `journal_mode=delete`, `quick_check(1)=ok`, 7.988.255 textos en `scores` y `seen`. Se activó `journal_mode=WAL` en esa misma caché; no se cambió el backend ni el ID de medición. Los logs anteriores se archivaron con fecha y T185 se relanzó a las 09:56 Europe/Madrid en segundo plano, con CUDA verificada y estado `running/preflight`. Pendiente comprobar la lectura del cursor recuperado, continuidad del análisis y resultado final. Archivos operativos: `pruebas/T185/`; documentación: maestro, diario, especificaciones y AGENTS. No hay revisión humana independiente.

## T193 - Limpieza y traslado al SSD

Herramienta: Codex. Se consultaron AGENTS, maestro, diario, especificaciones, Git, lanzadores, manifiestos, tamaños y recursos. Inspección Windows confirmó SSD interno y Toshiba externo USB; se registró actividad del externo de aproximadamente 67,6 MB/s con cola cinco durante el diagnóstico, sin que esta muestra pruebe por sí sola la causa completa de la lentitud. El usuario eligió primero liberar espacio para una copia completa y posteriormente autorizó expresamente la limpieza enumerada, la parada y el traslado. No se borran originales ni se alteran decisiones metodológicas. La comparación lógica usa dos agregados de hash de filas y recuentos por tabla; no se presenta como identidad SHA256 física ni prueba criptográfica de igualdad lógica. Validaciones y estado real se describen a continuación.

30 de noviembre de 2026. Petición del usuario: «adelante con el borrado, la detencion controlada, el traslado del proyecto al ssd». La cancelación cooperativa de T185 se solicitó mediante CPython 3.14 `sys.remote_exec`, activando exclusivamente `recursos.cancel`; las bases cerraron y el lanzador registró `E_CANCELLED`. DuckDB conserva 11.320.000 noticias confirmadas, `last_rowid=11319999`, 3.654.188 asignaciones y cinco titulares no puntuables. El contador en memoria llegó a 11.324.497; el bloque no confirmado se retomará desde el punto persistente. Código backend SHA256 `1da106cd…`, modelo y medición `3b7e4115…` se conservan.

Se autoriza eliminar exclusivamente las bases de precios de T180/T181/T182 y los temporales abandonados `tmpdxfga4l_`/`tmpf5vvjenp` de T185, preservando logs, configuraciones, evidencia, cachés y T184, que es fuente activa. La comparación física inicial detectó SHA256 distintos entre T180 y T184 y bloqueó el borrado; el contraste lógico por tablas queda trazado en `auditoria_bases_T193.json`. Estado de limpieza: `complete`; bytes eliminados: 98953991515. No se elimina ningún otro archivo grande.

Destino autorizado: `C:\Users\hugoo\Desktop\TFM`. La copia conserva el proyecto completo restante y Git, calcula SHA256 por archivo durante la lectura y verifica nuevamente todos los archivos del destino. Estado: `copy_verified`; bytes de copia: 227797915187. El original del externo queda conservado después de la limpieza expresamente autorizada.

La adaptación local del lanzador resuelve las rutas de insumos en el SSD. Los cierres originales T177 no se reescriben: se generan manifiestos derivados con rutas locales y sellos recalculados, se reproduce la validación histórica completa y se mantiene el payload original como identidad científica. El manifiesto parcial FinBERT solo actualiza ruta y fingerprint físico tras verificar SHA256 de fuente y copia; se conserva su versión anterior. El backend permanece idéntico. El monitor local incorpora cancelación cooperativa con menos de 8 GiB libres en el SSD, además de la guarda RAM anterior. Preparación: `prepared`. Reanudación verificada: `running_verified`. No se programa apagado; resultado completo del estudio y revisión humana pendientes.

Evidencias operativas en `pruebas/T185/`: `cancelacion_T193.json`, `limpieza_T193.json`, `auditoria_bases_T193.json`, `traslado_T193_archivos.jsonl`, `traslado_T193_estado.json`, `preparacion_ssd_T193.json` y `reanudacion_ssd_T193.json` según etapa. Sin commit ni push.

## T194 - Seguimiento y encargo de resultados

Herramienta: Codex y automatización local de Codex App. Prompt literal: «cuando termine guarda todos los resultados en un documento de resultados ,asi como todo el flujo hasta llegar a ellos.avisame cuando termine, chequea cada 3 horas». Se consultaron instrucciones, seguimiento, Git, estado y manifiesto final FinBERT. Automatización creada y consultada con las herramientas nativas de Codex; no se altera el proceso activo. No se generan todavía resultados finales de etapas pendientes.

30 de noviembre de 2026. El usuario solicita seguimiento cada tres horas y una entrega que reúna todos los resultados y el flujo completo seguido para obtenerlos. Se crea el seguimiento local del chat `comprobar-tfm-y-preparar-resultados` (activo, intervalo tres horas), con proyecto activo en `C:\Users\hugoo\Desktop\TFM`. El encargo persistente está en `pruebas/T185/ENCARGO_RESULTADOS_Y_SEGUIMIENTO.md` y el registro en `seguimiento_T194.json`. Al detectar finalización se cotejarán estado, `resultado.json` y manifiestos; se entregarán `RESULTADOS_TFM.md` y `RESULTADOS_TFM.docx` equivalentes, con tablas, diagnósticos, interpretación prudente, flujo reproducible, versiones, huellas, decisiones y enlaces a los resultados detallados conservados. Tras una entrega verificada se pausará el seguimiento para evitar duplicados. En caso de fallo o bloqueo se informará del estado real sin certificar éxito completo.

FinBERT consta terminado mediante su manifiesto `complete`, CUDA: 13.042.040 noticias recorridas, cinco no puntuables, 9.525.950 textos únicos y 3.752.275 asignaciones. El estado observado al registrar es `running/lm` a 2026-11-30T14:32:37.147349+00:00; las etapas restantes y la interpretación final están pendientes. El contador final heredado de FinBERT no es progreso de LM. No se cambia el cálculo, no se abren bases con escritor ni se programa apagado. La entrega y el aviso final quedan pendientes de una ejecución futura del seguimiento; esta intervención no declara entregado el informe.

## T195 - Contador LM sin reinicio

Herramienta: Codex. Se revisaron instrucciones, maestro, diario, especificación, Git y bucles reales de LM. Se usó el mecanismo nativo de observación remota de CPython 3.14 con pruebas sintéticas previas y lectura real del marco en ejecución; no se usó depurador con pausa ni se alteraron cálculos.

30 de noviembre de 2026. Petición literal: «podemos poner un contador de avance sin interrumpir el proceso?». Se añade un observador externo a LM sin reiniciar T185, sin abrir otra conexión a la base activa ni modificar los archivos de backend/recursos o los datos científicos. El PID del cálculo sigue siendo 13192 y el SHA256 del backend sigue en `1da106cd75820310ddb5ddffd1e672b9726b416ee3da3b59aa031be4289f568f`. CPython 3.14 `sys.remote_exec` ejecuta un observador protegido que lee el marco activo de `aplicar_sentimiento_diccionario`; durante la escritura de titulares obtiene el ordinal por iteración de claves, sin copiar el diccionario, y durante las asignaciones lee `inserted + unscored`. Solo escribe telemetría y actualiza campos de progreso de `recursos.state`; cualquier error del observador queda capturado separadamente.

El monitor independiente muestrea cada 60 segundos y termina cuando cambia el PID, la ejecución deja de estar activa o sale de LM. Evidencias: `pruebas/T185/lm_avance.json`, `monitor_lm_T195.json`, `monitor_lm_T195.pid` y `prueba_contador_T195.json`; guiones `observar_lm_T195.py`, `monitor_lm_T195.py` e `instalar_contador_T195.py`. Las pruebas con marcos sintéticos verificaron ambas fases (2/5 titulares y 4/6 asignaciones), antes de solicitar una muestra real. La primera muestra real informó 5.134.661/12.315.931 titulares escritos (41,6912 %), con un coste observado de 253,64 ms. El valor cuenta como mínimo las filas anteriores a la actual; la incertidumbre es una fila. No se afirma impacto nulo: el muestreo ocupa brevemente el hilo principal, con un coste pequeño medido en esa primera muestra.

Los 12.315.931 son los titulares puntuables por LM que el bucle ya había preparado, no el total del corpus (13.042.040). Después queda la escritura de asignaciones empresariales; el porcentaje y la estimación de tiempo son por fase y no representan el porcentaje global del estudio. Una velocidad y ETA se calculan solo con al menos dos muestras de la misma fase; una ETA inicial no certifica el tiempo total de LM. Snapshot al registrar: 5153010/12315931, fase `escritura_titulares`, a 2026-11-30T20:38:18.132929+00:00. El seguimiento cada tres horas de T194 y la entrega final permanecen activos; no se programa apagado ni se hace commit/push.

## T196 - LM por bloques y recuperación

Herramienta: Codex. Se usaron diagnóstico sistemático, regresión roja/verde, ensayos de interrupción y contraste exacto de resultados. La autorización del usuario cubre la parada, recuperación y cambio de almacenamiento; no se modificaron las decisiones metodológicas.

30 de noviembre de 2026. Petición literal: «podemos hacer que sea por bloques, que se pueda recuperar el avance deteniendo el proceso con seguridad?». Se confirmó el cuello de botella de LM: inserciones individuales con autocommit. La salida vivía en `TemporaryDirectory` y la escritura de titulares no consultaba la cancelación, por lo que activar el evento sin más no habría detenido pronto el bucle y una salida normal habría eliminado el temporal.

La parada autorizada se probó primero en un marco sintético: preservación del contexto temporal específico, cierre de la conexión y cancelación antes del siguiente SQL. Después se aplicó al PID 13192 con CPython 3.14, conservando el temporal LM antes de activar la cancelación y haciendo que la siguiente llamada consultase el evento. El cierre registró `E_CANCELLED`. La base cerrada contiene exactamente **5.704.870 titulares LM y cero asignaciones LM**. Se validaron probabilidades, etiquetas, tokens y ausencia de valores inválidos en todas esas filas; 200 titulares reales reprodujeron exactamente las puntuaciones originales. La fuente FinBERT mantuvo SHA256 `a9aeb6a8efc3b538384277ff17c7e862dc9c691e75665bd477bbf379c8aa7ccd` y la base LM previa a la adopción tenía SHA256 `37b16670e56865894f8778f988c346e96b27d55dff6dc9ad5580121c0b7391da`. Esta última se trasladó mediante rename a `estudio/lm/diccionario_parcial.duckdb`, sin copiar 23 GB ni perder las filas confirmadas.

`aplicar_sentimiento_diccionario` conserva las reglas, el diccionario y la tokenización anterior. Procesa noticias por bloques de 10.000 con cursor por rowid y anti-join para reutilizar las puntuaciones existentes, sin asumir que las filas heredadas forman un prefijo. Escribe CSV/COPY y `lm_progress` en una sola transacción: datos y cursor se confirman juntos o se revierten juntos. La segunda fase usa claves `(news_id,company_id)` estables para las asignaciones aceptadas distintas y recalcula sus recuentos léxicos desde los originales, exigiendo que reproduzcan las puntuaciones guardadas. Se conservan el tratamiento de no puntuables, las probabilidades, el idioma y las reglas de etiquetas. La cancelación se consulta entre bloques; la base y la identidad parciales sobreviven a interrupciones. La publicación final solo se certifica con manifiesto completo.

La adopción mantiene el ID LM original `b4a6b0558659e56eb51defae590e50c65c2794cb428974c7ff3851dac0daa4db` y su código productor `1da106cd…`, porque no cambia la medición. La implementación de almacenamiento nueva se identifica separadamente con `storage_code_sha256=955f4647af74e554b4c5bd4b6f43f0bb519d473f27a188953d278fde94e4a49d`; el manifiesto parcial comprueba fuente, fingerprint, diccionario, código actual y origen. Se conserva el objetivo original de 12.315.931 titulares puntuables. FinBERT no se recalcula: el lanzador verifica su manifiesto completo, fuente, modelo, ID y huella de salida antes de reutilizarlo. Versiones anteriores de backend, frontend, lanzador y recursos quedan en `pruebas/T185/codigo/T196/`.

Pruebas: se observó primero fallar la regresión de recuperación con la implementación antigua; cuatro pruebas posteriores superadas cubren interrupción/reanudación en ambas fases, diccionario cambiado rechazado, adopción del ID antiguo sin duplicados, equivalencia exacta de tablas respecto de la función anterior, idempotencia final y rollback entre COPY y cursor. Suites `contratos` y `medicion` superadas y sintaxis compilada. Evidencias y guiones en `pruebas/T196/`, más `preservacion_T196.json` y `migracion_LM_T196.json` en T185. El control externo T195 terminó al detenerse el PID anterior; ahora el progreso es nativo por bloque confirmado y se publica en `ejecucion.json` y `lm_avance.json`. La fase de titulares cuenta 13.042.040 noticias (incluye las no puntuables) y después cambia a asignaciones; no es porcentaje global del estudio.

Reanudación observada en el SSD: PID 19380, `running/lm`, snapshot 2026-11-30T21:40:17.032762+00:00, avance `LM · titulares procesados · 10,334,870/13,042,040`. El resultado definitivo del estudio y su revisión siguen pendientes hasta comprobar los manifiestos finales. Continúan el seguimiento T194 cada tres horas y el encargo de resultados; sin apagado, commit ni push.

## T197 - Diagnóstico de interrupción por apagado

Herramienta: Codex; habilidad systematic-debugging. Prompt literal: «adelante vamos a averiguar que paso con el estudio definitivo». Objetivo: localizar la interrupción y los resultados conservados. Información: documentación vigente, Git, lanzador, telemetría y artefactos T185 del SSD, registros Windows System/Application/WMI/TaskScheduler y tareas actuales.

1 de diciembre de 2026. Diagnóstico de T185 tras observar ausencia del PID 19380 y estado obsoleto running/lm-t. Windows System, evento User32 1074 de las 03:22:54 Europe/Madrid, registra un apagado iniciado por C:\Windows\system32\wbem\wmiprvse.exe en nombre del usuario (código 0x80070015). EventLog 6006 confirma cierre a las 03:23:00; siguiente arranque del sistema a las 08:06:36. La última muestra del estudio es 03:22:47, etapa lm-t, con 18.433.441.792 bytes de RAM disponibles. La causa inmediata de la interrupción es el apagado del equipo; no se ha identificado la aplicación que lo solicitó mediante WMI. Las consultas elevadas a WMI-Activity/Operational y TaskScheduler/Operational no aportaron eventos en el intervalo consultado ni tareas actuales con las acciones de apagado buscadas; esto no acredita que nunca hubiera una orden programada.

Manifiestos observados complete: FinBERT (13.042.040 noticias, cinco titulares no puntuables), LM (12.315.931 titulares puntuados, 3.752.270 asignaciones puntuadas y cinco no puntuables), evaluación de mediciones y ambos paneles. Existen siete análisis de asociaciones con status complete y los tres horizontes: finbert-principal, finbert-recorte, finbert-hac, finbert-t, lm-principal, lm-recorte y lm-hac. Se recalculó SHA256 de cada una de sus siete matrices y todas coinciden con matrix_ref.sha256. Esto verifica los artefactos indicados; no constituye una nueva validación científica ni una auditoría integral de las bases DuckDB. El contador nativo de 3.752.275 asignaciones confirmadas incluye puntuables y no puntuables y no equivale al número de asignaciones LM puntuadas.

No se encontró salida lm-t, Ridge ni estudio/resultado.json. Quedan la sensibilidad lm-t, Ridge y el cierre/entrega final. No se relanza el proceso en esta intervención de diagnóstico. Se preservan las bases, configuraciones, resultados, logs y ejecucion.json originales; no se cambian código, método, datos ni decisiones científicas. El estado running del registro original es histórico y no acredita proceso vivo. Evidencia resumida en pruebas/T197/diagnostico.json. Sin commit, push ni apagado.

## T198 - Reanudación de las etapas científicas pendientes

Herramienta: Codex. Información consultada: AGENTS, maestro, diario, JSON, Git, lanzador, recursos, backend y artefactos T185 del SSD. Autorización explícita: relanzar el estudio para completarlo.

1 de diciembre de 2026. Petición literal: «relanza el estudio para completarlo». Reanudación autorizada de T185 tras el apagado diagnosticado en T197. Se prepara el guion local pruebas/T185/reanudar_T198.py para continuar exclusivamente con la sensibilidad lm-t, Ridge y resultado.json, mediante las funciones científicas existentes. No cambia software/backend.py, las configuraciones metodológicas ni la población. FinBERT, LM, evaluación, paneles y los siete análisis terminados se reutilizan sin recalcularse.

Validación previa con uv run --offline --script reanudar_T198.py --validar superada: backend T196 SHA256 955f4647af74e554b4c5bd4b6f43f0bb519d473f27a188953d278fde94e4a49d; población congelada original ce10d486e004fc2a8ee89c34450292ccc4f0a3c47758df0b556d6aef9167f7b6; manifiestos de mediciones/evaluación/paneles complete; siete análisis con tres horizontes y matrices SHA256 correctas. La base científica actual reproduce la huella común 25b62e4547bef1e7f141250551b9a9c75e830673bf410d9908aa462eb785ca13 registrada por los siete análisis; se abre solo en lectura y se comprueban 13.042.040 noticias y ambos paneles. Esta huella actual corresponde a la base tras construir paneles y no se confunde con la huella anterior del manifiesto LM. La configuración t se exige igual a la principal salvo reference_distribution=t_clusters. No se repite inferencia ni puntuación de sentimiento.

Se preservan ejecucion.json y lm_avance.json previos en pruebas/T198 con sufijo .pre_T198 y todos los logs históricos. Nuevos logs: reanudacion_T198.log y reanudacion_T198_error.log. Inicio observado 2026-12-01T07:34:14.784401+00:00, PID Python 20992, estado running/lm-t. Lanzador uv PID 19044. Se mantienen presupuesto DuckDB de 6 GiB/dos hilos y guardas originales: cancelación bajo 1 GiB RAM o 8 GiB de disco libre, e inhibición de suspensión mediante SetThreadExecutionState. No se programa apagado ni se cambian tareas de Windows.

El guion vuelve a verificar huellas al arrancar y, al terminar, comprueba preservación de la base y de los catorce archivos de los siete análisis (informes/matrices), conserva bloqueos científicos explícitos y escribe estudio/resultado.json y pruebas/T198/resultado.json. La ejecución sigue pendiente de finalizar; no se certifica todavía lm-t, Ridge ni entrega. No se ejecutan suites de producción porque no se modifica código científico; se ejecutó el modo de validación operacional completo. Sin commit ni push.

## T199 - Verificación del cierre y consolidación técnica de resultados

Herramienta: Codex; habilidad documents. Prompt literal: «registra todo en un documento de conclusiones que aune todos los datos». Esta entrada registra la extracción y verificación técnicas y la publicación local de los artefactos; no pretende registrar ni atribuir al usuario una revisión académica de la redacción. Información: AGENTS, maestro, diario, JSON, Git, manifiestos y resultados del SSD, fuente congelada y configuraciones.

1 de diciembre de 2026. Cierre técnico observado en T198: status complete, stage finalizado, updated_at 2026-12-01T08:12:01.492805+00:00 (09:12:01 Madrid), blocked vacío. Las ocho asociaciones (dos métodos por cuatro ajustes), sus 24 contrastes y Ridge están complete. Se extraen y consolidan los artefactos existentes, sin repetir inferencia, ajustar modelos nuevos ni cambiar decisiones científicas.

Se recalculan SHA256 de 38 fuentes, incluidas las ocho matrices y la base científica final (25b62e4547bef1e7f141250551b9a9c75e830673bf410d9908aa462eb785ca13). Se verifica equivalencia exacta de las 24 filas del CSV de asociaciones respecto de sus JSON, usando coefficient_names para localizar pendientes e interceptos. Los documentos se generan desde una misma estructura de contenido; Word tiene 14 páginas, 13 tablas y 38 enlaces nativos a fuentes. Se renderiza mediante Microsoft Word en segundo plano, exportación PDF y pypdfium2; las 14 páginas se inspeccionan visualmente y se corrigen encabezados, alineación y saltos de página. No se modifican las bases ni los resultados originales.

Entrega en ambas copias del proyecto: RESULTADOS_TFM.md, RESULTADOS_TFM.docx y anexos RESULTADOS_TFM_FUENTES.csv, RESULTADOS_TFM_ASOCIACIONES.csv y RESULTADOS_TFM_DATOS.json. El informe enlaza los originales y reúne resultados, configuraciones, diagnósticos, población, flujo reproducible y cronología. El original FNSPID se cita por la huella histórica de datos/procedencia.json, sin afirmar una nueva verificación del fichero completo. La automatización de seguimiento encontrada ya figura PAUSED; no se crea ni modifica una automatización.

Límites técnicos y de interpretación preservados: la evaluación registra 726.109 titulares LM como unscored_eligible_titles y unexplained_eligible_titles (5,57 % del corpus); no se recodifican como neutrales ni se da su causa por resuelta. La cobertura de noticias es unknown en las 125.800 filas de cada panel; no hay referencia humana para precisión/F1 ni contraste de significación de la mejora predictiva. El cierre computacional no equivale a validación científica exhaustiva. La reconciliación de LM, revisión humana independiente e interpretación/autoría académica siguen pendientes. Sin apagado, commit ni push.

En esta intervención se verificaron la correspondencia de las cifras con sus fuentes y la presentación del Word. Quedaron pendientes la revisión académica por el estudiante, su interpretación de los resultados y la elaboración de sus conclusiones para la memoria. El diario de esta intervención acredita la preparación del informe técnico. El anexo de la memoria deberá declarar el alcance efectivo de la asistencia y recoger cualquier reutilización de esa síntesis.


## T200 - Entrega técnica del TFM y evidencias para GitHub

Herramienta: Codex. Información consultada: AGENTS, maestro, diario, JSON, Git, resultados T199, fuentes originales del SSD y software de ambas raíces.

Petición literal: «quiero que subas a github lo necesario para justificar el trabajo de fin de master el diario de IA y el documento maestro asi como el software que se ha usado para los resultados. va a ser parte del trabajo, borra todo lo que no sea necesario para el trabajo , conserva resultados y demas». Corrección literal: «no, la version redactada no».

1 de diciembre de 2026. A petición expresa del usuario se prepara la publicación en el repositorio existente hugoonaindia/TFM del diario de IA, maestro, especificaciones, software utilizado y resultados, con una limpieza selectiva. El usuario excluye después la versión redactada del TFE: «no, la version redactada no». No se publica ningún borrador de redacción. Los dos duplicados de la raíz se eliminan tras verificar igualdad exacta con las copias de Documentacion_teorica, conservadas localmente y excluidas de Git. Se eliminan tmp, la caché Ruff y el bytecode de software; las bases, datos, modelos y pruebas locales se conservan. Inventario en evidencias/LIMPIEZA_T200.json.

El backend de D: coincide byte a byte con el del SSD y con code_sha256 de los resultados T196–T199: 955f4647af74e554b4c5bd4b6f43f0bb519d473f27a188953d278fde94e4a49d. No se modifica la lógica científica ni se recalculan modelos. Git conserva los bytes exactos del código y de las evidencias sin normalizar sus finales de línea. Se verifican nuevamente las 37 fuentes publicables del inventario T199; los ficheros grandes se comprimen en gzip sin pérdida y las matrices idénticas se deduplican por SHA256. La base S38, de 25.012.482.048 bytes, queda local; T200 verifica existencia y tamaño y conserva la SHA256 calculada en T199, sin afirmar una nueva lectura integral. El manifiesto portable relaciona las 38 fuentes con sus rutas de publicación y las rutas históricas originales.

Se incorporan los ocho informes de asociaciones, las cuatro matrices únicas que respaldan los ocho análisis, Ridge, configuraciones, población y revisión T177, precios congelados, expedientes y verificaciones compactas, procedencia de datos, catálogo y los lanzadores con sus auxiliares exactos. El archivo completo de originales, corpus, bases y modelos sigue siendo necesario para repetir desde adquisición e inferencia; el repositorio no se presenta como reproducción autosuficiente de esas etapas. Los lanzadores históricos requieren restaurar su árbol e insumos y no se ejecutan directamente sobre el archivo publicado. Las 24 filas del CSV y los resultados existentes se conservan.

README.md orienta la entrega. El Markdown de resultados usa enlaces relativos a las fuentes publicadas; los originales Markdown/CSV y la verificación T199 se archivan como evidencia, y el Word conserva sus bytes y enlaces locales históricos. Contratos y medicion superados mediante uv --offline con el entorno local; el primer intento de contratos quedó limitado por permisos de caché en sandbox y se repitió correctamente fuera de él. El conector GitHub devolvió 404; Git con el remoto configurado sí consulta main, que coincide con db4b83b10da9d636ca906b31be578eee0eedddbe. La publicación se hará por avance normal, sin forzar ni reescribir el historial. Persisten los límites de LM, cobertura desconocida y revisión humana descritos en T199.

Resultado: entrega técnica verificada; suites contratos, medicion, ciencia y ridge superadas. Se verifican 37 fuentes, las 24 filas del CSV, los enlaces relativos, los cinco productos originales T199 y la huella de la sección 15 sincronizada con JSON 0.1.167. Evidencias publicables: 39.213.551 bytes antes del informe de verificación. Commit y push autorizados por la petición; el historial Git y la comprobación remota identifican la publicación efectiva. Ver evidencias/VERIFICACION_T200.json.


## T201 - Consolidación del proyecto local en D:\proyectos\TFM

Herramienta: Codex. Información: AGENTS, maestro, diario, JSON, Git de ambas raíces, inventarios, procesos y espacio libre. Prompt literal: «mueve la carpeta local a d: proyectos».

1 de diciembre de 2026. Petición del usuario: «mueve la carpeta local a d: proyectos». Se consolida el proyecto activo en D:\proyectos\TFM integrando los archivos de C:\Users\hugoo\Desktop\TFM. La raíz de D: conserva el repositorio publicado en fe748d1a1257c1c726394f581c5400d23d08ce7b. No había procesos del estudio activos en la comprobación previa; los procesos Python y llama.cpp observados pertenecían a otros servicios.

Se verifican 6843 archivos del origen mediante SHA256; se copian 69 archivos nuevos/actualizados y se preservan 16 variantes en pruebas/T201. Para los archivos versionados prevalece la entrega publicada T200 de D:, conservando las variantes del origen aparte; para los productos locales actualizados se copia la versión del SSD y se conserva la variante previa de D:. El repositorio anterior del SSD y sus herramientas locales se archivan en un ZIP comprobado por CRC. El inventario por archivo y su SHA256 están en pruebas/T201/archivos_verificados.jsonl; estado y controles en pruebas/T201/avance.json.

Solo después de la copia y verificación se retira la carpeta física del Escritorio. Se deja una unión de directorio de compatibilidad desde la ruta histórica C:\Users\hugoo\Desktop\TFM hacia D:\proyectos\TFM: los datos residen en D: y los enlaces absolutos históricos de Word/manifiestos siguen resolviéndose. No se cambian los bytes de las bases, matrices ni código científico, no se recalculan modelos y no se modifica GitHub. Cachés, temporales y el duplicado de borrador de la raíz del origen se omiten conforme a la limpieza T200. Los datos, modelos, resultados y pruebas técnicas quedan conservados. T201 registra un traslado local, no una nueva validación científica ni una solución de las limitaciones T199.

## T202 - Revisión del software y de la trazabilidad frente a la rúbrica

6 de diciembre de 2026. Herramienta: Codex de escritorio. Prompt literal de alcance: «quiero que te centres en el software documento maestro y diario de IA». El usuario indicó que la memoria del Escritorio estaba pendiente de corrección. La revisión comprende la entrega técnica y su publicación en el repositorio existente.

Se contrastaron las págs. 5 y 7–11 de la guía UNIR de 2026 con el maestro, el diario, el código, el historial Git y los manifiestos. El maestro identifica los criterios evaluables, las evidencias y los controles que corresponden a la memoria. El diario conserva las entradas históricas y facilita localizar los prompts, las decisiones y las verificaciones técnicas. Sigue vigente la especificación 0.1.168.

Las suites `contratos`, `medicion`, `ciencia` y `ridge` finalizaron correctamente. Se verificaron 37 fuentes compactas por SHA256, las 24 filas de contrastes y la huella de la sección 15. El código coincide con la entrega T200. La comprobación remota inicial identificó `fe748d1a1257c1c726394f581c5400d23d08ce7b` en la rama `main` del repositorio privado. Los resultados y sus limitaciones constan en T199.

Incidencias operativas resueltas: Windows bloqueó momentáneamente la sustitución del registro de avance tras 730 archivos; se añadieron reintentos y se reanudó desde el inventario SHA256 ya confirmado. El control previo de retirada detectó una interpretación regional errónea de la fecha de inicio en PowerShell; se corrigió la conversión y se repitió satisfactoriamente antes de retirar ningún archivo. La comprobación final descarta archivos nuevos, cambios de tamaño o escrituras posteriores al inicio en el origen.

## T203 - Limpieza de la publicación en GitHub

7 de diciembre de 2026. Herramienta: OpenCode (modelo Big Pickle). Prompt literal: «puedes decirme que archivos de texto hay en el repo local y github y cuales tiene sentido conservar o borrar para una entrega limpia»; tras el inventario, «adelante con 1,2,4».

Se revisó el contenido versionado (78 archivos; `main` y `origin/main` coincidían en `ef0f963`) y se ejecutó la limpieza autorizada: se retiró `AGENTS.md` del índice con `git rm --cached` y se añadió a `.gitignore`, conservándolo en local como instrucciones de trabajo; se eliminaron seis logs vacíos `output/app_*.log`; y se borró la rama remota `revisor-pro/work`, con 14 commits antiguos T178/T179 no fusionados. No se borraron las evidencias históricas, los anexos, la documentación teórica ni las fuentes verificables.

La sincronización de las correcciones de autoría individual pendientes en `DIARIO_IA.md` y `DOCUMENTO_MAESTRO.md`, junto con la retirada de `AGENTS.md` y la regla nueva de `.gitignore`, se registró en el commit `d7a57ac` y se publicó en `main`. Comprobaciones: árbol limpio y `main` igual a `origin/main`; `git ls-remote --heads origin` devuelve solo `refs/heads/main`; `AGENTS.md` permanece en local (42.555 bytes) y fuera del índice; no quedan logs en `output/`. Sin cambios científicos, de datos, código ni especificaciones; el JSON 0.1.168 no requiere sincronización. Se señala además que, para la publicación, se omitió el identificador numérico y el correo `noreply` de GitHub que figuraban en T010; se conserva únicamente el login público.
