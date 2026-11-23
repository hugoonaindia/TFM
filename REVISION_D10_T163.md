# Sensibilidad de la covarianza D10 y regla de inferencia preespecificada · T163

23 de noviembre de 2026 · usuario: «adelante con tus recomendaciones» (tras la explicación sobre muestra y covarianza) · base: T162, `main` `9f4efd9` con las correcciones de T162 en el árbol de trabajo.

> **Actualización T164:** la revisión metodológica fijó 20 rezagos HAC para `r_20`/`r_1_20` (5 para `r_1`) y recalculó `sensibilidad_covarianza.json` con el contraste correcto `0,01(β_P + β_N)`. Los informes de `pruebas/T163/hac/` se regeneraron con esa regla. Ver `REVISION_METODOLOGICA_T164.md`.

**Conclusión:** una muestra mayor no garantiza que la covarianza two-way sea definida positiva. En el piloto T157 los autovalores negativos persisten al reducir filas, empresas o fechas, y desaparecen solo con una parametrización distinta (efectos fijos absorbidos). Queda preespecificada y ejecutada una regla de inferencia con contraste principal sobre ese bloque, sensibilidad HAC y diagnóstico público.

## 1. Sensibilidad numérica sobre T157

Entrada: los seis `matriz_analisis.json` de `pruebas/T161/*/clip_eigenvalues_to_zero/`. Reconstrucción independiente del diseño (QR/pinv), covarianza CGM `V_empresa + V_sesión − V_intersección` y conteo de autovalores con tolerancia relativa `1e-10 · max|λ|`. Semilla 42. Sin escritura en `analisis.duckdb`.

| Método · objetivo | Base (n=1491, 30 empresas) | 75 % filas | 50 % filas | 20 empresas | 10 empresas | Efectos absorbidos |
|---|---:|---:|---:|---:|---:|---:|
| FinBERT `r_1` | 17 (−2,34e−05) | 15 (−3,38e−05) | 12 (−1,07e−05) | 11 (−1,88e−05) | 5 (−1,36e−05) | 0 (+2,02e−08) |
| FinBERT `r_20` | 16 (−1,23e−04) | 16 (−1,31e−04) | 14 (−1,20e−04) | 12 (−1,15e−04) | 5 (−1,09e−04) | 0 (+1,74e−06) |
| FinBERT `r_1_20` | 15 (−1,98e−04) | 15 (−1,25e−04) | 12 (−3,36e−04) | 10 (−1,26e−04) | 5 (−9,75e−05) | 0 (+1,74e−06) |
| LM `r_1` | 16 (−2,52e−05) | 16 (−1,63e−05) | 12 (−2,32e−05) | 11 (−2,10e−05) | 6 (−1,69e−05) | 0 (+1,79e−08) |
| LM `r_20` | 16 (−1,31e−04) | 16 (−1,45e−04) | 12 (−1,94e−04) | 12 (−1,38e−04) | 5 (−1,20e−04) | 0 (+1,01e−06) |
| LM `r_1_20` | 15 (−2,10e−04) | 15 (−3,41e−04) | 12 (−2,19e−04) | 10 (−1,48e−04) | 6 (−1,09e−04) | 0 (+1,03e−06) |

Cada celda muestra `autovalores negativos (autovalor mínimo)`. El recuento **no cae a cero** en ningún escenario con la parametrización original: al halvese las filas quedan 12–14 negativos y al reducirse a 10 empresas quedan 5–6. Tampoco es monotónico: en FinBERT `r_1_20` el mínimo empeora al reducir filas. La causa es la resta CGM de muestra finita, no el número de observaciones.

Reescalado de la matriz por `1e-12`, `1` y `1e12`: con el umbral absoluto `−1e-10` el caso `1e-12` declara **cero** negativos en los seis ajustes; con la tolerancia relativa se detectan los mismos 15–17 negativos en las tres escalas. El diagnóstico ya no depende de las unidades.

El bloque `P`, `N`, `news_count` con efectos de empresa absorbidos y corrección `k=33` es definido positivo en los seis ajustes; su autovalor mínimo va de `1,79e−08` a `1,74e−06`. Evidencia: `pruebas/T163/sensibilidad_covarianza.json`.

## 2. Regla de inferencia preespecificada

Aprobada por el usuario antes de observar la ejecución definitiva (aún pendiente):

1. **Contraste principal**: efectos de empresa absorbidos (media por empresa en `P`, `N` y controles), agrupación two-way empresa/sesión, `covariance_adjustment="none"`, `k` completo de la parametrización dummy. Si el bloque no es PSD, el ajuste se **bloquea** con `E_MATRIX_SINGULAR`: no se recorta silenciosamente la salida principal.
2. **Sensibilidad A**: diseño dummy completo, two-way con recorte PSD documentado (`clip_eigenvalues_to_zero`), informando de la empresa omitida y de la variación del p-valor.
3. **Sensibilidad B**: `cluster_firm_hac` (agrupación empresa con Newey–West sobre puntuaciones agregadas por fecha; pesos de Bartlett, `hac_lags=5`), sin recorte si es PSD.
4. **Diagnóstico obligatorio** en todo ajuste: autovalor mínimo, número de negativos, escala y tolerancia, `cᵀVc` con matriz original y efectiva, empresa omitida y huella del diseño.
5. La populación definitiva de 50 empresas (2010–2019) se ejecutará con esta regla; no se seleccionará entre variantes por su resultado.

## 3. Implementación

- `contraste_lineal` y `ajustar_covarianza_psd` usan tolerancia relativa `1e-10 · max|λ|` y comprueban la simetría con la misma escala. Cierre del hallazgo ⚠ REV-1-012 de T162.
- `analizar_asociaciones` acepta `fixed_effects="absorb_company"`: construye el diseño sin intercepto ni dummies, resta la media por empresa a regresores y objetivo, y mantiene `k` completo en la corrección de muestra finita (`correction_k` en `_estimar_ols`).
- Nueva covarianza `cluster_firm_hac` con `hac_lags` configurable; registrada en la plantilla `p10_config.json`, que ahora propone la regla principal y las dos sensibilidades (`confirmed: False` hasta la ejecución definitiva).
- La salida incorpora `psd_diagnostics` con todos los campos del punto 4. Regresiones en `_verificar_covarianza_t163()` dentro de la suite `ciencia`.

## 4. Ejecución sobre el piloto con la regla aprobada

CLI `asociaciones` sobre `pruebas/T157/analisis.duckdb` (solo lectura), FinBERT, tres horizontes, n=1491, sin mutar la base:

| Regla | Objetivo | Autovalores negativos | Mínimo | Varianza del contraste | p Bonferroni | Rechaza |
|---|---|---:|---:|---:|---:|---|
| Principal (absorbidos + two-way) | `r_1` | 0 | +2,02e−08 | 3,97e−10 | 0,864809 | No |
| Principal | `r_20` | 0 | +1,74e−06 | 1,58e−08 | 1,000000 | No |
| Principal | `r_1_20` | 0 | +1,74e−06 | 1,57e−08 | 1,000000 | No |
| HAC (5 rezagos) | `r_1` | 0 | +3,48e−07 | 8,75e−10 | 1,000000 | No |
| HAC (20 rezagos, T164) | `r_20` | 0 | +2,72e−06 | 2,86e−08 | 1,000000 | No |
| HAC (20 rezagos, T164) | `r_1_20` | 0 | +2,76e−06 | 2,95e−08 | 1,000000 | No |

Evidencia en `pruebas/T163/`: `primario.json`, `hac.json`, informes y matrices de ambos ajustes. Los seis resultados son exploratorios y describen solo el piloto; ninguno rechaza simetría al 5 %. La HAC duplica aproximadamente la varianza de `r_1` respecto al bloque absorbido, como cabe esperar al incorporar dependencia temporal.

## 5. Verificación y límites

- Ruff con los selectores históricos, compilación Python 3.14.7 y **12/12 suites** en verde, incluida la nueva regresión. Matriz V01–V58 sin cambios: 49/58, nueve parciales.
- No se han modificado la revisión activa, `output/bases/`, `publicacion.sqlite` ni las bases de `pruebas/`. Los productos nuevos se escribieron en `pruebas/T163/` y en un directorio aislado del sistema.
- Siguen abiertos, por decisión o por datos: intervalos de confianza explícitos, fecha sin hora (V58), acumulación de covarianza en una sola pasada, acreditación individual de casos V y, sobre todo, la población definitiva y el recorrido a escala. La elección de 5 rezagos en `r_1` y 20 en los horizontes largos (T164) es una convención declarada, no una selección por resultado.
