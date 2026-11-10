# Software del TFM · El peso de las noticias negativas

Carpeta del software empírico del proyecto. La fuente de referencia del diseño es
`../DOCUMENTO_MAESTRO.md` (sección 15) y su representación estructurada en
`../ESPECIFICACIONES_TECNICAS.json`.

## Estado actual

Esqueleto de estructura creado el 10 de noviembre de 2026 (intervención T009 del diario técnico).
**No hay código empírico ejecutable, dependencias instaladas, datos descargados ni resultados.**
Los nombres de módulos, contratos y configuración son propuestas conforme a la sección 15 del maestro;
varias decisiones metodológicas siguen pendientes de cierre.

## Estructura

```text
software/
├── pyproject.toml        # Declaración del paquete `tfm` (diseño src/). Dependencias propuestas, sin bloquear.
├── README.md
├── .gitignore
├── configs/              # Configuración TOML versionada; valores metodológicos pendientes declarados como tales.
├── src/tfm/              # Paquete importable. scripts/ y notebooks/ importan `tfm`; el paquete no los importa.
│   ├── contratos.py      # Contratos pequeños (typing.Protocol) para capacidades intercambiables (T004).
│   ├── configuracion.py
│   ├── datos/            # Lectura, adaptación de esquema y escritura de tablas; no calcula sentimiento.
│   ├── validacion/       # Calidad de datos y protocolo de anotación; no usa precios posteriores.
│   ├── calendario/       # Sesiones bursátiles y ventanas 1/20; no usa resultados bursátiles.
│   ├── sentimiento/      # Loughran-McDonald y FinBERT sobre el mismo contrato; no construye objetivos.
│   ├── variables/        # Agregados, controles y objetivos; separa lo conocido de lo futuro.
│   ├── analisis/         # Panel, contrastes y Ridge; no modifica criterios de muestra silenciosamente.
│   ├── graficos/         # Figuras con unidades y etiquetas; no filtra hallazgos.
│   └── ejecucion/        # Coordinación de etapas, configuración efectiva y manifiestos.
├── scripts/              # Etapas ejecutables 00–08 (propuestas en 15.6; aún no creadas).
├── notebooks/            # Recorrido explicativo 01–08 (propuesto en 15.8; aún no creados).
├── tests/
│   ├── unitarios/
│   └── integracion/
├── data/                 # raw/ originales sin reescritura · interim/ · processed/. Excluidos de Git.
└── output/               # documentos/ · runs/<run_id>/. Excluido de Git salvo lo que se decida conservar.
```

## Pendientes inmediatos

1. Instalar y fijar el entorno (uv, `.venv`, `uv.lock`); comprobar Python, CPU/GPU y versiones.
2. Auditar una muestra de FNSPID y su licencia antes de fijar empresas, periodo y esquema real de datos.
3. Cerrar los contratos de datos tras la inspección de los archivos reales.
4. Inicializar Git en la carpeta del proyecto cuando el usuario lo decida.

Ver `../DIARIO_IA.md` (T009) para el registro de esta intervención y
`../DOCUMENTO_MAESTRO.md` §15.11 para las fases y condiciones de cierre.
