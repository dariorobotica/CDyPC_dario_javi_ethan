print("¿Quieres saber si un número es multiplo de otro?")
print("El número grande que quieras saber si es divisible")

#Este programa quiere buscar si los números que les dices son múltiplos
#Para ello se le dice primero el grande

numero_gordo=int(input())

#PD: int(input()), es que está convirtiendo a cifras directamente el input que se le da

print("El numero chico si puede dividir el de arriba")

#Luego se le da el número más pequeño

numero_chico=int(input())

print("Te lo digo:")

g=numero_gordo
c=numero_chico

#Aquí simplemente he acortado el nombre de las variables para ahorrar tiempo

while(g<=0):
	
	#Se resta el número chico al número grande hasta que sea 0 o menos
	#Se usa el while para poder la condición de que se haga la resta hasta que el resultado sea 0
	
	g=g-c
	
	#PD: se hace así porque en las matemáticas, si se resta y llega hasta 0 es porque es múltiplo

if(g==0):
	print("Los numeros si son multiplos")
	
#Si sale 0 es porque es múltiplo

else:
	print("Los numeros no son multiplos")
	
#Si no sale 0 es porque no es múltiplo

