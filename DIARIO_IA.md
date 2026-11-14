# Diario técnico de prompts y uso de IA

Fecha de apertura: 9 de noviembre de 2026.

## Alcance

Este diario recoge exclusivamente las futuras peticiones relacionadas con desarrollo de software y trabajo técnico del TFM: arquitectura, programación, configuración, dependencias, adquisición y limpieza de datos, ejecución de modelos, análisis implementado, pruebas y depuración.

Por petición del usuario se han retirado las entradas retrospectivas. No se registran brainstorming, elección de tema, redacción académica, maquetación ni mantenimiento administrativo del diario. Este archivo es un registro parcial del uso de IA y no sustituye la declaración académica completa.

## Estado

Última intervención técnica: T040, ampliación de P03 y prueba con datos reales. Especificación 0.1.30.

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
  6. Git: identidad del usuario derivada de su cuenta de GitHub (login `hugoonaindia`, id 129049341; email noreply `129049341+hugoonaindia@users.noreply.github.com`, configurado solo en este repositorio). `.gitignore` en la raíz (excluye `.venv`, `data/`, `output/runs/`, PDFs de `Bibliografia/`, `tmp/docx_qa/`, `tmp/pdf_read_deps/` y la guía externa) y `.gitattributes` con `* text=auto`. Primer commit `ad672f1` con 130 ficheros versionados (el recuento de objetos mostró `size-pack 0`, normal en repositorio nuevo sin gc).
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
