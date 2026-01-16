"""
Docstring for practica4
pedir al usuario que ingrese 20 números repetidos y sin repetir
los almacene en una lista y luego muestre la lista ordenada de menor a mayor,
también nos diga cuantos son repetidos y cuantas veces se repitieron
separarlos entre pareales e impares

[5,3,2,8,5,3,2,1,4,6,8,6,5,3,2,1,0,4,6,8,9]

5-2
2-3
3-3
pares: [2,8,4,6]
impares: [5,3,1,7,9]
Pedir los números que se repitan y sin repetir
"""


lista1=[]
for i in range(20):
    num = int(input("escoge distintos numeros 20 veces: "))
    lista1.append(num)
lista1.sort()
print(lista1)

pares=[]
impares=[]

for num in lista1:
    if num % 2 == 0:
        if num not in pares:
            pares.append(num)

    else:
        if num not in impares:
            impares.append(num)
print(pares)
print(impares)

repetidos={}
for num in lista1:
    if num in repetidos:
        repetidos[num] +=1
    else:
        repetidos[num] = 1

repe = 0
for num, cantidad in repetidos.items():
    if cantidad > 1:
        print(num, "-", cantidad, "veces")
        repe+=1


