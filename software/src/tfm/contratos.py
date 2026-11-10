"""Contratos pequeños para capacidades intercambiables (T004, sección 15.4).

`typing.Protocol` se usa solo donde hay implementaciones intercambiables o
recursos con estado. Los analizadores de sentimiento comparten un contrato
mínimo de puntuación; las explicaciones propias de cada método (términos
activados del diccionario frente a probabilidades de FinBERT) se separan en
capacidades específicas y no se exigen a quien no las ofrece.

Las puntuaciones del diccionario y de FinBERT no son equivalentes: cada
implementación conserva sistema, versión y puntuaciones nativas, y nunca se
combinan escalas directamente. Estado: propuesta de contrato, sin
implementaciones concretas verificadas.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any, Protocol, runtime_checkable


@runtime_checkable
class AnalizadorSentimiento(Protocol):
    """Contrato mínimo de puntuación de sentimiento.

    Entrada: secuencia de registros identificados (mapping con claves de
    identificación estables, p. ej. `news_id` y empresa) y el campo de texto a
    puntuar. Salida: registros vinculables por esas mismas claves, nunca solo
    por posición. Cada salida incluye el identificador del sistema y las
    puntuaciones nativas del método; los nombres de columnas definitivos se
    cerrarán tras la auditoría del esquema real de FNSPID.
    """

    sistema: str

    def puntuar(
        self,
        registros: Sequence[Mapping[str, Any]],
        *,
        campo_texto: str,
    ) -> Sequence[Mapping[str, Any]]:
        """Puntúa cada registro y devuelve salidas vinculables por clave.

        Condiciones: conservar cardinalidad (una salida por entrada) y claves;
        validar etiquetas reconocidas, textos ausentes y fallos, elevando
        errores estructurales y anotando exclusiones permitidas con motivo.
        """
        ...
