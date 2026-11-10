"""Prueba del contrato mínimo de sentimiento (esqueleto, T009).

Comprueba que una implementación que respeta claves y cardinalidad satisface
el Protocol de `tfm.contratos`. No es una comprobación empírica: no hay datos
ni analizadores reales todavía.
"""

import pytest

from tfm.contratos import AnalizadorSentimiento


class AnalizadorEjemplo:
    """Implementación de juguete para probar el contrato, no un sistema real."""

    sistema = "ejemplo"

    def puntuar(self, registros, *, campo_texto):
        salidas = []
        for registro in registros:
            if campo_texto not in registro:
                raise KeyError(f"Campo de texto ausente: {campo_texto}")
            salidas.append({**registro, "etiqueta": "neutral"})
        return salidas


def test_analizador_ejemplo_satisface_contrato():
    assert isinstance(AnalizadorEjemplo(), AnalizadorSentimiento)


def test_salidas_vinculables_por_clave_y_cardinalidad():
    registros = [
        {"news_id": "n1", "empresa": "A", "titular": "A reporta beneficios"},
        {"news_id": "n2", "empresa": "B", "titular": "B recorta previsiones"},
    ]
    salidas = AnalizadorEjemplo().puntuar(registros, campo_texto="titular")
    assert [s["news_id"] for s in salidas] == ["n1", "n2"]
    assert [s["empresa"] for s in salidas] == ["A", "B"]


def test_fallo_por_campo_de_texto_ausente():
    with pytest.raises(KeyError):
        AnalizadorEjemplo().puntuar([{"news_id": "n3"}], campo_texto="titular")
