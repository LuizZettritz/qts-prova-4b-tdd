import pytest

from app.biblioteca.emprestimo import calcular_multa_atraso


def test_exemplo():
    resultado = calcular_multa_atraso(1)
    assert resultado == 1.50
    
def test_multa_professor_4_dias():
    resultado = calcular_multa_atraso(4, "professor")
    assert resultado == 3.00