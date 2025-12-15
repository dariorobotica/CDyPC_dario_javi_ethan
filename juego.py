import random

numero_para_adivinar=random.randint(1,100)

print(numero_para_adivinar)

print("Adivina el número que me he invitado del 1 al 100, EN SOLO 10 INTENTOS. Esta vez con pistas")

numero_enletrado=input()
numero_adivinado=int(numero_enletrado)

intentos=0

while (numero_adivinado!=numero_para_adivinar)and(intentos<10):
	
	if(numero_adivinado>numero_para_adivinar):
		print("INCORRECTO. Apunta más BAJO")
		
	else:
		print("INCORRECTO. Apunta más ALTO")

	numero_enletrado=input()
	numero_adivinado=int(numero_enletrado)
	intentos=intentos+1
	
if(intentos>=10):
	print("Se te acabaron los intentos. Vuelve otro día")
	
	
else:
	if(numero_adivinado==numero_para_adivinar):
		print("Felicidades lo has adivinado, eres un máquina")	
	else:
		print("has perdido")
