# Diario técnico de prompts y uso de IA

Fecha de apertura: 9 de noviembre de 2026.

## Alcance

Este diario recoge exclusivamente las futuras peticiones relacionadas con desarrollo de software y trabajo técnico del TFM: arquitectura, programación, configuración, dependencias, adquisición y limpieza de datos, ejecución de modelos, análisis implementado, pruebas y depuración.

Por petición del usuario se han retirado las entradas retrospectivas. No se registran brainstorming, elección de tema, redacción académica, maquetación ni mantenimiento administrativo del diario. Este archivo es un registro parcial del uso de IA y no sustituye la declaración académica completa.

## Estado

Última intervención técnica: T011. El entorno quedó decidido en T010; el software se reinicia desde cero con la arquitectura de dos capas backend/frontend (T011) y sin implementar. No se reconstruirá el historial anterior.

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
