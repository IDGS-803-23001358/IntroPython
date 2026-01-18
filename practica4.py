
Lista1 = []

for i in range(20):
    num = int(input("Ingresa un número: "))
    Lista1.append(num)


Lista1.sort()
print("Lista ordenada:", Lista1)


contador = {}

for i in Lista1:
    if i in contador:
        contador[i] += 1
    else:
        contador[i] = 1

print("\nNúmeros repetidos:")
for numero, veces in contador.items():
    if veces > 1:
        print(f"{numero} se repite {veces}")


pares = []
impares = []

for n in Lista1:
    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)

print("Pares:", pares)
print("Impares:", impares)

