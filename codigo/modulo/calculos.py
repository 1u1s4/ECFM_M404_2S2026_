def promedio(lista: list[float]) -> float:
    """Retorna el promedio de una secuencia no vacía."""
    suma = sum(lista)
    n = len(lista)
    return f'{suma / n:2f}'

def distancia_R2(punto_1, punto_2):
    distancia = ((punto_1[0] - punto_2[0]) ** 2 + (punto_1[1] - punto_2[1]) ** 2 ) ** 1/2
    return distancia
