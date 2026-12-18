# EXPLICANDO LAMBDA EM PYTHON
# Uma lambda é uma função pequena, geralmente escrita em uma única linha:
# lambda argumentos: expressão


# 1. Função normal e lambda equivalente

def dobrar_normal(numero):
    return numero * 2


dobrar_lambda = lambda numero: numero * 2

print("Função normal:", dobrar_normal(5))
print("Lambda:", dobrar_lambda(5))


# 2. Lambda com mais de um argumento
somar = lambda x, y: x + y
print("Soma:", somar(10, 7))


# 3. Lambda com listas: map aplica a função a cada item
numeros = [1, 2, 3, 4, 5]
dobrados = list(map(lambda numero: numero * 2, numeros))
print("Números dobrados:", dobrados)


# 4. Lambda com listas: filter mantém os itens que passam no teste
pares = list(filter(lambda numero: numero % 2 == 0, numeros))
print("Números pares:", pares)


# 5. Lambda usada para ordenar
# key informa ao sorted por qual valor cada item deve ser comparado.
alunos = [("Ana", 8), ("Bruno", 6), ("Carlos", 9)]
por_nota = sorted(alunos, key=lambda aluno: aluno[1], reverse=True)
print("Alunos por nota:", por_nota)


# 6. Lambda dentro de outra função (função que cria funções)
def criar_multiplicador(multiplicador):
    return lambda numero: numero * multiplicador

vezes_tres = criar_multiplicador(3)
print("Multiplicação criada pela lambda:", vezes_tres(4))


# Observação: lambdas são úteis em situações curtas. Para cálculos grandes,
# é mais legível criar uma função normal com def.
