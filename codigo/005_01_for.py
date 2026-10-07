for i, _ in [(1,-2), (3,-4)]:
    print(i)


total = 0

for i in range(101):
    # total = total + i
    total += i
    # total *= i
    # total -= i

print(total)


for x in range(-2, 3):
    y = x ** 2 - 1
    print(f"{x:5d} {y:2d}")


n = int(input("n > 0: "))
while n <= 0:
    print("Debe ser positivo")
    n = int(input("n > 0: "))

print("Aceptado:", n)