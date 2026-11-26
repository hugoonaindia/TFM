# Revisión del proyecto, lógica, matemáticas y respaldo documental · T174

25 de noviembre de 2026. Petición: «revisa el proyecto , la logica, las matematicas las posibles alucinaciones».

Revisado el árbol de trabajo sobre `aa7215a`, con los cambios locales T168–T173. SHA256 de `software/backend.py`: `f6d47a3e7f1ac4d861f1d03799eab167d1c6d1e0d19e7e566b8893a3f79da13c`. Se contrastaron maestro, protocolo aprobado, diario, código y artefactos archivados. Tres revisores independientes cubrieron matemáticas, población/trazabilidad y flujo de datos. La coordinación ejecutó las suites y volvió a comprobar los precios y el inventario documental.

La revisión encuentra dos problemas prioritarios de integridad/acreditación y tres defectos de ejecución o comparación. No se acredita un error nuevo en las fórmulas numéricas contrastadas. El análisis definitivo sigue pendiente; esta revisión no certifica la elegibilidad histórica de las 50 empresas ni la precisión de FinBERT.

## Hallazgos

### 1. P1 · El traslado de la raíz permite escribir sobre revisiones publicadas

En `software/backend.py:6365–6379`, `_exigir_copia_trabajo` localiza el registro SQLite, pero compara la ruta solicitada únicamente con las rutas absolutas almacenadas en `revisions.path`. Copiar la raíz sin reubicar ese registro deja la copia publicada fuera de la protección.

Reproducción sintética: la base original fue bloqueada como inmutable. Se copió la raíz a otro directorio manteniendo SQLite; la guarda admitió `nueva_raiz/bases/fixture/datos.duckdb`. `importar_precios` insertó una cotización directamente en ella y cambió su SHA256. No se modificó ninguna revisión real.

**Corrección propuesta:** reconocer la identidad de revisión y su ubicación dentro del registro trasladado, además de las rutas originales; bloquear las escrituras mientras la reubicación del registro no esté validada. Ver `pruebas/T174/flujo/repro_inmutabilidad_traslado.py` y `resultado_inmutabilidad_traslado.json`.

### 2. P1 documental · El cierre histórico T173 excede la evidencia archivada

`pruebas/T173/preparar_expedientes.py:107–120` comprueba el estado de incorporación del snapshot SEC actual, crea una ficha propia con una URL y `source_kind: historical SEC filing`, y marca la identidad como `verified`. Un original histórico es opcional en ese recorrido. El selector de producción comprueba que los archivos citados existen y coinciden con su huella; no acredita el contenido histórico de una ficha redactada por el propio preparador.

El inventario de las 50 elegibles contiene seis empresas con algún PDF en `identity_evidence`: cinco informes de 2019 —JPM, AAPL, MS, MCO y GS— y el documento de reorganización BLK de 2024. Los 118 intentos de informes adicionales permanecen `pending`. La presencia de un PDF tampoco certifica por sí sola todos los hechos requeridos.

Casos verificables: las exclusiones AVGO y BKR se materializan en fichas propias con URL (`fichas/sec-1730168.json` y `sec-1701605.json`), creadas en las líneas 128–137 del preparador. La continuidad CI se apoya en `fichas/CI-continuidad.json`, que contiene una afirmación y una URL, sin el original de esa presentación en su referencia de continuidad.

**No se ha demostrado que esas afirmaciones históricas sean falsas.** Se demuestra que el archivo local no basta para reproducir la acreditación proclamada. Una URL y un resumen generado no sustituyen al documento consultado ni prueban que se haya leído. Esto afecta tanto a inclusiones como a exclusiones anteriores al puesto 61 y, por tanto, al corte DUK.

**Corrección propuesta:** conservar el cierre T173 como artefacto de selección técnica, pendiente de reacreditación documental. Archivar las fuentes primarias y localizar los pasajes que justifican identidad, domicilio, clase y continuidad; volver a ejecutar el cierre si cambia algún dictamen. El maestro se actualiza con esta limitación sin borrar el registro histórico de T173.

### 3. P2 · El manifiesto congelado no se puede ejecutar desde la ubicación actual

`pruebas/T173/cierre-validado/poblacion_congelada.json` mantiene rutas bajo `C:\Users\hugoo\Desktop\TFM`. Las referencias a la base con calendario, los precios congelados y LM no existen en esas rutas; los archivos correspondientes sí existen bajo `D:\proyectos\TFM`.

`leer_poblacion_definitiva` admite el documento y su correspondencia con el informe, pero `pruebas/T168/ejecutar_estudio.py:18`, llamado desde la línea 35, falla al resolver la primera referencia con `strict=True`. No se ejecutó el lanzador completo ni se inició inferencia real.

**Corrección propuesta:** añadir resolución reproducible de rutas trasladadas con verificación de huellas y del registro de publicación. Revalidar el manifiesto y sus referencias antes del estudio; no editar rutas silenciosamente ni alterar los originales archivados. Evidencia: `pruebas/T174/verificacion_evidencia.json`.

### 4. P2 · D10 no garantiza la misma muestra entre LM y FinBERT

En `software/backend.py:5380–5387`, `common_filter` exige los horizontes solicitados dentro de una sola medición. No intersecta las claves elegibles de las dos mediciones, como exige la comparación de métodos del maestro.

Se extrajo la consulta SQL real y se ejecutó en DuckDB en memoria con doce claves por método y los tres retornos disponibles. Un único `score_gap` en LM produjo once filas LM y doce FinBERT. La comparación puede atribuir al método diferencias debidas a la composición de la muestra. Ridge sí realiza una intersección entre métodos.

**Corrección propuesta:** congelar las claves comunes de ambas mediciones y todos los horizontes comparados, conservar la pertenencia y publicar las pérdidas por motivo. No se ha cuantificado este problema en la población real. Evidencia: `pruebas/T174/math/revisar_memoria.py` y `resultado_memoria.json`; la reproducción cubre el filtro real, no todo el recorrido del panel.

### 5. P2 · El cierre comprueba presencia de SPY, pero no su cobertura

En `software/backend.py:4727–4728`, basta que `prices['SPY']` tenga alguna fila. Con un calendario sintético de veinte sesiones, cincuenta empresas con 20/20 y SPY con 1/20, `cerrar_poblacion_estudio` devolvió `complete` y cero bloqueos.

**Corrección propuesta:** definir y verificar la cobertura y los extremos necesarios de SPY antes de declarar completo el cierre. Este defecto no invalida los precios SPY de T173: su serie real tiene las 2.578 sesiones. Evidencia: `pruebas/T174/trazabilidad/reproduccion_spy.json` y `verificar_poblacion.py`.

## Matemáticas, datos y pruebas contrastados

- OLS y covarianza agrupada en dos vías coincidieron con una reconstrucción independiente mediante matrices de productos y sumas por grupo. Ridge coincidió con la solución centrada y escalada. La distribución t coincidió con las expresiones cerradas de los grados de libertad 1 y 2. Semilla del diseño sintético: 174. No equivale a una prueba de validez inferencial del estudio observacional.
- Las suites `ciencia` e `integracion` también comprobaron las ventanas de rendimientos, el contraste ponderado con covarianza cruzada y las regresiones de HAC/PSD incorporadas al proyecto. La revisión de código no identificó otro defecto matemático nuevo acreditado.
- Se reprodujeron las **131.478 filas de precios**, 51 instrumentos con 2.578 sesiones cada uno, desde los JSON Yahoo archivados reubicando el prefijo de lectura C→D. Cero discrepancias de apertura ajustada, cierre ajustado o referencia de origen; cero huellas incorrectas entre los 51 originales. Es trazabilidad y consistencia de transformación, no certificación externa de la exactitud histórica del proveedor.
- Pasaron doce suites: `contratos`, `auditoria`, `tratamientos`, `duckdb`, `limpieza`, `medicion`, `ciencia`, `ridge`, `publicacion`, `e2e`, `integracion` y `poblacion`. Pasaron los tres grupos específicos de aceptación y los callbacks de interfaz. Ruff pasó con `E9,F63,F7,F82,F841,B023`; ambos archivos Python se analizaron sintácticamente. No hubo revisión visual interactiva.
- `fuente` falló en el sandbox con `E_PUBLISH` al publicar el CSV. No se repitió fuera de él ni se atribuye el fallo a producción sin reproducción adicional. `uv --offline` también falló por permisos de su caché; las comprobaciones posteriores usaron directamente el entorno ya instalado, Python 3.14.7, NumPy 2.5.5 y DuckDB 2.0.0.
- La huella inicial de la sección 15 coincidió con el JSON. Al registrar esta revisión se actualizan versión documental y huella. No se volvió a generar la matriz V01–V58 completa; las suites y los grupos frescos no convierten los nueve parciales históricos en aprobados.

## Afirmaciones que siguen sin acreditarse

No hay resultados definitivos del FNSPID completo, precisión medida de FinBERT contra etiquetas independientes ni certificación causal. El desacuerdo entre LM y FinBERT no mide exactitud; la proyección de una puntuación de titular a varias empresas no constituye sentimiento específico de cada una. Son límites declarados del protocolo, no hallazgos nuevos ni motivos para atribuir resultados inexistentes.

Las dependencias entre ventanas solapadas, el número finito de grupos, la selección por disponibilidad y el uso de recursos lingüísticos posteriores al periodo siguen limitando la interpretación. Superar una prueba numérica no elimina esos límites.

La revisión no consultó de nuevo las URLs históricas ni ejecutó modelos o el estudio completo. El primer intento de reproducción matemática en disco quedó interrumpido por `WinError 5`; el revisor automático rechazó ejecutarlo fuera del sandbox por interpretar que la escritura contradecía la revisión de solo lectura. No se reintentó esa acción. La comprobación pertinente se completó mediante la consulta real en memoria; los restos del primer fixture no se cuentan como evidencia de ejecución completa.

## Resultado y archivos

No se cambió código de producción, no se alteraron las bases reales ni la población congelada, y no se hizo commit o push. Se guardaron informe y reproducciones bajo `pruebas/T174/`, más el registro acumulativo en diario, maestro, JSON e instrucciones. Quedan pendientes las cinco correcciones/reacreditaciones antes de presentar el recorrido definitivo como validado.
