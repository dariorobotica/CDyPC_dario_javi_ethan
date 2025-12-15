print("En este programa vamos a hacer una media de los números que quieras")
print("Dime la cantidad de números que vas a colocar")

#En este programa se va a hacer una media de números, pero sabiendo la cantidad de números que se le van a dar al programa

vueltas=int (input())

#Aquí el usuario le da el número de números que le va a decir

numerom=0

#Se introduce una variable que llevará el recuento de número
#Se va a usar un for porque sabemos el número de vueltas que queremos dar

for media in range(vueltas):
	print("Dime uno de los números")
	numero1=int (input())
	
	#Aquí el usuario pone los números
	
	numerom=numerom+numero1
	
	#Y aquí se suman y se guardan en la variable numerom		


numero_media=numerom/vueltas

#Para hacer la media se divide la suma de todos los números, por el número de números que hay, en este caso las vueltas que se han dado

print("Con los datos que me has aportado ya te puedo decir la media")    
print("La media es " +str(numero_media))

#Aquí al final el programa presenta de manera bonita el resultado
