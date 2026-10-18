print("\n--- Incluir Datos con Input ---")

nombre = input("¿Cuál es tu nombre? ")
print("¡Hola " + nombre + "!")

print("Bienvenido a Kiku's Motors")
print("Hasta luego " + nombre)

print("\n--- Flota de la sucursal ---")

cantidad = int(input("¿Cuántos vehículos hay disponibles? "))
total = cantidad + 2
print("Vehículos totales con las nuevas unidades: ", total) 

print("\n--- Conversiones: cotizacion del alquiler ---")
print( "=== KIKU'S MOTORS ===")

nombre_cliente = input("Nombre del cliente: ")
precio = float(input("Tarifa por día del vehículo: "))
cantidad = int(input("Días de alquiler: "))

total = cantidad * precio
print("Total a pagar: ", total)
print("Total a pagar (round): ", round(total,2))
print(f"Total a pagar (f): ${total:.2f}")