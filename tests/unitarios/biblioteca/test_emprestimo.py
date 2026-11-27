import pytest

from app.biblioteca.emprestimo import calcular_multa_atraso


def test_exemplo():
    resultado = calcular_multa_atraso(1)
    assert resultado == 1.50

def test_multa_professor_4_dias():
    resultado = calcular_multa_atraso(4, "professor")
    assert resultado == 3.00

def test_multa_professor_com_texto_normalizado():
    resultado = calcular_multa_atraso(4, " Professor ")
    assert resultado == 3.00

def test_multa_funcionario_10_dias():
    resultado = calcular_multa_atraso(10, "funcionario")
    assert resultado == 28.00

def test_teto_maximo_multa():
    resultado = calcular_multa_atraso(25, "aluno")
    assert resultado == 60.00