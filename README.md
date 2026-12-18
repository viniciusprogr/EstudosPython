# 🐍 Estudos Python

Repositório com os exercícios que estou fazendo enquanto aprendo os fundamentos da linguagem **Python**. Cada arquivo trata de um assunto, do primeiro `print` até classes e funções lambda.

## 📂 Conteúdo

| Arquivo | Assunto | O que pratica |
|---|---|---|
| [`meu_app.py`](meu_app.py) | Primeiro programa | Variáveis, atribuição e `print()` |
| [`operadores.py`](operadores.py) | Operadores aritméticos | `+`, `-`, `*`, `/`, `%` e formatação com `.format()` |
| [`interacao_com_usuario.py`](interacao_com_usuario.py) | Entrada de dados | `input()` e conversão de tipos com `int()` |
| [`condicional.py`](condicional.py) | Estruturas condicionais | `if` / `elif` / `else`, operadores de comparação e `and` |
| [`impar_par.py`](impar_par.py) | Par ou ímpar | Resto da divisão (`%`) e o operador `or` |
| [`lista.py`](lista.py) | Listas e tuplas | Índices, mutabilidade, `len()`, `type()` e conversão com `tuple()` |
| [`conjunto_subconjunto.py`](conjunto_subconjunto.py) | Conjuntos (`set`) | União, interseção, diferença, diferença simétrica, subconjunto e superconjunto |
| [`metodos.py`](metodos.py) | Classes e métodos | Classe `Calculadora`, `self`, `return` e `raise ValueError` |
| [`lambda.py`](lambda.py) | Funções anônimas | `def` × `lambda`, `map()`, `filter()`, `sorted(key=...)` e funções que criam funções |

## ▶️ Como executar

É preciso ter o [Python 3](https://www.python.org/downloads/) instalado.

```bash
git clone https://github.com/viniciusprogr/EstudosPython.git
```

```bash
cd EstudosPython
```

Depois é só rodar o arquivo que quiser, por exemplo:

```bash
python lambda.py
```

> Os arquivos `interacao_com_usuario.py`, `condicional.py` e `impar_par.py` pedem números pelo teclado.
>
> O `metodos.py` só define a classe `Calculadora`. Para usá-la, importe a classe em outro arquivo:
>
> ```python
> from metodos import Calculadora
>
> calc = Calculadora()
> print(calc.somar(2, 3))  # 5
> ```

## 🗺️ Trilha de estudos

- [x] O que é Python e configuração do ambiente
- [x] Variáveis, operadores aritméticos e interação com o usuário
- [x] Estruturas condicionais
- [x] Laços de repetição
- [x] Listas e tuplas
- [x] Conjuntos e subconjuntos
- [x] Métodos, funções e classes
- [x] Módulos, importação e funções anônimas (lambda)
- [ ] Gerar, copiar, mover, escrever e ler arquivos externos
- [ ] Data e hora
- [ ] Exceções com `try`, `except`, `else` e `finally`
- [ ] Pacotes e requisições com `requests`

## 🛠️ Tecnologias

- Python 3
