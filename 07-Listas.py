"""
Docstring for 07-Listas
Una lista es una secuencia de elementos
se crea con []
"""
lista1=["Dario",33,9.5,True,"German",20.8]
#Formas de recorrer las listas
print(lista1) #se ve normal
print(lista1[:]) #se ve normal
print(lista1[2]) #solo manda el segundo, recuerda que inicia de 0
print(lista1[-1]) #Solo manda el último
print(lista1[0:3]) #los primero del 0 al 3
print(lista1[3:]) #los que pasan del 3 en adelante

lista1.append("Pedro") #aquí no tienes que poner donde lo quieres
print(lista1)
lista1.insert(2, "Ana") #lo va a insertar en donde indico osea en el 2
print(lista1)
lista1.extend(["uno",1.1,False])
print(lista1)


lista1.remove(33) #va a remover el primer 33 que existe
print(lista1)
lista1.pop() #Elimina el último elemento de la lista
print(lista1)

lista2=["tres","cuatro"]
lista3= lista1+lista2
print(lista3)

print(lista2*4)
lista4=[2,1,5,4,3]
print(lista4)
lista4.sort() #ordena la lista
print(lista4)
