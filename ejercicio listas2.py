
def elemento_existe(lista, elemento):
	veces=0
	for item in lista:
		if (item==elemento):
			veces=veces+1
	return veces
#En este programa la función devuelve el número de veces que sale un elemento en la lista
lista_cosas=["cara", "cruz", "canto", "pelo", "pata", "cara", "rabo"]

elemento_elegido=elemento_existe(lista_cosas, "cruz")

print(elemento_elegido)

elemento_elegido=elemento_existe(lista_cosas, "hola")

print(elemento_elegido)

elemento_elegido=elemento_existe(lista_cosas, "cara")

print(elemento_elegido)
