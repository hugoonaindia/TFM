# Revisión integral e2e · T145

19 de noviembre de 2026. Revisión de backend y frontend con tres revisores por responsabilidades, reproducción sintética y correcciones. No certifica ausencia de errores ni equivale a ejecutar el estudio real. La propuesta T144 sigue sin aprobar.

| Hallazgo corregido | Comprobación |
|---|---|
| VOLUME_SPIKE se trataba como fecha inválida y excluía noticias con timestamp válido | Dos titulares válidos conservados con marca de volumen; regresión falla antes y pasa después |
| Importación de sesiones borraba el mapeo antes de validar y aceptaba claves ajenas | Rollback tras más de 1.000 inserciones y ante cancelación; noticia/empresa aceptada verificadas |
| Consulta/exportación no permitía elegir entre LM y FinBERT | Selector en interfaz y measurement_id explícito en exportación |
| Exportación léxica perdía registros no puntuados o fallaba por recuentos | CSV conserva status/reason y valores vacíos para fallos; no se convierten en neutral |
| Qwen anulaba anotación de origen al abstenerse o fallar | 24 casos sintéticos conservan source_ticker; contadores no atribuyen respaldo al modelo |
| Cancelar Qwen seguía ejecutando la cola | Con un worker, se cancela después de una de 24 consultas sintéticas; trabajos pendientes no infieren |
| Publicación devolvía la ruta de otra revisión activada concurrentemente | Carrera reproducida: cada llamada devuelve y verifica su propio destino |
| Cobertura acreditaba el hash de un CSV cambiado después de leerlo | SHA previo y comprobación antes de commit; rollback preserva evidencia anterior |
| Noticia fuera del periodo podía convertir todo el panel en temporal_gap | Periodo delimitado por disponibilidad y calendario; noticia de 2021 no invalida enero de 2020 |
| Borrar aggregate_membership no invalidaba el panel | Pertenencia incluida en snapshot; manipulación bloqueada |
| Doble clic en paginación descartaba la consulta válida; diccionario ocultaba ruta e identificador | Regresiones headless de callbacks y navegación |

## Validación final

- 12 suites y tres grupos adicionales de aceptación superados fuera del sandbox: datos, auditoría, tratamientos, DuckDB, limpieza, medición, ciencia, Ridge, publicación, nuevas regresiones e2e e integración.
- Compilación de los dos archivos, Ruff E9/F63/F7/F82/F841/B023 y frontend --verificar-ui correctos. Persiste aviso de fuente gráfica CustomTkinter.
- Pruebas con Python 3.14.7 y dependencias del entorno uv ya disponible. Modelos de prueba diminutos y Qwen simulado; sin inferencia real ni descargas.
- Informe final: `pruebas/T145/entrega/aceptacion_V01_V58.json` y `.md`, ligado al SHA256 del código. 48 aprobados/58, diez parciales; no se declara aceptación completa.

## Pendientes materiales

- V10/V23/V24/V33/V37/V41/V42/V50/V52/V58 siguen parciales; incluyen contratos de procedencia/exclusión, reuso, interfaz visual y tiempo local.
- La importación de sesiones verifica claves y atomicidad, pero todavía no recalcula la primera apertura posterior de cada fila de un CSV manual. Debe usarse el producto del asignador; no se acredita una validación semántica completa de CSV editados.
- Cancelar la cola no interrumpe de inmediato una petición Qwen que ya está en transporte. La prueba no acredita un tope duro de tiempo real ni una recuperación con servidor físico.
- La revisión de interfaz fue automatizada y sin ventana interactiva; no hay revisión visual actual.
- El recorrido científico real permanece pendiente de aprobar metodología y adquirir/auditar LM, precios y benchmark. No se ejecutó ni activó ninguna revisión operativa real.

Se conservaron los cambios previos y la arquitectura de dos archivos; no se hicieron commits.
