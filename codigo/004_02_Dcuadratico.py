# Programa de discriminante cuadratico
# Entradas: a, b, c
# Salidas: -1, 0, 1
#  -1: imaginarias
#   0: reales, iguales
#   1: reales, diferentes

a = int(input('Ingrese a: '))
b = int(input('Ingrese b: '))
c = int(input('Ingrese c: '))

discriminante = b ** 2 - 4 * a * c

if discriminante < 0:
    salida = -1
elif discriminante == 0:
    salida = 0
else:
    salida = 1