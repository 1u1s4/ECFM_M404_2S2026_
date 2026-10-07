import calculos as cs
# from calculos import promedio

def main():
    lista_prueba = [1, 1.1, 0.9, 0.75, 1.9]
    print(cs.promedio(lista_prueba))

    print(cs.distancia_R2(
        (1, 1),
        (-5, 2)
    ))

if __name__ == "__main__":
    main()