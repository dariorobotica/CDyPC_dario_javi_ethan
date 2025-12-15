import math 

print("Vamos a solucionar una ecuacion de grado 2")

def ecuacion_grado2 (a,b,c):
	pre_discriminante=b*b-4*a*c
	
	if (pre_discriminante)<0:
		
		print("La ecuación no tiene solución")

	elif (pre_discriminante==0):
		print("La ecuación es de solución única")
			
		discriminante0=-b/2*a
			
		print (discriminante0)
			
	else:
		discriminante=math.sqrt(pre_discriminante)
		
		ecuacion1=(-b+discriminante)/2*a
		
		ecuacion2=(-b-discriminante)/2*a
		
		print("Solución con el discriminante en positivo=")
		
		print(ecuacion1)
		
		print("Solución con el discriminante en negativo=")
		
		print(ecuacion2)

ecuacion_grado2(2,-14,3)
#Aquí se nombra la función con las variables a,b,c y se hace por dentro la función y nada más se devuelve el resultado


ecuacion_grado2(23,345,39)



