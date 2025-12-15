print("Ve diciendome numeros para hacer una media, cuando quieras parar dime la palabra (fin) y pararé")

#En este programa se irán recopilando números hasta que se diga "fin", y entonces se hará la media de esos números

vueltas=0
numero1=0
suma=0

#Se introducen todas las variables, incluyendo el número de vueltas que se dan para luego poder hacer la media

while (numero1!="fin"):
	
	#La condición que se da para el while es si el input que da el usuario es fin
	
	print("Dime un numero (o fin)")
	
	numero1=input()
	
	#Aquí el usuario pues pone un número o fin
	#Si es fin, pues se guarda en la memoria para que así se salga del while
	
	if(numero1=="fin"):
		numero1="fin"
		
	elif(vueltas==0):
		numeroa=int(numero1)
		
		#Si es un número y están en la primera vuelta se guarda este número aparte para que luego sea más fácil la media
		
	else:
		numero=int(numero1)
		suma=suma+numero
	
	#Si ya están en vueltas que no sea la primera pues se van sumando los número que se les va dando
	
	vueltas=vueltas+1
	
	#Aquí se lleva el conteo de vueltas que se dan 
	
print("Ahora que me has dado el comando de alto, te voy a decir la media:")
	
#Cuando sale del while pues se le suma a la suma de todos los números el primer número que se le dió y se divide por el número de vueltas	
	
media=(suma+numeroa)/(vueltas-1)
			

print( "La media es " +str(media))

#Al final se da el resultado de la media
