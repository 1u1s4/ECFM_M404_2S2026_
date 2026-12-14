datos = [(12, 'aa'), (34, 'as'), (13, 'op')]

print([(i, *dato) for i, dato in enumerate(datos)])

for i, numero, letras in [(i, *dato) for i, dato in enumerate(datos)]:
    print(i, 2*numero, letras.upper())


for i in range(len(datos)):
    dato = datos[i]

    print(i, *dato)