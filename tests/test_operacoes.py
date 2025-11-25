from matematica_facil.operacoes import (
    somar, subtrair, multiplicar, dividir,
    potencia, raiz_quadrada, fatorial
)

def test_somar():
    assert somar(2, 3) == 5

def test_subtrair():
    assert subtrair(5, 2) == 3

def test_multiplicar():
    assert multiplicar(3, 4) == 12

def test_dividir():
    assert dividir(10, 2) == 5

def test_potencia():
    assert potencia(2, 3) == 8

def test_raiz_quadrada():
    assert raiz_quadrada(9) == 3

def test_fatorial():
    assert fatorial(5) == 120