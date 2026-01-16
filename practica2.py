"""
Docstring for practica2
Realizar un programa que nos permita realizar las operaciones básicas *,-,+,/ utilizando la función para cada operación y pedir los dos parámetros 
1. Suma
2. Resta
3. División
4. dividir
5. salir
Opcion:
Luego de realizar cada operación se debe mostrar el resultado y regrsar el menú
"""


opcion=0


while opcion != 5:
    a=int(input("Escoge un número: "))
    b=int(input("Escoge otro número: "))
    opcion=int(input("presiona de que quieres 1. suma, 2. resta, 3. division 4. multiplicacion 5. salir: "))
    suma = a+b
    resta = a-b
    division= a/b
    multiplicacion=a*b

    if opcion == 1:
        print("Resultado: ", suma )
    elif opcion == 2:
        print("Resultado: ", resta)
    elif opcion == 3:
        print("Resultado: ", division)
    elif opcion == 4:
        print("Resultado: ", multiplicacion)
    elif opcion == 5:
        print("Hasta luego")
    else:
        print("Opción no válida")
    

    


