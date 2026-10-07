from math import inf

arreglo = [3, 4, -1, 2]

suma = 0
for elemento in arreglo:
    suma += elemento # suma = suma + elemento

print(suma)
print(sum(arreglo))


mayor = -inf
for elemento in arreglo:
    if elemento > mayor:
        mayor = elemento

print(mayor)
print(max(arreglo))