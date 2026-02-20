# Programa que pide un número, lo convierte a entero
# y verifica si es par o impar usando el módulo (%)

# Pedir un número al usuario (input siempre devuelve string)
numero = input("Ingresa un número: ")

# Convertir de string a entero
numero = int(numero)

# Verificar si es par o impar con el operador módulo (%)
# Si el residuo de dividir entre 2 es 0, el número es par
if numero % 2 == 0:
    print("¡Ganaste! El número es par.")
else:
    print("Trata de nuevo, el número es impar.")
