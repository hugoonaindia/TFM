# Revisión del proyecto, lógica, matemáticas y respaldo documental — T174

25 de noviembre de 2026. Petición: “revisa el proyecto, la lógica, las matemáticas y las posibles alucinaciones”.

Revisado el árbol de trabajo sobre `aa7215a`, con los cambios locales T168–T173. SHA256 de `software/backend.py`: `f6d47a3e7f1ac4d861f1d03799eab167d1c6d1e0d19e7e566b8893a3f79da13c`. Se contrastaron maestro, protocolo aprobado, diario, código y artefactos archivados. Tres revisores independientes cubrieron matemáticas, población/trazabilidad y flujo de datos. La coordinación ejecutó las suites y volvió a comprobar los precios y el inventario documental.

La revisión encuentra dos problemas prioritarios de integridad/acreditación y tres defectos de ejecución o comparación. No se acredita un error nuevo en las fórmulas numéricas contrastadas. El análisis definitivo sigue pendiente; esta revisión no certifica la elegibilidad histórica de las 50 empresas ni la precisión de FinBERT.

## Hallazgos

### 1. P1 — El traslado de la raíz permite escribir sobre revisiones publicadas

En `software/backend.py:6365–6379` (referencia de la revisión original), la lógica de protección comparaba rutas de forma insuficiente frente a copias/movimientos del árbol. Se documentó que copiar la raíz sin reubicar el registro asociado podía dejar una copia publicada fuera de la protección.

**Corrección propuesta (en T174):** reconocer identidad de revisión y ubicación dentro del registro trasladado, además de rutas originales; bloquear escrituras mientras la reubicación no esté validada. Ver artefactos en `pruebas/T174/flujo/` y `resultado_inmutabilidad_traslado.json` según conste.

### 2. P1 documental — El cierre histórico T173 excede la evidencia archivada

El preparador de expedientes podía crear fichas propias y marcar identidad como verificada en ciertos flujos históricos, mientras que el cierre de producción verifica existencia y huellas de archivos citados pero no sustituye la lectura/acreditación de fuentes primarias. El inventario de elegibles incluía PDFs de años concretos y otros intentos pendientes; la presencia de un PDF no certifica por sí sola todos los hechos requeridos (identidad, domicilio, clase, continuidad, etc.).

**No se ha demostrado que afirmaciones históricas sean falsas.** Se demuestra que el archivo local no basta para reproducir la acreditación proclamada sin fuentes primarias verificables y pasajes localizados.

**Corrección propuesta:** tratar el cierre T173 como selección técnica pendiente de reacreditación documental; archivar fuentes primarias y pasajes justificativos; reejecutar el cierre si cambia algún dictamen.

### 3. P2 — El manifiesto congelado no se puede ejecutar desde la ubicación actual

`pruebas/T173/cierre-validado/poblacion_congelada.json` contenía rutas absolutas de otra máquina/ruta. Referencias a base con calendario, precios congelados o LM podían no existir en la ruta actual; al resolver con `strict=True` el lanzador fallaba. No se ejecutó el estudio completo en esa comprobación.

**Corrección propuesta:** resolución reproducible de rutas trasladadas con verificación de huellas y registro de publicación; no editar rutas silenciosamente.

### 4. P2 — D10 no garantiza la misma muestra entre LM y FinBERT

El filtro de muestra común debía intersectar claves elegibles entre mediciones y horizontes comparados (según diseño del estudio). Se identificó riesgo de comparar conjuntos distintos si no se congelaba la intersección adecuada; Ridge sí realizaba intersección en el flujo revisado. Cuantificación en población real pendiente en ese momento.

**Corrección propuesta:** congelar claves comunes de ambas mediciones y horizontes comparados, conservar pertenencia y publicar pérdidas por motivo.

### 5. P2 — El cierre comprueba presencia de SPY, pero no su cobertura suficiente

La comprobación de presencia de `SPY` era insuficiente si no se verificaba cobertura/extremos frente al calendario requerido. El defecto no invalidaba series reales con cobertura completa, pero sí la lógica de “completo” si se usaba mal.

**Corrección propuesta:** definir y verificar cobertura y extremos necesarios de SPY antes de declarar cierre completo.

## Matemáticas, datos y pruebas contrastados (resumen)
- Coincidencias reportadas en reconstrucciones independientes para OLS/covarianza agrupada en dos vías, Ridge centrado/escalado y distribución t en grados de libertad pequeños del diseño sintético. No equivale a validez inferencial del estudio observacional completo.
- Suites y grupos mencionados en la revisión original pasaron en ese contexto (doce suites, tres grupos específicos y callbacks de interfaz según texto original); Ruff y compilación sintáctica indicados en verde. `fuente` falló en sandbox por `E_PUBLISH` en esa ejecución; no se extrapoló a producción sin más pruebas.
- Reproducción de 131.478 filas de precios desde JSON archivados con verificación de consistencia reportada (sin discrepancias en los campos contrastados en esa comprobación), como trazabilidad de transformación.

## Afirmaciones que siguen sin acreditarse
No hay resultados definitivos del FNSPID completo, precisión medida de FinBERT contra etiquetas independientes certificada en ese cierre, ni certificación causal. Limitaciones metodológicas declaradas (ventanas solapadas, pocos grupos, selección por disponibilidad, recursos lingǜísticos posteriores al periodo, etc.) siguen vigentes.

## Resultado y archivos
No se cambió código de producción en la intervención descrita, no se alteraron bases reales ni la población congelada, y no se hizo commit/push en ese momento. Quedaron pendientes las correcciones/reacreditaciones indicadas antes de presentar el recorrido definitivo como validado.
