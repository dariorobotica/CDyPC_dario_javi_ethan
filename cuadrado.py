print("Dime un número y te hago un cuadrado _ x _ del número que me digas")

numero=int(input())

#En este programa la idea es hacer un cuadrado de las dimensiones que quiera el usuario
#Así que lo que se hará es dar vueltas según el número de filas que haya, por ejemplo si el número que se da es 4 serán 4 filas
#Pero un cuadrado no solo son filas sino que también haría falta hacer las columnas que lo forman, por ello el programa lo que hace es
#Da la primera vuelta y pone su respectiva fila, pero dentro de la vuelta de esa fila, da vueltas para hacer la columna, el numero de 
#Vueltas es el mismo que el numero de filas. Así creando la forma de cuadrados

for filas in range(numero):
	for columnas in range(numero):
		print(".", end="")#Esta primitiva es para que no se salre de renglón y se siga escribiendo en la misma línea
		
	print()#Hasta este print donde se pone un espacio vacío y se salta de renglón
