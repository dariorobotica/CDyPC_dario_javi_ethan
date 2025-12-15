print("Introduce la contraseña para aceder al sistema")

#Lo siguiente que vamos a ver es las variables, las cuales nos van a servir para guardar datos en la memoria de el ordenador

palabra_clave="pichon_69"

#El igual sirve para que lo escrito después de este se meta dentro de la variable
#Por ejemplo aquí ahora hay una variable la cual el ordenador la va a memorizar y va a saber que dentro esta la palabra pichon_69

#Aquí tenemos otra variable, pero un nuevo comando, INPUT(), el cual sirve para que el usuario pueda darle información por pantalla al 
#ordenador

letras=input()

#A continuación tenemos una de las primitivas más importantes para python el cual es el IF, y el ELSE
#Los cuales sirven para preguntar al ordenador

if(letras==palabra_clave):
	
	#Por ejemplo en este if se pregunta si la variable letras es igual a la palabra clave, si es igual continua, si no, va al else
	
	print("es correcta")
	print("bienvenido al sistema")

else:
	
	#llega al else si letras no es igual a palabra clave
	
	print("es INcorrecta")
	print("Vete a freír espárragos")


#sale del if o el else dependiendo de si es igual o no

print("fin del programa")
