from math import sqrt

assert sqrt(9) == 3.0
assert sqrt(0) == 0.00
assert sqrt(0.25) == 0.5

print("Tres casos verificados")


from math import sqrt

try:
    sqrt(-1)
except ValueError:
    pass
else:
    raise AssertionError("Faltó rechazar el negativo")

print("Rechazo verificado")


from math import isclose

obtenido = 0.1 + 0.2
print(obtenido == 0.3) # False
assert isclose(obtenido, 0.3, rel_tol=1e-12)
assert isclose(1e-14, 0.0, abs_tol=1e-12)