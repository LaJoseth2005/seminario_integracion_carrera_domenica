"""
Manejo de Cadena de Caracteres
"""

print("\n--- Cadenas de caracteres: clientes de Kiku's Motors ---")

cliente1 = "Ana Paredes"
print (f"Cliente 1: {cliente1}")
print (f"Tipo de datos: {type(cliente1)}")

cliente2 = "Luis Andrade"
print (f"Cliente 2: {cliente2}")
print (f"Tipo de datos: {type(cliente2)}")

#Funciones comunes de las variables String

print ("\n--- Funciones comunes de texto: longitud de las placas ---")

placa_1 = "PBA-1234"
placa_2 = "GAB-901"
longitud_placa_1 = len(placa_1)
longitud_placa_2 = len(placa_2)

print ("Placa 1", placa_1)
print ("Longitud placa 1", longitud_placa_1)

print ("Placa 2", placa_2)
print ("Longitud placa 2", longitud_placa_2)

print ("\n--- Convertir Mayusculas y Minusculas ---")
mensaje = "Kiku's Motors Alquila Vehiculos En Quito"

mensaje_mayusculas = mensaje.upper()
mensaje_minusculas = mensaje.lower()

print("Mensaje Original", mensaje)
print("Mensaje en Mayuscula", mensaje_mayusculas)
print("Mensaje en Minuscula", mensaje_minusculas)

print("\n--- Reemplazo de substring: cambio de sucursal ---")
mensaje = "El vehículo será entregado en Quito"
nuevo_mensaje = mensaje.replace("Quito", "Guayaquil")
print("Mensaje Original", mensaje)
print("Mensaje Reemplazado", nuevo_mensaje)

print("\n--- Dividir texto: sucursales ---")
sucursales = "Quito,Guayaquil,Cuenca"
print("sucursales: ", sucursales)
lista_sucursales = sucursales.split(",")
print(lista_sucursales)
print("Primera sucursal : ", lista_sucursales[0])

print("\n--- Extraer subcadenas ---")
mensaje = "Su vehiculo esta listo para entrega"
sustantivo = mensaje[3:11]
adjetivo = mensaje[17:22]
print("el sustantivo es : ", sustantivo)
print("el adjetivo es : ", adjetivo) 

print("\n--- Comprobaciones útiles ---")
codigo = "PBA1234"
anio = "2026"
nombre = "Kiku's Motors"
identificador = "MOTO1"

print(codigo.isalnum())
print(anio.isdigit())
print(nombre.isalpha())
print(identificador.isalnum())
print(identificador.isdigit())
