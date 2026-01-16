texto="desarrollo web profesional utl"
print(texto)
print(texto.lower()) #texto normal
print(texto.upper()) #texto normal
print(texto.title()) #Pone en mayúsculas
print(texto.find("al")) #encuentra donde esta al
print(texto.count("e")) #busca todas las e
print(texto.replace("e", "a")) #reemplaza las e por las a

cadenaSeparada=texto.split(" ") #busca las palabras que están separadas por el espacio
print(cadenaSeparada)
print(type(cadenaSeparada))#saber el tipo de dato que es
print(cadenaSeparada[3]) #imprime el número 3