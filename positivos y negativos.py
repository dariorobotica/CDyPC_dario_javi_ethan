print("¿Es tu numero positivo o negativo?")

letra=input()
numero=int(letra)

#Este programa es como los dos anteriores solo que dentro de un if, se hace otra pregunta de if o else

if(numero>=0):
	
	#Aquí vemos que después de la pregunta de si la cifra es mayor o igual que cero, se vuelve a preguntar si es igual que 0 o mayor
	
	if(numero==0):
		print("que listo eres poniendo 0 eh")
	else:
		print("es POSITIVO")
		print("congratulaciones")

		
else:
	print("es NEGATIVO")
	print("se más positivo, ja ja ja")

print("fin del programa")
