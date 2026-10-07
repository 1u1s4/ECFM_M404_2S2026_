x = int(input('Ingrese un entero: '))

if x < 0:
    x, valor = -x, 'Rama negativa'
elif x == 0:
    x, valor = 0, 'Rama 0'
else:
    x, valor = x, 'Rama positiva'

print(x, valor)


def condicional(x):
    ...
    return 2 * x + 1, True

valor, condicion = condicional(10) 

if condicion:
    print(valor)