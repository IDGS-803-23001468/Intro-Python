"""
Docstring for practica1

operación de multiplicación de a x b utilizando sumas 

a=3
b=4
salida: 3+3+3+3=12
"""

a=3
b=4
resultado = 0
multiplicacion = ""
x = 0

while x < b:
    resultado += a
    multiplicacion += str(a)
    if x < b - 1:
        multiplicacion += "+"
    x += 1

print(multiplicacion + "=" + str(resultado))

