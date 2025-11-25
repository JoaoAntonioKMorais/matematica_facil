def somar(a, b):
    """Retorna a soma entre dois números."""
    return a + b

def subtrair(a, b):
    """Retorna a diferença entre dois números."""
    return a - b

def multiplicar(a, b):
    """Retorna o produto entre dois números."""
    return a * b

def dividir(a, b):
    """Realiza divisão com tratamento de erro."""
    if b == 0:
        raise ValueError("Não é possível dividir por zero.")
    return a / b

def potencia(base, expoente):
    """Retorna base elevada ao expoente."""
    return base ** expoente

def raiz_quadrada(x):
    """Retorna a raiz quadrada de um número."""
    if x < 0:
        raise ValueError("Não é possível calcular raiz de número negativo.")
    return x ** 0.5

def fatorial(n):
    """Calcula o fatorial de um número inteiro."""
    if n < 0:
        raise ValueError("Fatorial não existe para negativos.")
    if n == 0:
        return 1
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado
