# TFM: sentimiento de titulares financieros y rendimientos bursátiles

Repositorio del software, las decisiones técnicas, el registro de uso de IA y los resultados del estudio observacional sobre 50 empresas estadounidenses (2010–2019). FinBERT es el método principal y Loughran–McDonald la comprobación de robustez.

## Documentación y resultados

- [Documento maestro](DOCUMENTO_MAESTRO.md): alcance, metodología, decisiones, especificaciones y evolución técnica. Es la fuente principal.
- [Diario de IA](DIARIO_IA.md): prompts disponibles, intervenciones técnicas, decisiones y comprobaciones. Aporta evidencia para la declaración de IA del anexo de la memoria.
- [Especificaciones estructuradas](ESPECIFICACIONES_TECNICAS.json): versión documental y SHA256 de la sección 15 del maestro.
- [Resultados del estudio](RESULTADOS_TFM.md) y [versión Word](RESULTADOS_TFM.docx).
- Anexos: [24 contrastes](RESULTADOS_TFM_ASOCIACIONES.csv), [datos consolidados](RESULTADOS_TFM_DATOS.json) e [inventario original de fuentes](RESULTADOS_TFM_FUENTES.csv).
- [Evidencias y reproducción](evidencias/LEEME.md): informes originales, matrices, Ridge, configuraciones, población, precios congelados y lanzadores usados.
- [Documentación teórica y bibliografía](Documentacion_teorica/): referencias y documentos de apoyo. Los borradores de redacción no forman parte de esta entrega técnica.

## Software

El programa consta de [backend.py](software/backend.py), con la lógica científica, y [frontend.py](software/frontend.py), con la interfaz gráfica. Los metadatos PEP 723 de cada archivo fijan Python y las dependencias; se ejecutan con [uv](https://docs.astral.sh/uv/).

```powershell
uv run software/frontend.py
uv run software/backend.py --help
uv run software/backend.py verificar --suite contratos
uv run software/backend.py verificar --suite medicion
```

La inferencia definitiva utilizó Windows, una RTX 5070 Ti y PyTorch 2.11.0+cu128. El backend publicado conserva exactamente la huella registrada en los análisis: `955f4647af74e554b4c5bd4b6f43f0bb519d473f27a188953d278fde94e4a49d`. Los lanzadores históricos y sus auxiliares se archivan como evidencia fuera de `software/`; sus rutas e insumos locales deben restaurarse antes de utilizarlos.

## Alcance de la entrega

El estudio terminó computacionalmente con ocho análisis, 24 contrastes y Ridge. Continúan pendientes la reconciliación de 726.109 titulares LM sin puntuación/no explicados, la revisión humana independiente y la interpretación académica. La cobertura de noticias es desconocida; no se afirma causalidad ni exactitud del sentimiento frente a una referencia humana.

GitHub incluye fuentes compactas y matrices comprimidas sin pérdida. La base científica de 25 GB, corpus completos, cachés de inferencia, modelos y originales bibliográficos permanecen en el archivo local; clonar este repositorio no reproduce por sí solo la adquisición y la inferencia completas. Sus identidades y las condiciones de reproducción están documentadas. La entrega conserva los resultados existentes y no vuelve a ejecutar el estudio.
