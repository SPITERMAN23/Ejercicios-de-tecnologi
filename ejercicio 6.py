costo_curso=30
nombre=input("ingresa tu nombre")
abono=int(input("cuanto vas a ingresar"))
if abono>=costo_curso:
	 vuelto=abono-costo_curso
	 print(f"solvente:tu vuelto es: {vuelto}")
else:
	faltante=Abono-costo_curso
	print(f"deudor faltante:{faltante}")