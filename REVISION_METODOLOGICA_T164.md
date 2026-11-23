# Revisión metodológica de la regla D10 · T164

23 de noviembre de 2026 · usuario: «quiero que revises esto a nivel metodológico» y, tras los hallazgos, «sí» a registrar T164, fijar 20 rezagos HAC para horizontes largos y añadir notas de transparencia.

**Veredicto:** el núcleo de la regla es metodológicamente defendible. El contraste es la suma de coeficientes exigida por el maestro; absorber efectos de empresa conserva el estimando y la varianza del bloque de interés; la conclusión del piloto es estable ante cambios de rezagos HAC. Se corrigen dos puntos: la longitud de rezagos para ventanas de 20 sesiones y una inconsistencia en la evidencia de sensibilidad generada en T163. Quedan documentadas como pendientes la validación externa del estimador HAC y la sensibilidad a críticos con pocos grupos.

## 1. Comprobaciones realizadas

1. **Definición del contraste.** Las configuraciones de T161 y T163 usan `delta_positive=+0,01` y `delta_negative=+0,01`, por lo que el estadístico es `0,01(β_P + β_N)`: la suma de coeficientes que prescribe el maestro (línea 119), no una diferencia. El maestro (línea 127) exige además que las escalas de ambas polaridades sean comparables, condición ya declarada en el protocolo.
2. **Equivalencia de la absorción.** Por Frisch–Waugh–Lovell, los coeficientes de `P`, `N` y `news_count` coinciden con los del modelo con dummies: en los tres horizontes de FinBERT la diferencia es cero a 8 decimales (`β_P = −0,00100649`, `β_N = −0,00110828` en `r_1`). La varianza del contraste con efectos absorbidos (`3,97e−10` en `r_1`) es idéntica a la del bloque `P`/`N` de la matriz original sin recortar; la versión con dummies y recorte PSD publicó `4,30e−10`. El recorte del espacio completo, no la absorción, es lo que altera la incertidumbre.
3. **Estabilidad del resultado HAC.** Con 5, 20 y 40 rezagos sobre el piloto, los p-valores ajustados de los tres horizontes permanecen en 1,000000. La varianza de `r_20` pasa de `2,39e−08` (5 rezagos) a `2,86e−08` (20) y `2,81e−08` (40): cambio del ~20 % sin consecuencia inferencial en esta muestra.
4. **Evidencia corregida.** El fichero `pruebas/T163/sensibilidad_covarianza.json` se generó originalmente con pesos `(+0,01, −0,01)`, inconsistentes con el backend. Se recalculó con `(+0,01, +0,01)`; los recuentos de autovalores y las conclusiones sobre PSD no cambian, y ahora la varianza del bloque absorbido reproduce exactamente la del bloque original.

## 2. Hallazgos y disposición

| ID | Sev | Hallazgo | Disposición |
|---|---|---|---|
| REV-1-001 | ⚠ | `hac_lags=5` no cubre el solapamiento de ~20 sesiones que motivaba el HAC. | **Corregido.** `hac_lags_long=20` para `r_20`/`r_1_20`; `r_1` conserva 5. Registrado en `hac_lags` por objetivo y en la plantilla. |
| REV-1-002 | ⚠ | Estimador HAC propio, similar pero no idéntico a Driscoll–Kraay; escala `G/(G−1)·(n−1)/(n−k)`. | **Pendiente.** Cotejar con implementación canónica sobre DGP sintético antes del panel definitivo. Se usa solo como sensibilidad, nunca como contraste principal. |
| REV-1-003 | ⚠ | Mantener `k=33` tras absorber requiere justificación escrita. | **Documentado.** El estimando sigue siendo el modelo de 33 parámetros; la corrección conservadora coincide con T161 y se declara en el maestro 15.26.33. |
| REV-1-004 | ⚠ | Inferencia normal con 30–50 grupos: críticos asintóticos optimistas. | **Pendiente.** Añadir como sensibilidad preespecificada bootstrap wild de clúster o críticos `t(G−1)`. |
| REV-1-005 | ⚠ | Preespecificación formulada después del piloto. | **Documentado.** Se declara explícitamente que se fijó para el panel definitivo tras T161/T163. |
| REV-1-006 | ⚠ | Signos esperados no siempre cumplidos: en FinBERT `r_1`, `β_P` y `β_N` son ambos negativos. | **Documentado.** La interpretación de la suma como asimetría se condiciona a `expected_signs`, campo ya publicado en cada ajuste. |
| REV-1-007 | 🟢 | Las sensibilidades podrían usarse para elegir el mejor resultado. | **Documentado.** La regla establece que manda el contraste principal; las sensibilidades solo califican la robustez. |
| REV-1-008 | 🟢 | Tolerancia relativa `1e-10·max|λ|` sin análisis de sensibilidad. | **Documentado.** Se publican escala, tolerancia y autovalor mínimo; variar el umbral queda como comprobación accesoria. |
| REV-1-009 | 🟢 | Riesgo de reutilizar variables desmedias en predicción. | **Documentado.** La absorción es solo para inferencia D10; Ridge (T159) usa puntuaciones crudas. |

## 3. Cambios aplicados

- `backend.py`: `hac_lags_long` con valor por defecto 20, validación de ambos parámetros, selección por objetivo (`5` en `r_1`, `20` en `r_20`/`r_1_20`) y registro del valor efectivo en cada ajuste.
- Plantilla `p10_config.json`: nuevos campos y texto de regla que explicita cuál contraste manda.
- Regresión `_verificar_covarianza_t163`: comprueba que un ajuste con dos horizontes aplica 3 y 20 rezagos respectivamente.
- Evidencia `pruebas/T163/`: `hac.json` y sus informes/matrices regenerados con la regla vigente; `sensibilidad_covarianza.json` recalculado con el contraste correcto.
- Documentación: maestro 15.26.33, JSON 0.1.127, diario T164 y `AGENTS.md`. Nota de actualización en `REVISION_D10_T163.md`.

## 4. Resultado tras el cambio

HAC sobre el piloto con la regla definitiva: `r_1` con 5 rezagos, varianza `8,75e−10`, p ajustado 1,000000; `r_20` y `r_1_20` con 20 rezagos, varianzas `2,86e−08` y `2,95e−08`, p ajustado 1,000000; cero autovalores negativos en los tres. La conclusión exploratoria no cambia.

## 5. Estado de la verificación

Ruff con selectores históricos, compilación y doce suites internas: en verde. Matriz V01–V58: 49/58 con nueve parciales. Sin escrituras en la base de T157, la revisión activa ni las bases operativas. Los dos hallazgos pendientes (REV-1-002 y REV-1-004) no bloquean la ejecución exploratoria, pero deben resolverse antes de presentar la inferencia del panel definitivo como resultado científico.
