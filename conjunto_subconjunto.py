conjunto = {1, 2, 3, 4, 5}
conjunto2 = {4, 5, 6, 7, 8}

conjunto_uniao = conjunto.union(conjunto2)

print('União dos conjuntos: {}'.format(conjunto_uniao))

conjunto_interseccao = conjunto.intersection(conjunto2)
print('Interseção dos conjuntos: {}'.format(conjunto_interseccao))

conjunto_diferenca = conjunto.difference(conjunto2)

conjunto_diferenca2 = conjunto2.difference(conjunto)
print('Diferença dos conjuntos: {}'.format(conjunto_diferenca))
print('Diferença dos conjuntos2: {}'.format(conjunto_diferenca2))

conjunto_subconjunto = conjunto.intersection(conjunto2)
print('Subconjunto dos conjuntos: {}'.format(conjunto_subconjunto))

conjunto_diferenca1 = conjunto.difference(conjunto2)
conjunto_diferenca2 = conjunto2.difference(conjunto)
print('Diferença dos conjuntos: {}'.format(conjunto_diferenca1))
print('Diferença dos conjuntos2: {}'.format(conjunto_diferenca2))

conjunto_differenca_simetrica = conjunto.symmetric_difference(conjunto2)
print('Diferença simétrica dos conjuntos: {}'.format(conjunto_differenca_simetrica))

conjunto_a = {1, 2, 3}
conjunto_b = {1, 2, 3, 4, 5}
conjuto_sunconjunto = conjunto_b.issubset(conjunto_a)
print('Conjunto A é subconjunto do conjunto B: {}'.format(conjuto_sunconjunto))

conjuto_supeset = conjunto_b.issuperset(conjunto_a)
print('Conjunto B é superconjunto do conjunto A: {}'.format(conjuto_supeset))

lista = ['cachorro', 'gato', 'pássaro']
