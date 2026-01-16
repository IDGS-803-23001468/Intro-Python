"""
Docstring for practica3
Perdir un numero al usuario mostrar la tabla de multiplicar del numero
"""

numero = int(input("¿Que tabla de multi quieres? "))
for i in range(1,11):
    print(numero, "x", i, "=", numero * i)