from typing import List, Tuple

def dividir(a, b):
    valor = 0
    try:
        valor = a / b
    except ZeroDivisionError:
        valor = 'No definido'
    else:
        valor = a / 1
    
    return valor
        

def calcular(datos: List[Tuple[int, int]]):
    datos_modificados = []
    for a, b in datos:
        datos_modificados.append(dividir(a, b))
    
    return datos_modificados

datos = [(1, 2), (4, 6), (1, 0), (2, 9)]

print(calcular(datos))