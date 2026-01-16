import os

def funcion1():
    os.system("cls")
    print("IDGS803 - Desarrollo Web Profesional")

def funcion2(nombre):
    print("Hola ", nombre)

def funcion3(num1,num2):
    suma=num1+num2
    return suma



    
def main():
    funcion1()
    funcion2("Juan Perez")
    resultado=funcion3(2,3)
    print("el resultado es: ", resultado)

if __name__ == "main":
    print("Ejecutando el módulo 05-funciones.py")
    main()