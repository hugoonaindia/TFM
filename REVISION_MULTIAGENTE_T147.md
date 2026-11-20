# Revisión multiagente de código y lógica · T147

19 de noviembre de 2026. Petición: «usa varios agentes para revisar el codigo y la logica». Tres revisores con contextos independientes (datos/trazabilidad, lógica científica y UI/CLI), más coordinación e integración. Lectura inicial sin modificaciones; después se asignaron correcciones en ámbitos separados y se verificaron conjuntamente. Base Git b93ff28. La propuesta metodológica T144 continúa sin aprobar.

| Hallazgo confirmado y corregido | Evidencia sintética |
|---|---|
| El ticker de origen todavía se perdía con empresa multiclase, más de 16 candidatas o titular largo; contadores incompletos | Casos AAA/AAB, 17 candidatas, titular largo y ausencia de ticker; respaldo histórico único y contadores completos |
| Una adjudicación posterior podía habilitar un informe de referencia obsoleto | Evaluación inicialmente concordante, nueva adjudicación que cambia accuracy de 1 a 0 en el fixture; el gate antiguo aceptaba, ahora E_REVISION_STALE |
| Integridad aceptaba recuentos LM incompatibles con sus frecuencias; pooled_tokens podía cambiar | Proyección .5 con dos positivos/dos tokens: diagnóstico y construcción del panel bloquean; cotejo adicional de token_count y truncamiento |
| Objetivos largos exigían apertura de sesión veinte, innecesaria en sus fórmulas; r20 dependía indebidamente de C_s | Siete casos CSV de precios ausentes/ajustes; r1 usa O_s/C_s, r20 O_s/C_fin y tramo C_s/C_fin independientemente |
| Abrir otra auditoría conservaba detalle/callbacks anteriores y podía dejar controles deshabilitados | Regresiones headless: se cierra y reinicia el detalle, cambia token de generación y se refrescan controles |
| Presentación confundía frecuencias LM con probabilidades y fallaba con NULL heredados | Frecuencias/otros términos separados de probabilidades; ejemplos sin puntuación visibles como tales |

## Comprobaciones

- Nuevas regresiones en suite e2e y callbacks, con fallos previos reproducidos y resultados verdes tras las correcciones. Las reproducciones y las cifras anteriores son sintéticas, no resultados del estudio.
- 12 suites y tres grupos adicionales de aceptación superados en ejecución final fuera del sandbox. Compilación, Ruff E9/F63/F7/F82/F841/B023 y frontend --verificar-ui correctos. Aviso gráfico de fuente CustomTkinter conocido.
- Informe final ligado al código en pruebas/T147/entrega/aceptacion_V01_V58.json y .md: 48 aprobados, 10 parciales, cero casos sin prueba asignada. No son 58 casos aprobados.
- Durante trabajo paralelo, una ejecución intermedia detectó E_PLAN_STALE porque el archivo de código cambió mientras se simulaba; se repitió con código estable y pasó. Esa guarda no se desactivó.

## Límites

Siguen abiertos los casos parciales V10/V23/V24/V33/V37/V41/V42/V50/V52/V58 y los límites T145 (validación semántica completa de CSV manuales de sesiones, transporte Qwen ya activo y revisión visual interactiva). El recorrido real necesita metodología aprobada, LM y precios auditados. No se ejecutaron inferencias reales ni descargas ni publicaciones operativas. No se certifica ausencia de otros defectos, ni se cambian políticas científicas para hacer pasar casos.

Los cambios de esta revisión están guardados localmente, sin nuevo commit ni push.
