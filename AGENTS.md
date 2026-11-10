# Instrucciones para asistentes de IA en el proyecto TFM

Estas instrucciones se aplican a toda la carpeta y sus subcarpetas. Leer este archivo al iniciar cualquier trabajo y consultar los documentos de seguimiento antes de modificar el proyecto.

## Documentos obligatorios

- `DIARIO_IA.md`: registro cronológico exclusivamente de prompts y asistencia relativos al desarrollo de software y al trabajo técnico del proyecto.
- `DOCUMENTO_MAESTRO.md`: fuente de referencia del alcance vigente, especificaciones, decisiones, metodología y estado técnico.
- `output/documentos/Borrador_modelos_noticias_y_bolsa.docx`: borrador de propuesta para lectura; debe mantenerse coherente con el maestro cuando el usuario solicite actualizarlo.

## Registro de cada intervención

1. Registrar únicamente peticiones sobre desarrollo de software y trabajo técnico: arquitectura, código, configuración, dependencias, adquisición y procesamiento de datos, ejecución de modelos, análisis implementado, pruebas y depuración. Conservar el prompt literal y asignar un identificador T consecutivo. No incorporar retrospectivamente conversaciones anteriores ni registrar brainstorming, elección de tema, redacción académica, formato de documentos o mantenimiento administrativo de este registro.
2. Indicar fecha conocida, herramienta, finalidad, información utilizada, acciones realizadas, archivos afectados y comprobaciones efectivamente ejecutadas. No inventar horas, versión del modelo, resultados, datos descargados ni revisiones humanas.
3. Distinguir petición, propuesta de la IA, decisión expresamente aceptada y trabajo ejecutado. Señalar lo pendiente y cualquier limitación material.
4. Actualizar el maestro cuando cambien alcance, datos, método, especificaciones o estado técnico. Referenciar el identificador técnico del diario cuando exista; los cambios de alcance académico pueden actualizar el maestro sin generar una entrada en el diario técnico.
5. Al terminar una intervención de trabajo, completar su entrada con el resultado y la validación. Si queda interrumpida, dejar su estado como pendiente. No afirmar que se ha actualizado un archivo sin haberlo guardado.
6. Dentro del alcance técnico, registrar fuentes técnicas, código generado, tratamiento de datos, modelos, decisiones de implementación y validación. No guardar secretos, claves o datos personales innecesarios; si un prompt contiene secretos, redactarlos y señalar la omisión.

## Integridad y trazabilidad

- El diario se amplía de forma acumulativa. No borrar versiones anteriores de decisiones; documentar correcciones mediante una nueva entrada o nota fechada.
- Por petición expresa del usuario, no reconstruir entradas de conversaciones anteriores. El diario comienza vacío de intervenciones y se completará con las futuras peticiones técnicas. No atribuir timestamps desconocidos ni presentarlo como exportación completa de ChatGPT.
- No usar la cotización posterior para etiquetar el sentimiento humano. No presentar hipótesis como resultados ni asociaciones observacionales como causalidad.
- Registrar versiones de datos, modelos, dependencias e instrucciones cuando se conozcan y las semillas cuando se utilicen. Marcar como pendientes las desconocidas.
- Toda afirmación de revisión, prueba o descarga debe corresponder a una acción realizada. Las decisiones propuestas por la IA requieren distinguirse de las confirmadas por el usuario.
- La autoría, el contraste de fuentes, la interpretación y las conclusiones académicas corresponden al estudiante o grupo. El diario técnico es parcial: no representa todo el uso de IA en el TFM ni sustituye la declaración académica completa que corresponda.

## Uso de estas instrucciones

El nombre de este archivo es `AGENTS.md`, para que los agentes compatibles lo descubran en el proyecto. Su existencia no garantiza que otras aplicaciones o chats fuera de esta carpeta lo lean. Para trabajar fuera del proyecto, aportar estas instrucciones y los documentos de seguimiento.
