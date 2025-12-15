def ecuacion (a,x,n):
	f=a*x+n
	return f
#Esto es una dunción, el programa no la ve hasta que se le nombra
for vueltas_ecuacion in range (1,101):
	
	solucion=ecuacion(3,vueltas_ecuacion,2)
	#por ejemplo aquí se devuelve lo que se ha hecho en la función
	print("("+str(vueltas_ecuacion)+","+str(solucion)+")")
