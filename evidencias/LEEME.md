# Evidencias del estudio y reproducción

La publicación T200 conserva las fuentes técnicas de T199, sin modificar los resultados científicos. [MANIFIESTO_FUENTES.json](MANIFIESTO_FUENTES.json) relaciona los 38 identificadores S01–S38 del informe con las rutas históricas, las rutas publicadas y sus huellas SHA256.

## Contenido

Se publican 37 fuentes: cierre de ejecución, población y revisión T177, precios congelados, código y lanzadores, verificación previa T198, manifiestos de sentimiento y paneles, ocho informes de asociaciones, sus matrices, evaluación de mediciones, Ridge y las seis configuraciones efectivas. También se incluyen el catálogo empresarial, procedencia de datos, expedientes y verificaciones documentales y auxiliares operacionales del lanzador. Los originales externos citados por los expedientes se conservan localmente; su contenido íntegro no está incluido aquí.

Los ficheros grandes se almacenan en formato gzip. Al descomprimir se recuperan exactamente los bytes cuya SHA256 consta en `sha256`; `repository_sha256` identifica el archivo publicado. Las matrices idénticas se almacenan una sola vez: tres ajustes de cada método comparten matriz, mientras que el ajuste con dummies tiene otra. El manifiesto resuelve cada referencia de forma explícita.

## Verificar las fuentes publicadas

Desde la raíz del repositorio, este ejemplo de Python verifica todos los bytes publicados y su identidad científica, incluida la descompresión:

```python
from pathlib import Path
import gzip, hashlib, json

root = Path.cwd()
manifest = json.loads((root / 'evidencias/MANIFIESTO_FUENTES.json').read_text(encoding='utf-8'))
for source in manifest['sources']:
    if source['repository_path'] is None:
        continue
    stored = (root / source['repository_path']).read_bytes()
    assert hashlib.sha256(stored).hexdigest() == source['repository_sha256']
    original = gzip.decompress(stored) if source['encoding'] == 'gzip' else stored
    assert len(original) == source['bytes']
    assert hashlib.sha256(original).hexdigest() == source['sha256']
print('37 fuentes verificadas')
```

## Base científica local

S38 es `pruebas/T185/estudio/lm/diccionario.duckdb`: 25.012.482.048 bytes, SHA256 `25b62e4547bef1e7f141250551b9a9c75e830673bf410d9908aa462eb785ca13`. Permanece en `C:/Users/hugoo/Desktop/TFM/`, junto con el corpus, los modelos y los originales. T199 verificó su SHA256; T200 comprueba su existencia y tamaño y publica esa verificación histórica, sin recalcular 25 GB.

Para repetir el recorrido completo se necesitan los insumos originales identificados en [procedencia.json](datos/procedencia.json), los modelos y diccionario de los manifiestos, el catálogo, las evidencias históricas originales y el entorno de ejecución. El flujo y sus decisiones están en el maestro §15 y en el informe de resultados. La base de precios previa a la inferencia se identifica en [base_reutilizada.json](pruebas/T185/base_reutilizada.json).

Los lanzadores [ejecutar_estudio.py](pruebas/T185/ejecutar_estudio.py) y [reanudar_T198.py](pruebas/T185/reanudar_T198.py), junto con `recursos.py` y `traslado_runtime_T193.py`, son copias exactas de los usados. Para reutilizarlos hay que restaurar el árbol `pruebas/T177`, `pruebas/T185` y `pruebas/T198` junto al directorio `software/`, descomprimir los insumos y resolver las rutas locales de sus manifiestos. No deben ejecutarse directamente desde esta carpeta de archivo ni sobre los resultados finales conservados: contienen comprobaciones y presupuestos de recursos específicos de la ejecución original.

## Informes históricos y publicación

[entrega_T199](entrega_T199/) conserva el Markdown y el inventario CSV originales, con las huellas de la verificación T199. El Word de la raíz conserva también su contenido y sus enlaces locales históricos. El Markdown de la raíz incorpora enlaces relativos navegables en GitHub; sus cifras no han cambiado. Los ficheros JSON y CSV originales conservan las rutas de procedencia: para localizarlos en el repositorio se utiliza el manifiesto T200.

[LIMPIEZA_T200.json](LIMPIEZA_T200.json) registra la eliminación de temporales/cachés y de dos duplicados exactos. Los borradores de redacción quedan excluidos de la publicación por indicación del usuario. Los datos, bases, modelos y pruebas técnicas locales se conservan.
