# Cierre de los dos hallazgos pendientes de T164 · T165

23 de noviembre de 2026 · usuario: «adelante» a los dos tasks declarados en `REVISION_METODOLOGICA_T164.md`: cotejo del HAC con una implementación canónica y sensibilidad con críticos por clúster.

**Resultado:** ambos quedan resueltos. El estimador HAC del backend es congruente con Driscoll–Kraay de `linearmodels` en tres diseños sintéticos; la única diferencia es un factor de corrección por muestra finita, documentado. La referencia `t(G−1)` está implementada sin dependencias nuevas, verificada contra SciPy y aplicada al piloto sin cambiar la conclusión.

## 1. Cotejo HAC frente a Driscoll–Kraay

DGP sintético con efectos de empresa, AR(1) en los residuos y choque común por fecha; estimación con efectos de empresa absorbidos, kernel de Bartlett y rezagos declarados. Referencia: `linearmodels 7.1`, `PanelOLS(..., cov_type="kernel", kernel="bartlett", bandwidth=L)`.

| Empresas × fechas | Rezagos | Coefficientes: máx. diferencia | Ratio de covarianzas | Desviación máx. del ratio | Mín. autovalor ref / backend |
|---|---:|---:|---:|---:|---:|
| 8 × 60 | 5 | 1,7e−16 | 1,14047619 | 2,3e−14 | 1,87e−07 / 2,13e−07 |
| 12 × 40 | 10 | 3,3e−16 | 1,08863636 | 3,6e−14 | 9,29e−08 / 1,01e−07 |
| 6 × 80 | 20 | 3,3e−16 | 1,19750000 | 7,8e−13 | 5,08e−08 / 6,08e−08 |

El ratio es **constante entre todos los elementos** de cada matriz (desviación < 1e−12), por lo que ambos estimadores son la misma forma con distinta escala. La relación exacta es:

> `cov_backend = cov_DK × [G/(G−1)] × [(n−1)/n]`

donde `G` es el número de empresas y `n` el de observaciones. El factor adicional es la corrección conservadora de muestra finita ya aplicada por los estimadores agrupados del backend; tiende a 1 al crecer `G`. Se conserva y se declara explícitamente para que la inferencia definitiva informe de qué escala usa. Evidencia: `pruebas/T165/dk_comparacion.json`.

## 2. Críticos t por clúster

Se implementó `_beta_incompleta_regularizada` (fracción continua de Numerical Recipes) y `_p_t_bilateral`, sin añadir SciPy a las dependencias del software. Verificación contra `scipy.stats.t`: coincidencia a 12 decimales en `t = 0,277; 2,04523; 2,26216; 1,0; 5,0` con 9–49 grados de libertad. Regresiones en `_verificar_metodo_t165()`: p bilateral, colas simples y p mayor que con normal.

`contraste_lineal` acepta `reference_distribution="t_clusters"` con `df_clusters = min(G_empresa, G_fecha) − 1`, y publica la distribución y los grados de libertad en `psd_diagnostics`. La plantilla nueva `p10_t_config.json` ofrece la sensibilidad C con `t_clusters`; la regla sigue siendo: manda el contraste principal normal, las sensibilidades solo califican.

Sobre el piloto FinBERT con `df = 29`:

| Objetivo | p normal | p t | p t ajustado (Bonferroni) |
|---|---:|---:|---:|
| `r_1` | 0,288270 | 0,297033 | 0,891100 |
| `r_20` | 0,753619 | 0,755865 | 1,000000 |
| `r_1_20` | 0,630602 | 0,634210 | 1,000000 |

Ningún horizonte rechaza simetría. Evidencia: `pruebas/T165/t.json` y `t_analisis_asociaciones.json`.

## 3. Cambios y verificación

- `backend.py`: helpers beta/t, parámetros `reference_distribution` y `df_clusters` en el contraste, validación en `analizar_asociaciones`, diagnóstico con distribución y grados de libertad, plantilla `p10_t_config.json` y dos regresiones nuevas.
- Sin dependencias nuevas en los metadatos PEP 723. `linearmodels`, `pandas` y `scipy` se usaron solo en entornos efímeros de verificación, no en el software.
- Evidencia en `pruebas/T165/`, sin escrituras en la base del piloto ni en las bases operativas.
- Documentación: maestro 15.26.34, JSON 0.1.128, diario T165 y `AGENTS.md`.

Con estos dos hallazgos cerrados, la regla de inferencia queda completa para la ejecución definitiva: contraste principal, tres sensibilidades declaradas y diagnósticos trazables. Siguen pendientes la población de 50 empresas, los intervalos de confianza explícitos, la fecha sin hora (V58) y el recorrido a escala.
