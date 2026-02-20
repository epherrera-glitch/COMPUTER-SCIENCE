# Programa que realiza operaciones básicas entre dos números
# y evalúa cuál de los dos es mayor.
''' --- LITERAL A ---'''
print("EJERCICIO 2")
print()
print("LITERAL A")
# Solicita al usuario que ingrese dos números enteros
print()
num_1 = int(input("Ingresa primer numero "))
num_2 =int(input("Ingresa segundo numero "))
# Realiza e imprime las operaciones básicas
print()
print("La suma de tus numeros es: ", num_1 + num_2)
print("La resta de tus numeros es: ", num_1 - num_2)
print("El producto de tus numeros es: ", num_1 * num_2)
'''--- LITERAL B ---'''
print()
print("LITERAL B")
# Compara los dos números ingresados
print()
if num_1> num_2:
# Si el primer número es mayor, se multiplica por 10
    print("El número 1 es mayor que el numero 2, por lo tanto lo multiplicamos por 10:", num_1 * 10 )
else:
    # Si no es mayor, se suman los dos números
    print("El número 1 no es mayor que el número 2, por lo tanto sumamos ambos:")
    print("Resultado:", num_1 + num_2)