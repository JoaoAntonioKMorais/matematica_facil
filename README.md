```
-Matemática Fácil:
Uma biblioteca Python simples, didática e open-source desenvolvida para facilitar cálculos matemáticos básicos.
Ideal para estudantes, professores e qualquer pessoa que precise realizar operações matemáticas de forma rápida, clara e reutilizável.
----------------------------------
-Funcionalidades:
A biblioteca oferece funções matemáticas essenciais:
----------------------------------
-Operações Aritméticas:
somar(a, b) — Retorna a soma entre dois números.
subtrair(a, b) — Retorna a diferença entre dois números.
multiplicar(a, b) — Retorna o produto entre dois números.
dividir(a, b) — Divide um número pelo outro, com tratamento de divisão por zero.
----------------------------------
-Outras Funções
potencia(base, expoente) — Calcula base elevado ao expoente.
raiz_quadrada(x) — Calcula a raiz quadrada de um número.
fatorial(n) — Calcula o fatorial de um número inteiro.
----------------------------------
-Instalação
Você pode instalar a biblioteca com:
pip install -i https://test.pypi.org/simple/ matematica-facil
----------------------------------
Como Usar (Quickstart)
import matematica_facil as mf

print(mf.somar(10, 5))
print(mf.multiplicar(3, 4))
print(mf.potencia(2, 8))
print(mf.fatorial(5))
----------------------------------
-Estrutura do Projeto
matematica_facil/
│
├── src/
│   └── matematica_facil/
│       ├── __init__.py
│       └── operacoes.py
│
├── README.md
├── LICENSE
├── pyproject.toml
└── dist/
----------------------------------
-Tecnologias Utilizadas:
Python 3.11+
Setuptools para empacotamento
Twine para publicação
Git + GitHub para versionamento
TestPyPI para distribuição
----------------------------------
-Publicação:
Este pacote foi publicado no TestPyPI, ambiente de testes do Python Package Index, para simular o processo real de distribuição open-source.

-Publicação realizada com:
python -m build
python -m twine upload --repository testpypi dist/*
----------------------------------
Autores:

João Antonio Koerich de Morais, Moacir Simas Neto
GitHub: https://github.com/JoaoAntonioKMorais/matematica_facil
```
