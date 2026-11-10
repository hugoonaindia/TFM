# Diario técnico de prompts y uso de IA

Fecha de apertura: 9 de noviembre de 2026.

## Alcance

Este diario recoge exclusivamente las futuras peticiones relacionadas con desarrollo de software y trabajo técnico del TFM: arquitectura, programación, configuración, dependencias, adquisición y limpieza de datos, ejecución de modelos, análisis implementado, pruebas y depuración.

Por petición del usuario se han retirado las entradas retrospectivas. No se registran brainstorming, elección de tema, redacción académica, maquetación ni mantenimiento administrativo del diario. Este archivo es un registro parcial del uso de IA y no sustituye la declaración académica completa.

## Estado

Primera intervención técnica: T001. La elección del stack y del procedimiento está en curso; todavía no hay una decisión técnica aceptada. No se reconstruirá el historial anterior.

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
- Decisión humana expresa (vía pregunta de la IA): carpeta `software/` como contenedor único del software, con documentos y `Bibliografia/` en la raíz; alcance de la intervención «estructura + esqueleto», sin instalar dependencias todavía.
- Propuesta y acciones de la IA: crear el árbol adaptado de 15.3 dentro de `software/`, con `pyproject.toml` (diseño `src/`, dependencias propuestas sin fijar versiones), `.gitignore`, `README.md` con estado y pendientes, `configs/estudio.toml` con valores metodológicos pendientes declarados como tales (sin valores por defecto que parezcan decisiones aceptadas), módulos `src/tfm/` con docstrings de responsabilidad y límite, primer módulo base `contratos.py` con `AnalizadorSentimiento` (`typing.Protocol`) conforme a T004, y prueba unitaria de juguete del contrato en `tests/unitarios/`.
- Código y archivos afectados: creados `software/README.md`, `software/pyproject.toml`, `software/.gitignore`, `software/configs/estudio.toml`, `software/src/tfm/__init__.py`, `software/src/tfm/contratos.py`, `software/src/tfm/configuracion.py`, `__init__.py` de `datos`, `validacion`, `calendario`, `sentimiento`, `variables`, `analisis`, `graficos` y `ejecucion`, `software/tests/unitarios/test_contratos.py`, y `.gitkeep` en `scripts/`, `notebooks/`, `tests/integracion/`, `data/{raw,interim,processed}` y `output/{documentos,runs}`. Actualizados `DIARIO_IA.md`, `DOCUMENTO_MAESTRO.md` (15.3, sección 12 y control de cambios) y `ESPECIFICACIONES_TECNICAS.json` (sincronización 0.1.3). No se modificó el borrador Word ni se generó código empírico ejecutable.
- Versiones de datos, modelos y dependencias: sin cambios. Dependencias declaradas en `pyproject.toml` como propuesta sin instalar ni bloquear (sin `uv.lock`); versión de Python pendiente; checkpoint y revisión de FinBERT, versión del diccionario y biblioteca de calendario bursátil pendientes. Sin semillas ni datos.
- Pruebas o comprobaciones efectivamente realizadas: verificación de sintaxis de los cuatro ficheros Python con `python -m py_compile` (resultado correcto); listado recursivo de `software/` para confirmar el árbol completo. No se ejecutaron las pruebas de pytest ni se instaló el paquete: falta el entorno fijado. No se comprobó compatibilidad CUDA ni hardware.
- Resultados, limitaciones y pendientes: esqueleto creado y sintácticamente válido; el contrato de sentimiento es una propuesta sin implementaciones reales. Pendientes: instalar y fijar entorno (uv, `.venv`, `uv.lock`, GPU/CPU), inicializar Git (no decidido por el usuario), auditar FNSPID y licencia, cerrar esquema real y contratos de datos, y las decisiones metodológicas ya listadas en 15.11.
- Decisión humana adicional pendiente: si el paquete `tfm` se instala en modo editable cuando exista entorno; si Git se inicializa en `TFM/` o solo en `software/`.
- Estado de cierre: estructura y esqueleto solicitados creados y comprobados; entorno, datos y lógica empírica pendientes.
