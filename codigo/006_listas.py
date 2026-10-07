lista_1 = [1, -1, 1, -1]
lista_2 = [1, 2, 3, 4]
longitud_1 = len(lista_1)
longitud_2 = len(lista_2)

print(lista_1 + lista_2)

lista_suma = []
if longitud_1 == longitud_2:
    for i in range(longitud_1):
        suma = lista_1[i] + lista_2[i]
        lista_suma.append(suma)
    print(lista_suma)
else:
    print('Deben ser de la misma longitud.')


lista_zip = list(zip(lista_1, lista_2))
lista_suma = []
for i, j in lista_zip:
    lista_suma.append(i + j)
print(lista_suma)

print([i + j for i, j in list(zip(lista_1, lista_2))])