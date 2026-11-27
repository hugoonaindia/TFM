# Validación del recorrido científico T178

27 de noviembre de 2026. Petición: «vamos con la validacion del recorrido completo». Código de partida `83bc5b9`; cierre T177 con huella `ce10d486e004fc2a8ee89c34450292ccc4f0a3c47758df0b556d6aef9167f7b6`.

## Resultado y alcance

Recorrido técnico completado sobre una muestra real de 3.977 titulares de las 50 empresas, con representación de los diez años 2010–2019. No es el estudio definitivo sobre los 13.042.040 titulares ni una certificación de rendimiento a escala. Se conservaron intactos el código de producción, los originales, T173/T175/T177 y las bases operativas. Todos los productos nuevos están en `pruebas/T178/`.

## Comprobaciones ejecutadas

- Trece suites internas superadas, incluidos población, medición, ciencia, Ridge, publicación e integración; tres grupos complementarios de aceptación superados. No se regeneró la matriz V01–V58 completa; los parciales históricos no se declaran cerrados.
- Callbacks de interfaz superados sin ventana; AST de ambos archivos y guiones correcto, Ruff con `E9,F63,F7,F82` sin hallazgos. No se hizo revisión visual interactiva.
- Lector de población T177 superado con reproducción documental; huellas nuevas correctas de base (19.754.397.696 bytes), precios, diccionario LM y los cinco archivos FinBERT congelados.
- Comprobación nueva del CSV de precios: 131.478 filas, 51 series, 2.578 fechas comunes, precios positivos/finitos y cero duplicados.
- Extracción determinista por empresa, año y meses de fin de trimestre, ordenando por `news_id` y tomando `1+(mes//3%3)` titulares. No se usaron sentimiento ni retornos. Se preservan noticias, asignaciones, mapeos y procedencias reales; sus filas se contrastaron contra originales en solo lectura.
- La primera comprobación del guion exigía erróneamente los 500 pares empresa-año. La muestra tiene 498, faltando `sec:1065280` y `sec:2012383` en 2010 dentro de los meses seleccionados. Se corrigió solo el guion de prueba y se conserva el intento fallido. No se rellenan noticias ni se cambia la población. Una primera consulta de contraste fue detenida para limitar su comparación a las claves de la muestra y reducir el consumo.
- Calendario XNYS exportado/reimportado para 3.977 noticias: sin disponibilidad ausente ni noticias sin empresa. Importados los 131.478 precios congelados.
- FinBERT real de la revisión T177 y diccionario oficial LM real aplicados a los mismos titulares, con evaluación automática de integridad; sin etiquetas humanas ni validación de precisión semántica.
- Dos paneles completos de 125.800 filas cada uno. La cobertura de fuente permanece desconocida (`observed_news_only`): una sesión sin noticia en esta muestra no se convierte en neutral ni en ausencia acreditada de noticias.
- D10 ejecutado con ambos métodos y principal más tres sensibilidades preespecificadas. Muestra común: 3719 claves, 50 empresas y 819 sesiones. Etapas bloqueadas: {}. La muestra no se usa para conclusiones bursátiles ni para modificar D10.
- Ridge ejecutado con tres variantes y cortes T159. Particiones: {"test": 732, "train": 2249, "validation": 738}. Comprobadas claves disjuntas y reproducidos MAE y aciertos direccionales desde las predicciones.
- Contraste independiente de retornos desde precios, identidad compuesta de retornos y OLS mediante `numpy.linalg.lstsq` sobre las matrices archivadas. Guardas de publicación de medición/panel superadas sobre los datos reales de la muestra. La publicación transaccional se probó con fixtures en la suite `publicacion`; no se activó una revisión operativa con estos resultados de muestra.

## Entorno y pasos pendientes

Python 3.14.7, DuckDB 2.0.0, torch 2.11.0+cpu, transformers 4.57.6, NumPy 2.5.5 y exchange-calendars 4.11.3, en entornos temporales uv. Se usaron los pesos locales con `HF_HUB_OFFLINE=1`. El sandbox bloqueó el acceso inicial a cachés; las ejecuciones necesarias se realizaron con escalación aprobada.

El equipo reconoce la RTX 5070 Ti, pero el entorno probado instala PyTorch CPU: `torch.cuda.is_available()` devuelve falso. Antes de ejecutar el corpus completo se debe preparar y comprobar un entorno CUDA coherente con las dependencias decididas. Tampoco se ha medido aún el consumo de memoria del camino `fetchall`/agrupación de 13 millones de titulares, deuda ya documentada; la muestra no acredita esa escala. Continúan pendientes la revisión humana independiente de los expedientes, la ejecución definitiva y su interpretación académica. Sin commit ni push.

## Evidencia local

`suites.json`, `grupos_aceptacion.json`, `interfaz.log`, `insumos.json`, `precios.json`, `muestra_manifest.json`, `recorrido.json`, `verificacion_independiente.json`, `resultado_validacion.json`, configuraciones y productos por etapa en `pruebas/T178/`.
