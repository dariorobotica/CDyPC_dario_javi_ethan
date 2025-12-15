suma=0
#En este programa se van a sumar todos los numeros del 0 al 100 entre sí
#Para ello se indica que una variable vale 0 y esta será la que recopile todas las sumas

for vuelta in range(1,101):
	
	#El comando str sirve para expresar los datos que queramos en forma de cadena
	
	print("Suma parcial "+str(vuelta)+" + "+str(suma))
	
	#Aquí lo que se hace es que suma (la variable) es la propia variable mas la vuelta en la que se encuentre el for
	#Por ejemplo en la vuelta 1, le sumará 1, en la vuelta 2, le sumará 2, y así hasta el 100
	
	suma=suma+vuelta

print("----------------------------------------------------------------")
print("la suma total es:")
print(suma)
