"""
Hazme una funcion donde al darle una lista me de un elemento aleatorio
"""

import random

lista_numeros=[3,5,8,23,12]

def lista_aleatoria(lista_numeros):
	longitud=len(lista_numeros)
	variable=random.randint(0,longitud-1)
	return lista_numeros[variable]
#Hay una función donde al pedirla usa el random para dar un elemento aleatorio de la lista
numero_elegido=lista_aleatoria(lista_numeros)

print(numero_elegido)
