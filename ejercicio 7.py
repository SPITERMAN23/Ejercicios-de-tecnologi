print("--- Ejemplo en Consola ---")

destino = input("Destino (nacional/internacional): ")
peso = float(input("Peso del paquete (kg):"))

costo= 0

if destino == "nacional":
    costo= peso * 5.00
elif destino == "internacional":
	costo= peso * 15.00
else:
	print("!!!INVALIDO!!! no existe ese tipo de destino")
	
recargo = 0
if peso > 10:
    recargo = 10.00

total=costo + recargo

print(f"Costo base: $ {costo} USD | Recargo por volumen: $ {recargo} USD | Total: $ {total} USD")