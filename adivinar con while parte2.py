import random

numero_para_adivinar=random.randint(1,100)

print("numero_para_adivinar")

print("Adivina el número que me he invitado del 1 al 100, EN SOLO 10 INTENTOS. Esta vez con pistas")

#Este programa tiene el mismo funcionamiento que el anterior solo que son números del 1 al 100 y que te da pistas de si es mayor o menor
#Es decir te va diciendo si el número que has puesto es mayor o menor al que tienes que adivinar

numero_enletrado=input()
numero_adivinado=int(numero_enletrado)

intentos=0

#La introducción de variables es igual que el anterior ejemplo

while (numero_adivinado!=numero_para_adivinar)and(intentos<10):
	
#Las condiciones del while son idénticas también
#Solo que se introduce un if, para saber si el número que ha puesto el usuario es mayor o menor al que tiene que adivinar

	if(numero_adivinado>numero_para_adivinar):
		print("INCORRECTO. Apunta más BAJO")
		
		#El número que ha puesto el usuario es mayor al que tiene que adivinar
		
	else:
		print("INCORRECTO. Apunta más ALTO")
		
		#El número que ha puesto el usuario es menor al que tiene que adivinar
		
	numero_enletrado=input()
	numero_adivinado=int(numero_enletrado)
	
	#El usuario vuelve a poner otro intento
	
	intentos=intentos+1
	
	#Se suma un intento
	
if(intentos>10):
	print("Se te acabaron los intentos. Vuelve otro día")

#Lo mismo de antes de preguntar porque condición ha salido

else:
	if(numero_adivinado==numero_para_adivinar):
		print("Felicidades lo has adivinado, eres un máquina")	
	else:
		print("No lo has adivinado")
