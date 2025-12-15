
lista_numeros=[3,4,8,43]
lista_numeros2=[]
lista_numeros2.append(6)
lista_numeros2.append(100)

print(lista_numeros)
print(lista_numeros2)

lista_numeros2.insert(1,12)

print("-----------------")
print(lista_numeros2)

lista_numeros2.pop(0)

print("-----------------")
print(lista_numeros2)

print("-----------------")

"""
el len sirve para que te diga cuantas posiciones hay en la lista
"""

print(len(lista_numeros))
print(len(lista_numeros2))

print("-----------------")
"""
solo se puede poner un dato por pop y por append
"""

lista_numeros.pop(3)
lista_numeros.pop(2)
lista_numeros.append(12)
lista_numeros.append(13)
print(lista_numeros)

print("-----------------")

print(lista_numeros2[1]+lista_numeros[2])
print("-----------------")
"""
codigo que recorre la lista sabiendo la posición (posicion)
"""
print("-----------------")
for posicion in range(len(lista_numeros)):
	print(lista_numeros[posicion])
"""
codigo que  recorre la lista de numeros sin necesidad de saber la posicion
"""
print("-----------------")
for numero in lista_numeros:
	print(numero)
