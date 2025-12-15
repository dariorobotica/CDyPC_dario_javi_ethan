print("dime el password")
letras=input()
intentos=0

#En este cas se le dan dos condiciones al while, gracias a que se pone and
#Las condiciones son: la misma de antes, adivinar la contraseña, y recuenta el número de intentos, si te pasas de tres también sales del while

while(letras!="1234")and(intentos<3):
	print("no te conozco")
	print("dime el password")
	letras=input()
	
#Se añade una suma de intentos, así cada bucle que de el while, será contado, y al cuarto intento sale del while

	intentos=intentos+1
	
#Al salir del while, se meten en un if, ya que no se sabe si se ha salido por la condición de la contraseña o la del número de intentos

if(intentos>=3):
	
	#Si el número de intentos es 3 o mayor pues se acabaron los intentos
	
	print("se acabaron los intentos")
	
else:
	
	#Y si no es porque ha salido porque se ha adivinado la contraseña así que "hola pepe"
	
	print("hola Pepe")
