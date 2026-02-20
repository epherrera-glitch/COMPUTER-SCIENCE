print ("EJERCICIO 3")
# Pedimos los dos números al usuario
print()
num_1 = float(input("Ingresa el primer numero "))
num_2 =float(input("Ingresa el segundo numero "))
# Mostramos el menú de opciones
print()
print("\n¿Qué operación deseas realizar con tus dos números?")
print("1) Sumar")
print("2) Restar")
print("3) Multiplicar")
print("4) Dividir")
print("0) Salir")
# El usuario elige una opción
print()
opcion = input("Elige una opción: ").strip()

# Evaluamos la opción elegida

if opcion == "1":
    resultado = num_1 + num_2
    print("Resultado de la suma:", resultado)

elif opcion == "2":
    resultado = num_1 - num_2
    print("Resultado de la resta:", resultado)

elif opcion == "3":
    resultado = num_1 * num_2
    print("Resultado de la multiplicación:", resultado)

elif opcion == "4":
    if num_2 == 0:
        print("Error: no se puede dividir para 0.")
    else:
        resultado = num_1 / num_2
        print("Resultado de la división:", resultado)

elif opcion == "0":
    print("¡Gracias! Programa finalizado.")

else:
    print("Opción no válida. Intenta nuevamente.")