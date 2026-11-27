import pytest

from app.biblioteca.emprestimo import calcular_multa_atraso


def test_exemplo():
    resultado = calcular_multa_atraso(1)
    assert resultado == 1.50