usuario=input("cual es el usuario?")
clave=input("cual es la clave?")

if usuario=="Admin" and clave=="python":
	print("acceso concedido admin")

elif usuario=="alumno" and clave=="curso":
	print("Acceso concedido alumno")
	
else:
	print("usuario no registrado")