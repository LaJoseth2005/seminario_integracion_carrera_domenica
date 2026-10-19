print("Incluir Datos con Input")

nombre = input("¿Cuál es tu nombre? ")
print("¡Hola " + nombre + "!")

print("Bienvenido a Springfield")
print("Hasta luego " + nombre)

cantidad = int(input("¿Cuántas rosquillas hay? "))
total = cantidad + 2
print("Rosquillas totales: ", total) 

#COnversiones
print(" Conversiones ")
print( "=== TIENDA DE APU ===")

nombre_cliente = input("Nombre del cliente: ")
precio = float(input("Precio de Rosquillas: "))
cantidad = int(input("Cantidad: "))

total = cantidad * precio
print("Total a pagar: ", total)
print("Total a pagar (round): ", round(total,2))
print(f"Total a pagar (f): ${total: .2f}")