import random

#El comando de import sirve para importar bibliotecas de información sacadas de Internet

numero_para_adivinar=random.randint(1,5)

#El comando de randint está sacado de esta biblioteca y sirve para escoger un numero aleatorio

print("Adivina el número que me he invitado del 1 al 5")

numero_enletrado=input()
numero_adivinado=int(numero_enletrado)

#Luego en este programa se pregunta si el número que el usuario ha puesto es el mismo que se ha escogido aleatoriamente
#Si se adivna pues se le hace saber al usuario por pantalla, también si es al revés

if (numero_adivinado==numero_para_adivinar):
	print("muy bien lo has adivinado")

else:
	print("no lo has adivinado")
	
print("SE ACABÓ EL JUEGO")
