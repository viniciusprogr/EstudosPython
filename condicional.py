a = int(input('Primeiro Valor :   '))
b = int(input('Segundo Valor :   '))
c = int(input('terceiro Valor :   '))

if a > b and a > c:
    print('o maior valor é {}' .format(a))
elif b > a and b > c:
    print('o maior valor é {}' .format(b))
else:
    print('o maior valor é {}' .format(c))
print('final do programa')

