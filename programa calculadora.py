def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        print("Error: No se puede dividir entre cero")
        return 0
    return a

# --- PROGRAMA PRINCIPAL --- #

print("CALCULADORA")
print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")

opcion = int(input("Selecciona una opcion: "))

num1 = float(input("Introducer el primer numero"))
num2 = float(input("Introduce el segundo numero"))

if opcion == 1:
    resultado = sumar(num1, num2)
elif opcion == 2:
    resultado = restar(num1, num2)
elif opcion == 3:
    resultado = multiplicar(num1, num2)
elif opcion == 4:
    resultado = dividir(num1, num2)
else:
    print("Opcion no valida")
    resultado = 0

print("El resultado es:", resultado)