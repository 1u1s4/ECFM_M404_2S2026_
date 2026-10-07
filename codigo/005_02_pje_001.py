total = 0
fin = 1000

factor_ultimo_3 = fin // 3
factor_ultimo_5 = fin // 5

for i in range(1, factor_ultimo_3 + 1):
    factor = 3 * i
    if factor < fin:
        total += factor

for i in range(1, factor_ultimo_5 + 1):
    factor = 5 * i
    if factor < fin:
        total += factor

print(total)