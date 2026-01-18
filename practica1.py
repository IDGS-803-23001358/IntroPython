num1 = int(input("Ingresa el primer número: "))
veces = int(input("Ingresa el segundo número: "))

resultado = 0
x = 0
tem = ""

while x < veces:
    resultado += num1
    tem += str(num1)
    if x < veces - 1:
        tem += "+"
    x += 1

print(tem + "=" + str(resultado))



