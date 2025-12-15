import random

numero_para_adivinar=random.randint(1,100)

print(numero_para_adivinar)

print("Adivina el número que me he invitado del 1 al 100 en el menor número de intentos. Esta vez con pistas")
#En este programa se va a hacer el juego de adivinar números pero ahora se dice si es mayor o menor
numero_enletrado=input()
numero_adivinado=int(numero_enletrado)

intentos=1

while (numero_adivinado!=numero_para_adivinar):
	
	if(numero_adivinado>numero_para_adivinar):
		print("INCORRECTO. Apunta más BAJO")
		
	else:
		print("INCORRECTO. Apunta más ALTO")

	numero_enletrado=input()
	numero_adivinado=int(numero_enletrado)
	intentos=intentos+1
	
if(numero_adivinado==numero_para_adivinar):
		if(intentos==1):
			print("Lo has adivinado a la primera!!!!")
		else:
			print("Felicidades lo has adivinado, eres un máquina")
			print("Has tardado en encontrar el número este número de intentos:"+str(intentos))	
