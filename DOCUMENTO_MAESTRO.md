# Documento maestro del TFM

Fecha de apertura: 9 de noviembre de 2026. Estado: definición de propuesta; investigación empírica no iniciada. Registro asociado: `DIARIO_IA.md`.

## 1 Propósito y pregunta principal

Título provisional: **El peso de las noticias negativas a corto y medio plazo**.

¿Las noticias negativas tienen un efecto más potente y duradero que las positivas sobre la cotización a corto y medio plazo, medidos a 1 y 20 sesiones bursátiles?

En el análisis se hablará de asociación y capacidad predictiva, porque el diseño observacional no establece causalidad. El término efecto refleja la pregunta sustantiva, no una identificación causal demostrada.

El problema es comprobar si resumir información mediante sentimiento medio oculta diferencias de magnitud y duración entre noticias favorables y desfavorables. El interés principal es psicológico y de finanzas conductuales; comparar tecnología es secundario.

## 2 Alcance vigente aceptado

- Máster de inteligencia artificial aplicada a las ciencias sociales.
- Caso de estudio: titulares financieros en inglés y rendimientos bursátiles diarios.
- Horizontes: 1 y 20 sesiones bursátiles, no días naturales.
- Sistemas: diccionario financiero de Loughran y McDonald y ProsusAI FinBERT.
- FNSPID como fuente inicial, pendiente de auditoría y validación de uso.
- Unas diez empresas y varios años comunes como muestra provisional, pendiente de comprobar cobertura. No es una selección final.
- Memoria final de hasta 30 páginas. El borrador actual tiene cuatro páginas.
- Sin LLM generativo como método empírico de sentimiento, sin bot, backtest, optimización de carteras, comparación por sectores ni catálogo extenso de algoritmos. Esto no implica ausencia de IA generativa de apoyo a la elaboración: el diario registra exclusivamente el trabajo técnico futuro y no constituye una relación completa del uso de IA.

Base de decisiones: alcance acordado con el usuario y reflejado en el borrador vigente. Las conversaciones previas no se incorporan al diario técnico.

## 3 Marco psicológico y límites

El sesgo de negatividad motiva examinar si la asociación negativa es mayor que la positiva. La continuación y reversión son patrones a distinguir, no prueba automática de atención limitada o sobrerreacción.

No se mide directamente miedo, emoción, exposición individual ni decisiones personales. No se inferirá aversión a las pérdidas a partir de rendimientos. Diferencias económicas entre acontecimientos, noticias nuevas y factores omitidos pueden explicar la asimetría.

## 4 Hipótesis y resultados a comunicar

H1: para cambios comparables de intensidad, la asociación negativa tiene mayor magnitud que la positiva a una sesión.

H2: la diferencia entre polaridades sigue siendo observable en el rendimiento acumulado a veinte sesiones.

Se examinará el tramo entre cierres de sesiones 1 y 20 para distinguir una diferencia acumulada que permanece de una asociación que continúa o se revierte. No se añadirá otro horizonte. Se informarán estimaciones, intervalos y resultados nulos o inciertos, sin seleccionar solo hallazgos favorables.

## 5 Especificaciones de datos

Unidad de trabajo propuesta: empresa por fecha de noticias. Campos mínimos previstos:

| Grupo | Campos o requisitos |
|---|---|
| Noticias | Identificador o hash, titular, fuente si existe, fecha original, ticker, precisión temporal y procedencia |
| Precios | Ticker, sesión, apertura, cierre, volumen, tratamiento de ajustes y operaciones corporativas |
| Mercado | Referencia de mercado y rendimientos sobre las mismas ventanas |
| Sentimiento | Sistema y versión, polaridad, puntuaciones originales, intensidades positiva y negativa |
| Auditoría | Duplicados, texto ausente, asignación a empresa, huecos, reglas de exclusión |

Los nombres concretos de columnas se decidirán al inspeccionar los archivos. No se han descargado ni auditado datasets del proyecto. La inspección previa fue de documentación y de la vista previa web, donde aparecían contenido ausente y horas 00:00:00. No se conoce todavía la frecuencia de estos problemas en la muestra.

Criterios pendientes: diez valores concretos, periodo común, calendario, referencia de mercado, origen final de precios y política de ajustes de apertura y cierre. Seleccionar por disponibilidad antes de evaluar rentabilidad. Validar licencia y reglas de conservación y difusión.

## 6 Alineación temporal

Si solo se conoce el día, las noticias de t se consideran disponibles al terminar la jornada. Entrada temporal de referencia: apertura de la siguiente sesión; finales: cierre de la sesión 1 y cierre de la 20. El tramo de continuidad va del cierre de la 1 al de la 20.

Se excluyen reacción durante la publicación y salto nocturno previo a la apertura siguiente. No describir este resultado como reacción total o inmediata. Usar rendimientos y ventanas idénticas para la referencia del mercado. Definir tratamiento de festivos, fines de semana y jornadas sin noticias antes de ejecutar.

## 7 Medición del sentimiento

Ambos sistemas procesarán exactamente la misma muestra. Separar intensidad positiva y negativa, número de noticias y neutralidad. Ausencia de noticias no equivale a neutralidad. No asumir equivalencia directa entre escalas.

Validación propuesta: unos 150 titulares, dos evaluadores sin acceso a precios posteriores ni predicciones; criterio de etiquetado referido a la empresa, acuerdo y resolución de discrepancias. Métricas acotadas: macro F1 y matriz de errores. Elegir medida principal por validación lingüística sin observar resultados bursátiles; usar la otra como comprobación de medición.

Pendiente: versión de diccionario y checkpoint, reglas de negación, agregación diaria, escala comparable, estrategia de muestreo y disponibilidad del segundo evaluador. La exactitud de sentimiento no se evaluará mediante la dirección futura del precio.

## 8 Análisis estadístico principal

Una especificación de regresión de panel, aplicada a las ventanas indicadas. Intensidades positiva y negativa separadas, efectos de empresa, control de mercado en la ventana y controles previos de rendimiento, volatilidad y volumen de noticias. Definir estimador e inferencia antes de examinar resultados.

La intensidad negativa se codificará no negativa. Bajo los signos esperados, la simetría se contrasta mediante la suma de los coeficientes positivo y negativo. No inferir diferencia porque uno sea significativo y el otro no. Examinar dependencia temporal, entre empresas y por ventanas solapadas. Fijar pruebas principales y tratamiento de multiplicidad.

Robustez acotada: repetir excluyendo titulares que narran subidas o caídas ya ocurridas, con criterio previo. Mantener verificaciones de integridad y tiempo sin convertirlas en nuevas hipótesis.

## 9 Predicción secundaria

Un único tipo de modelo: Ridge. Tres variantes: referencia sin texto, referencia más diccionario y referencia más FinBERT. Mismas observaciones y controles conocidos al inicio de la ventana. Prohibido usar el rendimiento futuro del mercado como predictor.

Evaluación cronológica por fechas completas, entrenamiento, validación y prueba, sin etiquetas que crucen fronteras. Transformaciones ajustadas con entrenamiento. Medida principal: mejora del MAE respecto a la referencia dentro de cada horizonte; no comparar errores brutos entre 1 y 20 sesiones para declarar mejor plazo. Este componente es secundario y no incluye estrategia de inversión.

## 10 Transferencia social

Aplicaciones potenciales: mensajes de riesgo en salud, comunicación pública de crisis y reputación o experiencia de usuario. Lo transferible es separar polaridades y duración, validar la medida y evaluar respuestas observables. No trasladar tamaños de asociación, plazos o sistema ganador sin datos propios. Un experimento con personas queda como investigación futura.

## 11 Estructura prevista de la memoria

| Apartado | Páginas orientativas |
|---|---:|
| Portada índice resumen de hasta 150 palabras | 2 |
| Contexto problema marco psicológico | 5 |
| Objetivos hipótesis | 2 |
| Datos metodología | 7 |
| Resultados | 6 |
| Discusión transferencia conclusiones | 4 |
| Referencias | 2 |
| Anexo breve y declaración de IA | 2 |
| Total | 30 |

Según la guía aportada, el trabajo es grupal de 3–5 personas, original, con referencias APA o IEEE y formato final de 12 puntos e interlineado 1,5. El borrador de propuesta no es la memoria final maquetada. La guía exige declarar herramienta, finalidad y alcance de IA de apoyo sin sustituir análisis ni autoría personal.

## 12 Estado técnico y archivos

| Elemento | Estado real |
|---|---|
| Definición y borrador Word | Redactados y revisados visualmente |
| Datos FNSPID | No descargados ni auditados |
| Modelos de sentimiento | No ejecutados |
| Muestra manual | No etiquetada |
| Regresiones y predicción | No implementadas ni evaluadas |
| Resultados o rentabilidad | No existen resultados empíricos |
| Entorno empírico y dependencias | Pendientes de definir y fijar |
| Estructura de software | Esqueleto creado en `software/` (T009): carpetas, `pyproject.toml` sin instalar, configuración con pendientes, `contratos.py` y prueba de juguete. Sintaxis comprobada con `py_compile`; pytest no ejecutado por falta de entorno. Sin datos ni lógica empírica. |

Archivos:

- `output/documentos/Borrador_modelos_noticias_y_bolsa.docx`: propuesta vigente.
- `AGENTS.md`: instrucciones de mantenimiento.
- `ESPECIFICACIONES_TECNICAS.json`: especificación técnica separada y estructurada, creada en T006. Contiene los requisitos confirmados, el stack propuesto y sus versiones pendientes, las doce subsecciones de la sección 15 y las hipótesis y restricciones técnicas y metodológicas de las secciones 4–9. No es una configuración ejecutable ni un JSON Schema. El maestro conserva su función de fuente principal; mantener ambos archivos coherentes en cada cambio técnico y registrar discrepancias y correcciones en el diario. La versión 0.1.3 es la del documento JSON, no una versión de software implementado.
- `DIARIO_IA.md`: registro de futuras peticiones de desarrollo de software y trabajo técnico, sin historial retrospectivo.
- `tmp/`: scripts de creación y revisiones del documento y materiales de comprobación. Son herramientas de autoría documental, no implementación del análisis empírico.
- `software/`: carpeta del software empírico, creada en T009 por decisión del usuario. Contiene el esqueleto conforme a la sección 15.3: `pyproject.toml` con dependencias propuestas sin instalar, `configs/estudio.toml` con pendientes declarados, paquete `src/tfm/` con `contratos.py` y docstrings de responsabilidades, y `tests/`, `scripts/`, `notebooks/`, `data/` y `output/` vacíos o mínimos. Estado y pendientes en `software/README.md`; registro en T009 del diario.

Los scripts históricos de `tmp/` pueden generar enfoques ya superados; no ejecutarlos sin comprobar este maestro. `tmp/reduced_draft.py` generó el último borrador, usando formato de `tmp/create_draft.py`. La revisión visual se hizo exportando con Word y examinando páginas PNG; los PDF y PNG de `tmp/docx_qa/` son intermediarios.

Tecnologías candidatas, todavía no instaladas ni fijadas para la investigación: Python, pandas o Polars para datos, Transformers y PyTorch para FinBERT, una biblioteca de panel para inferencia y scikit-learn para Ridge. Definir versiones y semillas cuando se implemente. No confundir el entorno de autoría documental con un entorno empírico reproducible.

Las entradas T001 y T002 siguientes conservan antecedentes; para ejecución prevalece T003 (todo local) y para diseño técnico, la sección 15 revisada.

### Propuesta histórica · T001 · 9 de noviembre de 2026

El usuario solicita elegir conjuntamente el stack y el procedimiento de desarrollo y registrarlos en el diario técnico. Propuesta de la IA, todavía no aceptada: Python y uv; pandas/PyArrow con Parquet; Transformers/PyTorch para FinBERT; scikit-learn para Ridge; linearmodels/statsmodels como candidatos para panel y contrastes; Matplotlib/seaborn; pytest y Git. Scripts reproducibles y notebooks exploratorios. La biblioteca estadística no determina por sí sola una inferencia válida: estimador y dependencia temporal y entre empresas siguen pendientes de diseño.

Se discutirán ejecución local, híbrida local/nube o principalmente en notebooks en la nube según recursos y preferencias. Secuencia propuesta: acordar entorno; auditar datos y licencia; fijar muestra y alineación temporal; preparar datos y sentimiento; validar lingüísticamente; cerrar inferencia y particiones; ejecutar y exportar resultados. Las versiones se fijarán al preparar el entorno. No se ha instalado ni implementado este stack; el alcance empírico permanece vigente. Seguimiento: T001 en `DIARIO_IA.md`.

### Antecedente histórico de preferencias · T002 · 9 de noviembre de 2026

El usuario confirma trabajo local, scripts para ejecutar y notebooks para explorar y explicar; solicita modularidad y especial atención a la explicabilidad. También plantea Colab como alternativa por valorar, sin decidir una migración. Recomendación de la IA pendiente de aceptación: VS Code y Jupyter localmente, con Colab opcional para FinBERT si las mediciones de rendimiento justifican usarlo. No se ha inspeccionado hardware ni probado rendimiento.

Estructura propuesta, aún no creada: `src/tfm/` para módulos de datos, validación, calendario, sentimiento, variables, análisis y gráficos; `scripts/` para etapas ejecutables; `notebooks/` para exploración y explicación; `configs/`, `tests/`, `data/` y `output/`. Scripts y notebooks compartirían la misma lógica importada. Cada módulo explicaría entradas, salidas, supuestos y ejemplos. Se conservarían motivos de exclusión, transformaciones y procedencia de resultados. Se distinguiría transparencia del diccionario de las limitaciones interpretativas de FinBERT: sus probabilidades no explican por sí solas su razonamiento interno. Se mantendría la distinción entre asociación y causalidad. Entorno, versiones y arquitectura final siguen pendientes de cierre; no hay implementación empírica.

### Decisión vigente de ejecución · T003 · 9 de noviembre de 2026

El usuario confirma ejecución íntegramente local y declara disponer de un PC potente. Esta decisión sustituye las alternativas local/nube y la recomendación de Colab opcional recogidas en T001 y T002: todo el procesamiento, incluido FinBERT, se realizará localmente. Se mantienen scripts para ejecutar, notebooks para explorar y explicar, modularidad y explicabilidad. VS Code y Jupyter siguen como herramientas propuestas. No se han inspeccionado componentes ni comprobado compatibilidad o rendimiento; las versiones, la aceleración por GPU y el diseño técnico final permanecen pendientes. No se ha instalado ni implementado el entorno empírico.

### Principios de arquitectura aceptados · T004 · 9 de noviembre de 2026

El usuario establece SOLID como requisito del diseño del software. Su aplicación propuesta es:

- Responsabilidad única: separar lectura, limpieza, alineación temporal, sentimiento, construcción de variables, análisis y presentación de resultados.
- Abierto/cerrado: permitir incorporar una implementación de sentimiento compatible sin modificar la lógica común de procesamiento. Esta capacidad arquitectónica no amplía los dos sistemas empíricos del estudio.
- Sustitución de Liskov: las implementaciones de un mismo contrato deben respetar entradas, salidas, condiciones y semántica documentadas. Una estructura común no implica que las puntuaciones del diccionario y FinBERT sean equivalentes; se conservarán sistema, versión y puntuaciones nativas.
- Segregación de interfaces: contratos pequeños por capacidad; la puntuación común y las explicaciones específicas de cada método se separarán, sin exigir capacidades que un método no ofrece.
- Inversión de dependencias: la lógica de procesamiento dependerá de contratos pequeños; los puntos de entrada de scripts y notebooks proporcionarán lectores, analizadores y destinos concretos. Las llamadas específicas de Transformers quedarán encapsuladas en su implementación.

Se propone usar funciones para transformaciones sencillas, composición y clases o Protocol solo donde aporten claridad. Evitar abstracciones anticipadas. Documentar entradas, salidas, supuestos y ejemplos sigue siendo obligatorio para la explicabilidad; SOLID no explica por sí mismo las decisiones internas de FinBERT. Principios aceptados, contratos concretos y diseño detallado todavía pendientes; no hay código empírico cuya conformidad se haya verificado. Registro: T004 en el diario.

## 13 Fuentes de referencia iniciales

- Guía aportada: `C:/Users/hugoo/Downloads/Guía para la elaboración Trabajo Fin de Estudios 2026.pdf`.
- FNSPID: https://arxiv.org/abs/2402.06698 y https://github.com/Zdong104/FNSPID_Financial_News_Dataset
- Datos: https://huggingface.co/datasets/Zihan1004/FNSPID
- Diccionario: https://sraf.nd.edu/loughranmcdonald-master-dictionary/
- FinBERT: https://arxiv.org/abs/1908.10063 y https://github.com/ProsusAI/finBERT
- Sesgo de negatividad: Baumeister et al. (2001), https://doi.org/10.1037/1089-2680.5.4.323
- Partición temporal: https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html

La lista es un punto de partida, no una revisión bibliográfica completa ni confirmación de que el estudiante haya leído y contrastado todas las fuentes.

## 14 Siguiente paso y control de cambios

Siguiente paso propuesto: auditar una muestra de FNSPID para confirmar acceso, cobertura y precisión temporal antes de cerrar valores y periodo. No ejecutar compras ni suscripciones sin una petición específica.

M001 · 9 de noviembre de 2026 · Apertura del maestro con el alcance acordado. Las decisiones provisionales permanecen pendientes.

M002 · 9 de noviembre de 2026 · Por petición del usuario, el diario se limita al desarrollo de software y trabajo técnico futuro. Se retiran las entradas retrospectivas y sus referencias internas. El maestro conserva las especificaciones vigentes.

M003 · 9 de noviembre de 2026 · T005: primera versión desarrollada de la especificación técnica en la sección 15. Se consolidan requisitos aceptados y propuestas técnicas; no se modifica el alcance empírico ni se afirma implementación. El siguiente paso técnico es revisar esta especificación y comprobar el entorno antes de fijar dependencias; la auditoría de datos sigue siendo el primer paso empírico.

M004 · 9 de noviembre de 2026 · T006: creación de `ESPECIFICACIONES_TECNICAS.json` como representación separada de la especificación vigente. Se conservan los estados de propuesta y pendiente; no cambia el alcance empírico ni se instala o implementa el stack.

M005 · 9 de noviembre de 2026 · T007: revisión documental y aclaraciones de contratos, tiempo, Ridge, inferencia y reproducibilidad. JSON actualizado a versión documental 0.1.1; incorpora también hipótesis de sección 4. No hay comprobación empírica ni aprobación automática de decisiones pendientes.

M006 · 9 de noviembre de 2026 · T008: cotejo documental; historial centralizado y propuestas históricas identificadas. JSON 0.1.2 sincronizado.

M007 · 10 de noviembre de 2026 · T009: creación, por decisión del usuario, de la subcarpeta `software/` como contenedor único del software, adaptando el árbol de 15.3 y creando el esqueleto (carpetas, `pyproject.toml`, `configs/estudio.toml`, `contratos.py` y prueba unitaria de juguete). Dependencias declaradas como propuesta sin instalar; sin entorno, datos ni resultados empíricos. JSON sincronizado a 0.1.3. El estado del árbol pasa de «especificación» a «esqueleto creado»; el resto del alcance permanece sin cambios.


## 15 Especificación técnica del software · versión revisada · T005–T008

Fecha: 9 de noviembre de 2026. Esta sección desarrolla el diseño técnico, no describe software ya construido. Son requisitos confirmados la ejecución íntegramente local, scripts para ejecutar, notebooks para explorar y explicar, modularidad, explicabilidad y SOLID. El stack concreto, los contratos y la organización siguientes son propuestas técnicas de la IA para revisión. No se han instalado dependencias ni ejecutado el análisis empírico.

### 15.1 Objetivo y límites del software

Construir un proceso reproducible que transforme noticias y precios en un panel auditable, valide dos medidas de sentimiento y produzca el análisis estadístico y predictivo definido en las secciones 5–9. Cada tabla y figura deberá poder relacionarse con sus datos, configuración y ejecución de origen.

Se priorizan comprensión, trazabilidad y corrección temporal. No se requiere servicio web, API pública, base de datos de servidor, ejecución distribuida ni sistema de negociación. La extensibilidad del código no autoriza ampliar los modelos empíricos del estudio.

### 15.2 Stack propuesto y criterio de selección

| Función | Propuesta | Motivo y condición pendiente |
|---|---|---|
| Lenguaje | Python | Ecosistema común para datos, FinBERT y estadística; versión por comprobar y fijar |
| Entorno | uv, entorno `.venv`, `pyproject.toml` y `uv.lock` | Dependencias declaradas y resolución fijada; instalación pendiente |
| Desarrollo y notebooks | VS Code, Jupyter e ipykernel | Scripts y notebooks sobre el mismo entorno local |
| Datos tabulares | pandas y PyArrow | Claridad y compatibilidad con bibliotecas; Parquet para tablas procesadas |
| Cálculo numérico | NumPy | Operaciones y gestión de aleatoriedad cuando proceda |
| Sentimiento contextual | Transformers y PyTorch | Inferencia con `ProsusAI/finbert`; revisión exacta y tokenizer pendientes |
| Panel y contrastes | linearmodels y statsmodels | Candidatos; elegir implementación tras cerrar estimador e inferencia |
| Predicción y métricas | scikit-learn | Ridge, transformaciones y evaluación lingüística y predictiva |
| Calendario bursátil | Biblioteca especializada por seleccionar | Verificar mercado, sesiones, cierres y festivos; no usar solo días laborables |
| Figuras | Matplotlib y seaborn | Gráficos exportables con etiquetas y unidades explícitas |
| Calidad | pytest y Ruff | Pruebas críticas, estilo y detección de errores estáticos |
| Versiones | Git | Trazar cambios de código y configuración; estado del repositorio por comprobar |

Se propone pandas como primera opción frente a la alternativa pandas/Polars de la sección 12. La lectura por lotes y la selección temprana de columnas y empresas deberán evitar cargar FNSPID completo en memoria. La necesidad de otra herramienta se evaluará mediante medición, sin presumir un problema de rendimiento.

Comprobar sistema operativo, Python disponible, CPU, RAM, GPU y controlador antes de fijar PyTorch y la aceleración. No asumir que disponer de un PC potente implica compatibilidad CUDA. Mantener ejecución por CPU como alternativa local. Las descargas iniciales de datos y pesos no implican procesamiento en la nube; registrar origen y licencia antes de utilizarlos.

### 15.3 Organización propuesta

Aclaración T009 (10 de noviembre de 2026): por decisión del usuario, el software vive en la subcarpeta `software/` dentro de `TFM/`; los documentos de seguimiento y la bibliografía permanecen en la raíz. El árbol siguiente se ha creado como esqueleto en T009: carpetas, `pyproject.toml` con dependencias propuestas sin instalar, `configs/estudio.toml` con pendientes declarados, `contratos.py` y una prueba unitaria de juguete del contrato. No hay código empírico ejecutable, entorno fijado, datos ni resultados.

```text
TFM/
├── AGENTS.md
├── DIARIO_IA.md
├── DOCUMENTO_MAESTRO.md
├── Bibliografia/
└── software/              ← carpeta del software (creada en T009)
    ├── README.md
    ├── pyproject.toml
    ├── uv.lock            (pendiente de generar al fijar el entorno)
    ├── configs/
    ├── src/tfm/
    │   ├── contratos.py
    │   ├── configuracion.py
    │   ├── datos/
    │   ├── validacion/
    │   ├── calendario/
    │   ├── sentimiento/
    │   ├── variables/
    │   ├── analisis/
    │   ├── graficos/
    │   └── ejecucion/
    ├── scripts/
    ├── notebooks/
    ├── tests/
    │   ├── unitarios/
    │   └── integracion/
    ├── data/
    │   ├── raw/
    │   ├── interim/
    │   └── processed/
    └── output/
        ├── documentos/
        └── runs/
```

El esqueleto ya existe en `software/` desde T009: las carpetas y ficheros de base están creados, pero los scripts, notebooks y módulos funcionales del análisis aún no existen. Conservar los documentos y materiales actuales. `raw/` conserva originales sin reescritura; `interim/` contiene productos intermedios; `processed/` contiene tablas listas para análisis. Datos, pesos, cachés, entornos y salidas voluminosas no se incorporarán automáticamente a Git; las reglas concretas de exclusión y conservación se fijarán al preparar el repositorio.

### 15.4 Responsabilidades y dependencias

| Módulo | Responsabilidad | Límite |
|---|---|---|
| `datos` | Adaptar columnas de origen, leer y escribir tablas, conservar procedencia | No calcula sentimiento ni estima regresiones |
| `validacion` | Revisar esquemas, cobertura, duplicados y etiquetado humano | No usa precios posteriores para etiquetar sentimiento |
| `calendario` | Mapear disponibilidad a sesiones y construir ventanas | No selecciona fechas por resultados bursátiles |
| `sentimiento` | Implementar diccionario y FinBERT, puntuaciones y diagnósticos | No construye objetivos bursátiles |
| `variables` | Agregar noticias y construir controles y objetivos | Mantiene separadas variables conocidas y futuras |
| `analisis` | Validación lingüística, panel, contrastes y Ridge | No modifica silenciosamente criterios de muestra |
| `graficos` | Presentar resultados con unidades y etiquetas | No redefine estimaciones ni filtra hallazgos por significación |
| `ejecucion` | Coordinar etapas, configuración, registro y artefactos | No concentra la lógica científica de los otros módulos |

`scripts/` y `notebooks/` importan el paquete `tfm`; el paquete no importa scripts ni notebooks. Las transformaciones sencillas serán funciones con parámetros explícitos. Usar clases y `typing.Protocol` cuando haya implementaciones intercambiables o recursos con estado, como el modelo cargado. Preferir composición a jerarquías profundas y evitar un módulo genérico que acumule funciones sin relación.

SOLID se concreta en responsabilidades separadas, contratos pequeños y dependencias proporcionadas desde los puntos de entrada. La lógica común no debe conocer cómo Transformers carga el modelo. Tampoco se exigirá a un diccionario ofrecer explicaciones propias de una red neuronal. Probar el comportamiento común de las implementaciones, además de sus particularidades.

Aclaración T007: `validacion` gestiona calidad de datos, protocolo de anotación y acuerdo entre evaluadores; `analisis` calcula macro F1 y matrices de errores de los sistemas frente a las etiquetas adjudicadas. Se evita duplicar la implementación de métricas entre ambos módulos. El paquete `tfm` deberá instalarse en el entorno compartido (por ejemplo, en modo editable durante desarrollo), declarando el diseño `src/` en `pyproject.toml`; no depender de modificaciones manuales de `sys.path`.

### 15.5 Contratos de datos propuestos

Los nombres siguientes son internos y provisionales; no se atribuyen al esquema real de FNSPID. Cada tabla documentará columnas, tipos, claves, nulos permitidos, unidades y reglas de validación. El adaptador conservará los valores originales antes de normalizarlos.

| Tabla | Granularidad y clave propuesta | Información mínima |
|---|---|---|
| Noticias | Una noticia, `news_id` | Titular original, procedencia, fecha original y precisión temporal |
| Asignaciones | Una pareja `news_id`–empresa | Identificador estable de empresa, ticker observado y origen de asignación |
| Precios | Empresa–sesión | Apertura, cierre, volumen y política de ajustes |
| Sentimiento | `news_id`–empresa–sistema–revisión | Etiqueta, puntuaciones nativas, incidencias y metadatos de ejecución |
| Agregados | Empresa–fecha de noticias–sistema | Intensidad positiva y negativa, neutralidad y recuentos |
| Panel | Empresa–fecha de noticias–sistema | Sesiones de inicio y fin, variables explicativas, controles y objetivos |
| Etiquetas humanas | Noticia–empresa–evaluador | Etiqueta, versión de instrucciones y resolución posterior separada |

La identidad de empresa se distingue del ticker para tratar cambios de símbolo. La política de deduplicación y el alcance de los identificadores se fijarán tras la auditoría; un hash detecta coincidencias bajo una regla concreta, no garantiza equivalencia editorial. No eliminar como duplicado un vínculo válido de una noticia con otra empresa.

Una llamada común de sentimiento recibirá registros identificados y devolverá registros vinculables por clave, nunca únicamente por posición. Validar cardinalidad, etiquetas reconocidas, textos ausentes y fallos. Conservar probabilidades de FinBERT y recuentos del diccionario con nombres distintos; no exigir que ambos produzcan probabilidades ni combinar directamente sus escalas. La clasificación referida a empresa y el tratamiento de titulares con varias empresas requieren validación explícita.

Aclaración T007 sobre claves: las claves de la tabla anterior identifican filas dentro de un artefacto y una configuración únicos. Para concatenar ejecuciones se deberá incluir `dataset_id`, revisión de medición y `run_id` según proceda; nunca sobrescribir o unir agregados de distintas revisiones solo por empresa, fecha y sistema. Las etiquetas conservarán versión del protocolo y ronda de anotación, con adjudicación separada de las etiquetas originales. Para precios de mercado se requiere además un identificador de referencia; no tratarlos como una empresa de la muestra sin distinguirlos. Los tipos, nulos y unidades siguen pendientes de concretar tras inspección del esquema real.

### 15.6 Flujo de ejecución y productos

Los nombres de scripts son propuestos y aún no existen. Cada etapa deberá poder ejecutarse por separado con configuración explícita y entradas identificadas.

| Etapa | Script propuesto | Producto y condición para avanzar |
|---|---|---|
| 0. Entorno | `00_comprobar_entorno.py` | Inventario de versiones y recursos, sin secretos ni identificadores personales innecesarios |
| 1. Auditoría | `01_auditar_datos.py` | Cobertura, licencia, calidad temporal y reporte de incidencias sobre una muestra |
| 2. Preparación | `02_preparar_datos.py` | Noticias, asignaciones y precios normalizados; muestra y exclusiones documentadas |
| 3. Sentimiento | `03_calcular_sentimiento.py` | Salidas de ambos métodos sobre las mismas claves de entrada |
| 4. Validación humana | `04_validar_sentimiento.py` | Métricas y errores una vez disponibles etiquetas independientes; selección lingüística del método principal |
| 5. Panel | `05_construir_panel.py` | Ventanas, agregados, controles y objetivos con trazabilidad temporal |
| 6. Inferencia | `06_estimar_panel.py` | Coeficientes, intervalos, contraste directo y robustez, tras fijar inferencia |
| 7. Predicción | `07_evaluar_ridge.py` | MAE y diferencias respecto a referencia por horizonte sobre fechas comunes |
| 8. Presentación | `08_exportar_resultados.py` | Tablas y figuras vinculadas a ejecuciones completas |

La muestra para etiquetar se podrá preparar tras la limpieza, antes de mostrar salidas de los sistemas a los evaluadores. Ejecutar inferencia solo cuando las reglas de medición y de análisis estén fijadas. No escoger el método principal por su asociación bursátil.

Definir expresamente el tratamiento de noticias de fin de semana y festivos: varias fechas pueden compartir apertura de entrada. El diseño conservará la fecha original y hará visible esta situación; la regla de agrupación o dependencia se cerrará antes de crear el panel definitivo. Para rendimientos a 1 y 20 sesiones, usar apertura de entrada y cierres correspondientes con ajustes compatibles; no mezclar apertura sin ajustar con cierre ajustado. Excluir o marcar ventanas incompletas con motivo explícito, sin inventar precios.

Aclaración T007: conservar fecha/hora original, zona horaria conocida y precisión de origen. No interpretar 00:00:00 como una hora real ni asignar UTC a una fecha sin zona conocida. La regla de disponibilidad y conversión al calendario del mercado deberá cerrarse antes del panel. Mantener una rejilla empresa–fecha elegible para representar ausencia de noticias; una tabla creada solo a partir de noticias no permite observar esas ausencias. El calendario de fechas elegibles y la agrupación de fechas que comparten apertura siguen pendientes; no completar intensidades ausentes con cero sin distinguir falta de cobertura, ausencia de noticias y fallo de puntuación. Ambos métodos y las tres variantes Ridge usarán una muestra común documentada; los fallos o exclusiones de un método deberán reflejarse en el conteo de esa muestra.

### 15.7 Configuración, ejecuciones y reproducibilidad

Propuesta: configuración TOML versionada con rutas relativas a la raíz del proyecto, fuentes, empresas, periodo, calendario, reglas de limpieza, versión del diccionario, revisión del checkpoint, lotes, dispositivo, semillas, controles y particiones. Los valores metodológicos pendientes permanecerán declarados como pendientes, sin introducir valores por defecto que parezcan decisiones aceptadas. Validar la configuración antes de ejecutar.

Cada ejecución creará un directorio `output/runs/<run_id>/` con configuración efectiva, registro de etapas, incidencias, tablas, figuras y un manifiesto. El manifiesto recogerá inicio y fin reales, estado, entradas y sus huellas SHA256, versiones de datos y modelos, versión de Python y dependencias, dispositivo, semillas usadas y versión del código. Si Git está disponible, registrar commit y si existen cambios sin guardar en un commit; no afirmar que un commit identifica por completo una ejecución con modificaciones locales.

Las etapas podrán reutilizar un producto solo si coinciden sus entradas, configuración y código relevantes; documentar por qué se reutiliza. Los resultados parciales se marcarán como incompletos y no sustituirán una salida válida. Los errores estructurales o temporales detendrán la etapa; las exclusiones permitidas generarán un registro con clave y motivo. Fijar semillas no garantiza igualdad bit a bit entre dispositivos o versiones de PyTorch: documentar límites de determinismo.

Aclaración T007: la reutilización también depende de versiones de dependencias, modelo/tokenizer y parámetros de ejecución relevantes. Registrar huellas de salidas y verificar su integridad antes de reutilizarlas. Identificar artefactos de etapas por su ejecución productora y el manifiesto que los consume. Para código con cambios locales, conservar una instantánea o huellas de los archivos relevantes además del commit. Usar identificadores de ejecución sin colisiones y publicar artefactos como completos solo tras escritura y validación satisfactorias. Un indicador de repositorio modificado no basta para reconstruir el código utilizado.

### 15.8 Notebooks como recorrido explicativo

Propuesta de ocho notebooks: 01 datos y calidad; 02 alineación temporal; 03 sentimiento; 04 validación humana; 05 variables; 06 análisis principal; 07 predicción secundaria; 08 síntesis de resultados. Se recupera aquí la propuesta conversada sin reconstruir una entrada retrospectiva en el diario.

Cada notebook incluirá pregunta, entradas y procedencia, método y supuestos, ejemplo concreto, resultados y comprobaciones, interpretación y límites. Importará funciones del paquete y leerá artefactos de una ejecución identificada. Deberá poder ejecutarse en orden desde un kernel limpio, sin variables ocultas, rutas absolutas personales ni cambios de directorio improvisados. Los pasos costosos se ejecutarán mediante scripts; el notebook explicará y examinará sus productos.

Los ejemplos seguirán titulares desde origen hasta puntuación y agregación; después mostrarán cómo esas observaciones entran en el panel. No atribuir una predicción individual al modelo de regresión de forma causal. Mostrar desacuerdos, ausencias y errores junto a ejemplos correctos; no seleccionar únicamente casos que favorezcan un sistema. Las conclusiones permanecerán pendientes hasta revisar resultados reales.

### 15.9 Explicabilidad en tres niveles

1. Software: funciones y módulos con entradas, salidas, condiciones, supuestos y ejemplos; instrucciones de ejecución y mapa de dependencias.
2. Medición: diccionario con términos activados, denominadores y negación según regla fijada; FinBERT con checkpoint, tokenización, truncamiento, etiquetas y probabilidades. Las probabilidades no explican su mecanismo interno. Atribuciones de tokens no forman parte del alcance por defecto y requerirían justificar su método y límites.
3. Análisis: definición y escala de variables, coeficientes, incertidumbre, contraste de asimetría y límites observacionales; para Ridge, transformación ajustada en entrenamiento y comparación con la referencia. La magnitud de un coeficiente no es una medida causal ni basta por sí sola para ordenar importancia entre variables correlacionadas.

Todo truncamiento, descarte o transformación relevante deberá ser observable. No registrar únicamente un indicador agregado cuando impida entender de dónde procede el resultado.

### 15.10 Comprobaciones críticas propuestas

| Área | Comprobación con sentido científico o técnico |
|---|---|
| Identidad y uniones | Claves únicas según granularidad; detectar uniones muchos-a-muchos imprevistas y pérdida de registros |
| Calendario | Casos de viernes, festivo y fin de semana; sesión inicial y vigésima contadas sin desplazamientos |
| Rendimientos | Cálculos sobre precios sintéticos conocidos, tramo 1–20 y ajustes compatibles |
| Disponibilidad | Controles previos conocidos al inicio; ausencia de información futura en predicción |
| Sentimiento | Conservación de claves, etiquetas y puntuaciones válidas; misma muestra para ambos métodos |
| Ausencias | Separación explícita entre cero noticias, neutralidad y dato faltante |
| Particiones | Fechas completas para todas las empresas; ninguna etiqueta cruza fronteras; transformaciones ajustadas solo con entrenamiento |
| Inferencia | Contraste de suma de coeficientes y extracción coherente de incertidumbre según estimador elegido |
| Integración | Recorrido pequeño con datos sintéticos identificados como tales, sin confundirlos con resultados empíricos |
| Explicación | Notebooks ejecutables desde sesión limpia y tablas/figuras vinculadas al manifiesto correspondiente |

Son criterios de pruebas futuras, no comprobaciones ya superadas. Priorizar los riesgos de alineación, fuga de información, escalas y uniones frente a pruebas que solo reproduzcan el código.

### 15.11 Fases y condiciones de cierre

1. Cerrar diseño y stack; comprobar entorno local. Entregable: configuración de dependencias fijada, instrucciones y diagnóstico de compatibilidad.
2. Auditar una muestra y su licencia. Entregable: cobertura, incidencias y decisiones de muestra y precios justificadas, antes de descargar o procesar innecesariamente todo el conjunto.
3. Implementar preparación, calendario y sentimiento. Entregable: salidas trazables sobre una muestra común y comprobaciones críticas superadas.
4. Obtener validación humana y fijar medición. Entregable: etiquetas, acuerdo, errores y criterio de medida principal sin consultar asociaciones bursátiles.
5. Cerrar inferencia, controles, multiplicidad y particiones. Entregable: especificación versionada antes de examinar resultados de hipótesis y prueba predictiva.
6. Ejecutar y explicar. Entregable: ejecuciones identificadas, resultados completos, notebooks y registro de limitaciones y desviaciones.

Pendientes que impiden cerrar toda la especificación: hardware y versiones; licencia y acceso real a datos; empresas y periodo; calendario y reglas de fechas no bursátiles; referencia de mercado y ajustes; diccionario y checkpoint exactos; negación, agregación y comparabilidad de intensidades; disponibilidad del segundo evaluador; estimador e inferencia con unas diez empresas y ventanas solapadas; controles, particiones y multiplicidad. Ninguno se presenta como resuelto por esta redacción.

### 15.12 Revisión técnica documental · T007 · 9 de noviembre de 2026

La revisión detecta omisiones de contrato y reproducibilidad, no fallos de software ejecutado. Se aclaran en 15.4–15.7 responsabilidades, instalación del paquete, ámbito de claves, zonas horarias, representación de ausencias, muestra común y reutilización de artefactos. Estas aclaraciones técnicas no sustituyen decisiones metodológicas pendientes.

Condiciones adicionales que se deberán cerrar y comprobar antes de ejecutar resultados:

- FinBERT: obtener el mapa de etiquetas desde la configuración del checkpoint, sin suponer el orden de índices; fijar tokenizer, revisión, longitud máxima y truncamiento; usar modo evaluación y sin cálculo de gradientes. Probar que cambiar el tamaño del lote conserva claves y resultados dentro de tolerancia. El modelo clasifica el texto recibido y no se vuelve específico de empresa por añadir una clave; decidir el tratamiento de titulares con varias empresas tras validación lingüística, sin introducir silenciosamente otro modelo.
- Rendimientos: fijar simples o logarítmicos y unidades. Si se eligen simples, `r_1 = cierre_1/apertura_entrada - 1`, `r_20 = cierre_20/apertura_entrada - 1` y `r_1_20 = cierre_20/cierre_1 - 1`; por tanto `(1+r_20) = (1+r_1)*(1+r_1_20)`. No sustituir el tramo por `r_20-r_1`. Verificar coherencia de dividendos y splits; las fórmulas son definiciones condicionales, no aprobación de un tipo de rendimiento.
- Ridge: dividir por fechas de disponibilidad y purgar observaciones cuyo fin de etiqueta cruce la frontera del conjunto siguiente; comprobar los intervalos reales, sin confiar únicamente en un número fijo de filas o en `TimeSeriesSplit`. Todas las empresas de una fecha permanecen juntas. Fijar búsqueda de alpha y selección solo con entrenamiento/validación; imputación, escalado y selección de variables dentro del proceso ajustado en entrenamiento. Reservar prueba final; no reutilizarla para decidir reglas, sistemas o hiperparámetros.
- Inferencia: con unas diez empresas, no asumir que errores agrupados por empresa proporcionan automáticamente inferencia fiable. Justificar el tratamiento de pocos grupos, dependencia entre empresas, solapamiento a veinte sesiones y multiplicidad antes de resultados. Sin resolver esto, la inferencia principal permanece bloqueada; elegir una biblioteca no lo resuelve.
- Validación humana: los titulares de evaluación no se usarán para ajustar reglas de negación, umbrales o agregación y después informar desempeño como si fueran una evaluación independiente. Si se ajustan reglas con anotaciones, separar desarrollo y evaluación y documentar el tamaño efectivo; estrategia y disponibilidad de evaluadores pendientes.
- Información histórica: documentar fechas y corpus conocidos del diccionario y checkpoint frente al periodo de estudio. No presentar el resultado como predicción históricamente ejecutable si no puede descartarse exposición posterior del sistema de sentimiento; distinguir evaluación retrospectiva de disponibilidad histórica. La partición cronológica de Ridge no elimina este riesgo.

No se certifica ausencia de errores ni compatibilidad del stack: no hay datos auditados, entorno fijado ni implementación empírica. La revisión documental reduce ambigüedades y establece condiciones verificables para la implementación.

La revisión independiente confirma además tres decisiones de contrato por cerrar: Panel en formato ancho con objetivos diferenciados o largo con horizonte en la clave; población de filas y ponderación cuando varias fechas comparten apertura, para evitar ponderar accidentalmente más un mismo evento; y política Ridge de intercepto, codificación de empresa y reentrenamiento final. La elección de alpha por variante y horizonte y cualquier reajuste con entrenamiento más validación deberán quedar fijados antes de acceder a prueba, preservando la purga temporal correspondiente. No se selecciona ninguna de estas alternativas mediante esta revisión.



## Biblioteca local de artículos

Se han descargado ocho textos de las referencias recomendadas en `Bibliografia/`. `Bibliografia/LEEME.md` identifica las fuentes y las versiones de trabajo; `Bibliografia/manifest.json` contiene tamaños, páginas y huellas SHA256. Algunos manuscritos son anteriores al artículo publicado. Son documentos de lectura, no datos empíricos del estudio. Esta gestión bibliográfica no se añade al diario técnico, conforme al alcance solicitado.


Actualización bibliográfica · 9 de noviembre de 2026: se incorporan las referencias de Tetlock (2011), Bask, Forsberg y Östling (2024), y Loughran y McDonald (2020). Los dos primeros PDF están descargados en `Bibliografia/`; el tercero queda enlazado y pendiente de descarga por bloqueo HTTP 403 del editor. La biblioteca contiene ahora diez PDF y una referencia adicional sin PDF. Fuentes y estados en `Bibliografia/LEEME.md` y `manifest.json`. Las dos nuevas descargas se han comprobado por firma PDF, tamaño y SHA256; lectura y revisión visual pendientes. No cambia la especificación técnica ni se genera entrada en el diario técnico por esta gestión bibliográfica.


9 de noviembre de 2026: incorporado el catálogo de los 31 enlaces visibles en Related Research Data de Heston y Sinha, en `Bibliografia/Heston_Sinha_Related_Research_Data.md` y `.json`. Son publicaciones enlazadas por Scholix/OpenAIRE; no se han identificado como datasets. Cinco cuentan con copias locales relacionadas y 26 quedan pendientes de PDF. No modifica datos ni método del estudio.
