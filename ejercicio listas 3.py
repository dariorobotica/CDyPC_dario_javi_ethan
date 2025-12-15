
def elemento_apariciones_elemento(lista, elemento):
	lista_posiciones=[]
	contador=0
	for posicion in range(len(lista)):
		if (lista[posicion]==elemento):
			lista_posiciones.append(posicion)
	return lista_posiciones
		
	
			
lista_cosas=["cara", "cruz", "canto", "pelo", "pata", "cara", "rabo"]

elemento_elegido=elemento_apariciones_elemento(lista_cosas, "cruz")

print(elemento_elegido)

elemento_elegido=elemento_apariciones_elemento(lista_cosas, "hola")

print(elemento_elegido)

elemento_elegido= elemento_apariciones_elemento(lista_cosas, "cara")

print(elemento_elegido)
