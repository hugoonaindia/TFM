# Guía de expedientes históricos para el cierre de la población (T176)

Documento de trabajo. No modifica el software ni los datos. Sirve para resolver las candidatas que quedaron `pending` en T175 sin rebajar la política `archived_passages_v1`.

## 1. Regla de oro

Cada candidata pendiente se resuelve de **una** de estas dos formas, con documentos reales:

- **Elegible**: se acreditan cuatro atributos —identidad, instrumento, domicilio y continuidad— con originales archivados y pasajes literales.
- **Descarte**: se acreditan dos atributos —identidad y causa de exclusión—. Es más barato documentalmente y también desbloquea.

No hay tercera vía: no se omiten pendientes, no se aceptan fichas propias ni fotografías actuales como prueba del periodo, y no se reduce el número de 50 empresas. Se trabaja en orden de clasificación y se para en la elegible número 50. T173 se conserva como antecedente; el cierre nuevo va en una carpeta nueva.

## 2. Estructura del fichero de expedientes

```json
{
  "companies": {
    "sec:0000123456": { "...": "expediente de esta candidata" }
  }
}
```

Las claves tienen que ser identificadores que aparezcan en `noticias_por_empresa.csv`. Puedes incluir solo las candidatas que hayas trabajado: las que falten siguen `pending` y seguirán bloqueando si están delante del corte.

## 3. Campos de cada candidata

| Campo | Regla exacta |
|---|---|
| `identity_status` | `verified`, `rejected` o `pending`. |
| `ticker` | Debe ser uno de los tickers propuestos para esa empresa en `noticias_por_empresa_e_instrumento.csv`. |
| `domicile` | Literalmente `US` para admitir. |
| `instrument_kind` | Literalmente `common_stock` para admitir. |
| `price_status` | `complete`, `unavailable` o `pending`. Solo hace falta con precios CSV; con `--precios originales.json` se omite. |
| `identity_evidence` | Lista de referencias. Obligatoria si `identity_status` no es `pending`. |
| `continuity_evidence` | Lista de referencias. Obligatoria si la empresa tiene más de un ticker propuesto (cambio de símbolo). |
| `price_evidence` | Lista de referencias. Obligatoria solo en modo CSV de precios. |
| `reason` | Obligatorio cuando `identity_status` es `rejected`. Texto libre con la causa. |
| `historical_review` | Objeto descrito en el apartado 5. Obligatorio tanto para inclusiones como para descartes. |

 Una identidad `orig:*` no puede ser elegible mientras no se reconcilie con una identidad histórica catalogada.

### Referencias a archivos

Todas las referencias (identidad, continuidad, precios y documentos de los pasajes) tienen esta forma:

```json
{
  "path": "originales/informe_anual_2013.pdf",
  "sha256": "64 caracteres hexadecimales"
}
```

- `path` es relativo al JSON de expedientes.
- `sha256` es del fichero archivado. Se acepta en mayúsculas, pero se guarda y se comprueba en minúsculas.
- El fichero debe existir y **no debe modificarse nunca** después del cierre: el lector vuelve a verificar huellas e instantes.

Para calcular la huella: `shasum -a 256 archivo` en macOS, `Get-FileHash archivo -Algorithm SHA256` en Windows.

## 4. Los atributos que hay que acreditar

| Resultado buscado | Atributos obligatorios en `claims` |
|---|---|
| Elegible | `identity`, `instrument`, `domicile`, `continuity` |
| Descarte (`identity_status: rejected`) | `identity`, `exclusion` |

Cualquier atributo que falte deja la candidata en `pending` con el código `...:historical_claim_missing`.

## 5. El objeto `historical_review`

```json
{
  "schema_version": 1,
  "study_period": ["2010-01-01", "2019-12-31"],
  "assessed_by": "nombre o identificador de quien realizó la evaluación",
  "assessed_at": "2026-11-26",
  "claims": [ ]
}
```

- `study_period` debe ser exactamente `["2010-01-01", "2019-12-31"]`.
- `assessed_at` es una fecha ISO.
- `claims` no puede estar vacío.

### Cada `claim`

```json
{
  "attribute": "identity",
  "finding": "Afirmación concreta sobre el hecho documentado, de al menos 20 caracteres.",
  "period": ["2009-12-01", "2020-02-28"],
  "passages": [ ]
}
```

- `finding`: mínimo 20 caracteres. Debe decir *qué* se afirma, no solo «verificado».
- `period`: fechas ISO. Para una **elegible**, debe cubrir todo el estudio: desde `2010-01-01` o antes, hasta `2019-12-31` o después. Para un **descarte**, basta con que se solape con el estudio.
- `passages`: al menos uno.

### Cada `passage`

```json
{
  "document": {
    "path": "originales/informe_anual_2013.pdf",
    "sha256": "...",
    "format": "pdf",
    "document_type": "annual_report",
    "document_date": "2014-03-15",
    "source_url": "https://www.sec.gov/Archives/..."
  },
  "locator": { "pdf_page": 12 },
  "quote": "Pasaje literal del documento, de al menos 20 caracteres."
}
```

Reglas:

- `format`: solo `pdf` o `html`.
- `document_type`: solo `annual_report`, `regulatory_filing`, `issuer_release`, `exchange_notice` o `fund_prospectus`.
- `source_url`: URL `http://` o `https://` real.
- `document_date`: fecha ISO. El código la comprueba como fecha, pero **no verifica que caiga dentro del periodo declarado**: esa es una decisión de lectura (apartado 8).
- `locator` para PDF: `{"pdf_page": 12}` (o `{"page": 12}`). La página debe existir y ser entera ≥ 1.
- `locator` para HTML: `{"section": "Título o epígrafe visible"}`. La sección debe aparecer literalmente en el texto visible.
- `quote`: mínimo 20 caracteres y debe aparecer **literalmente** en el texto extraído. Se normaliza con NFKC y colapsando espacios, así que los saltos de línea no importan, pero sí las palabras y los signos.

Extracción: en PDF se lee solo la página indicada con `pypdf`; en HTML se eliminan `script` y `style` y se lee el texto visible.

## 6. Plantilla: candidata elegible

Ilustrativa; el pasaje tiene que ser real y estar en el original archivado.

```json
"sec:0000123456": {
  "identity_status": "verified",
  "ticker": "DUK",
  "domicile": "US",
  "instrument_kind": "common_stock",
  "identity_evidence": [
    { "path": "originales/10k_2012.pdf", "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa" }
  ],
  "continuity_evidence": [
    { "path": "originales/cambio_simbulo_2015.pdf", "sha256": "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb" }
  ],
  "historical_review": {
    "schema_version": 1,
    "study_period": ["2010-01-01", "2019-12-31"],
    "assessed_by": "evaluador documental",
    "assessed_at": "2026-11-26",
    "claims": [
      {
        "attribute": "identity",
        "finding": "El emisor es la misma persona jurídica durante todo el periodo 2010-2019.",
        "period": ["2010-01-01", "2019-12-31"],
        "passages": [
          {
            "document": {
              "path": "originales/10k_2012.pdf",
              "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
              "format": "pdf",
              "document_type": "annual_report",
              "document_date": "2013-02-28",
              "source_url": "https://www.sec.gov/Archives/ejemplo10k2012.htm"
            },
            "locator": { "pdf_page": 3 },
            "quote": "The registrant was incorporated under the laws of the State of Delaware and has continued as the same reporting entity."
          }
        ]
      }
    ]
  }
}
```

En la práctica repite la estructura de `claims` para `instrument`, `domicile` y `continuity`. Puedes reutilizar el mismo documento con páginas o secciones distintas si de verdad contiene cada pasaje.

## 7. Plantilla: candidata descartada

```json
"sec:0000999999": {
  "identity_status": "rejected",
  "reason": "Instrumento canadiense, no acción ordinaria estadounidense negociada en XNYS.",
  "identity_evidence": [
    { "path": "originales/notice_canada.pdf", "sha256": "cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc" }
  ],
  "historical_review": {
    "schema_version": 1,
    "study_period": ["2010-01-01", "2019-12-31"],
    "assessed_by": "evaluador documental",
    "assessed_at": "2026-11-26",
    "claims": [
      {
        "attribute": "identity",
        "finding": "La identidad consultada corresponde a un emisor no estadounidense durante el periodo de estudio.",
        "period": ["2010-01-01", "2019-12-31"],
        "passages": [
          {
            "document": {
              "path": "originales/notice_canada.pdf",
              "sha256": "cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc",
              "format": "pdf",
              "document_type": "exchange_notice",
              "document_date": "2011-06-01",
              "source_url": "https://www.tsx.com/aviso-ejemplo"
            },
            "locator": { "pdf_page": 1 },
            "quote": "Copiar aquí el pasaje literal del aviso que identifica al emisor y su domicilio."
          }
        ]
      },
      {
        "attribute": "exclusion",
        "finding": "El instrumento es una clase de acción canadiense y no cumple la regla D04.",
        "period": ["2010-01-01", "2019-12-31"],
        "passages": [
          {
            "document": {
              "path": "originales/notice_canada.pdf",
              "sha256": "cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc",
              "format": "pdf",
              "document_type": "exchange_notice",
              "document_date": "2011-06-01",
              "source_url": "https://www.tsx.com/aviso-ejemplo"
            },
            "locator": { "pdf_page": 2 },
            "quote": "Copiar aquí el pasaje literal que describe la clase de instrumento y su mercado."
          }
        ]
      }
    ]
  }
}
```

## 8. Reglas de lectura fijadas antes de ver resultados

Decisión A de T176, preespecificada el 26 de noviembre de 2026:

1. Un documento actual o una ficha generada por nosotros **no acredita por sí solo** un hecho de 2010–2019. El `finding` debe afirmar explícitamente que el hecho se mantuvo en ese periodo y el pasaje debe ser compatible con esa afirmación.
2. `assessed_by` y `assessed_at` registran quién realizó el juicio documental. No constituyen certificación externa.
3. Si un pasaje procede de un documento posterior a 2019, el `finding` debe apoyarse en que el documento describe una situación anterior o continuada, y así declararlo. Si no puede afirmarse, la candidata queda pendiente o se descarta con causa documentada.
4. No se usan rendimientos, p-values ni resultados del análisis para decidir inclusiones o exclusiones.
5. El orden lo da `noticias_por_empresa.csv` (noticias canónicas descendentes, desempate por ID). El trabajo se detiene en la elegible 50.
6. Ante duda entre incluir y excluir, se documenta la duda y se deja `pending`; no se rellena con una suposición.

## 9. Errores frecuentes del validador

| Código en `historical_validation.missing` | Causa | Arreglo |
|---|---|---|
| `historical_review_missing_or_invalid` | Falta `historical_review`, o `schema_version`/`study_period`/autor no son válidos | Copiar la estructura del apartado 5 |
| `historical_assessment_date_invalid` | `assessed_at` no es fecha ISO | Corregir la fecha |
| `historical_claims_missing` | `claims` vacío o ausente | Añadir los atributos obligatorios |
| `historical_claim_invalid` | `attribute` fuera de la lista permitida | Usar solo los nombres del apartado 4 |
| `attribute:historical_period_or_finding_incomplete` | Periodo no cubre 2010–2019, o `finding` demasiado corto | Ampliar periodo y redactar el hallazgo |
| `attribute:archived_passages_missing` | No hay pasajes | Añadir al menos uno |
| `attribute:primary_document_or_locator_missing` | Formato, tipo, URL o localizador inválidos | Revisar los valores permitidos |
| `attribute:document_date_missing` | Falta `document_date` | Añadir fecha ISO |
| `attribute:primary_document_not_archived` | El fichero no está donde dice `path` | Archivarlo y calcular su SHA-256 |
| `attribute:page_invalid` | Página no entera o fuera del PDF | Corregir `pdf_page` |
| `attribute:passage_not_found_in_original` | La cita no aparece en el texto extraído | Copiar el pasaje literal de esa página/sección |
| `attribute:historical_claim_missing` | Falta alguno de los atributos obligatorios | Añadir la reclamación que falta |

Motivos que aparecen en `reviews[].reason` del informe de cierre:

`historical_evidence_pending`, `identity_pending`, `not_us_common_stock`, `historical_ticker_not_reconciled`, `instrument_continuity_pending`, `price_verification_pending`, `coverage_below_95_percent`, `price_series_unavailable`, `historical_identity_not_reconciled`.

Bloqueadores del cierre: `unresolved_higher_ranked_candidates`, `fewer_than_50_eligible_companies`, `spy_coverage_below_95_percent`.

## 10. Flujo de trabajo por candidata

1. Localizar un original histórico admisible (informe anual, presentación regulatoria, comunicado del emisor, aviso de bolsa o folleto) con URL y fecha.
2. Guardar el fichero en la carpeta de originales y calcular su SHA-256.
3. Copiar un pasaje literal de al menos 20 caracteres de la página o sección indicada.
4. Redactar el `finding` con el periodo que cubra 2010–2019.
5. Completar los campos de identidad, ticker, domicilio y clase de instrumento; o, si es descarte, `reason` y los atributos `identity` y `exclusion`.
6. Añadir la entrada al JSON de expedientes.
7. Ejecutar `cerrar-poblacion` en una carpeta nueva y revisar en el informe `reviews[].reason` y `reviews[].historical_validation.missing`.

## 11. Prevalidador sin DuckDB

`software/backend.py` incluye el comando `verificar-expedientes`. Revisa expedientes, originales y pasajes sin abrir DuckDB, sin precios y sin `transformers`; no sustituye al cierre definitivo.

```bash
uv run software/backend.py verificar-expedientes expedientes.json \
  --salida preflight.json \
  --ranking /ruta/al/ranking_manifest.json
```

`--ranking` es opcional pero recomendable: si se indica, comprueba que los identificadores y tickers del expediente existen en la clasificación y verifica las huellas de `noticias_por_empresa.csv` y `noticias_por_empresa_e_instrumento.csv`. Sin él, el preflighter solo valida la documentación.

El informe `preflight.json` contiene:

- `status: complete` si no queda ninguna candidata pendiente; `blocked` si queda alguna. El comando devuelve código de salida 2 cuando está `blocked`.
- `counts`: `ready_to_include`, `ready_to_exclude` y `pending`.
- `candidates[id].status`: `ready_to_include`, `ready_to_exclude` o `pending`.
- `candidates[id].missing`: motivos concretos, incluidos los del validador histórico.
- `candidates[id].errors`: errores de lectura o de huella de originales.

El preflighter **no comprueba** cobertura XNYS, suficiencia de 50 empresas, SPY, cruzamiento de paneles ni consistencia de la base con calendario. Esos controles siguen siendo exclusivos de `cerrar-poblacion`.

## 12. Plantilla de seguimiento

| Rango | ID | Ticker | Decisión | Atributo pendiente | Documento local | SHA-256 (16 primeros) | Siguiente acción |
|---|---|---|---|---|---|---|---|
| 1 | sec:... | ... | pendiente | identity | — | — | Buscar 10-K 2012 |
| 2 | sec:... | ... | elegible | — | informes/10k.pdf | aaaa… | Ninguna |
| 3 | sec:... | ... | descarte | exclusion | avisos/noticia.pdf | cccc… | Verificar causa |

Esta tabla es de trabajo; no se incorpora al software ni al manifiesto congelado.
