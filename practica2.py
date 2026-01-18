 

def suma(num1,num2):
  suma = num1 + num2 
  return suma

def resta (num1,num2):
  resta= num1-num2
  return resta

def multiplicacion(num1,num2):
    multiplicacion= num1*num2
    return multiplicacion

def division(num1,num2):
   division= num1/num2
   return division

def main():
 print ("\n-----MENU-----")
 print("1. suma")
 print("2. resta")
 print("3. Multiplicar")
 print("4. Dividir")
 print("5. Salir")
 
 opcion= input("Elige una opción ")  

 if opcion == 5 :
  print("programa terminado")
  return 
 if opcion in ["1","2","3","4"]:
  num1= float(input("ingresa el primer número "))
  num2= float(input("ingresa el segundo número "))
  if opcion == "1":
   print("Resultado:", suma(num1, num2))
  elif opcion =="2":
   print("Resultado:", resta(num1, num2))
  elif opcion =="3":
   print("Resultado:", multiplicacion(num1,num2))
  elif opcion =="4":
   print("Resultado:", division(num1,num2))


main()
 
