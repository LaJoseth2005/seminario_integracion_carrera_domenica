print("\n--- Colecciones de datos ---")
print("Listas")

flota = ["Toyota Yaris", "Yamaha MT-07", "Chevrolet D-Max"]
print("Flota ", flota)
print("tipo: ", type(flota))

print("\n--- Tuplas ---")

ubicacion_parqueadero = (1, 3, 15)  # piso, fila, espacio
print("ubicacion parqueadero: ", ubicacion_parqueadero)
print("tipo: ", type(ubicacion_parqueadero))

print("\n--- Diccionario ---")

vehiculo = {
    "modelo": "Toyota Yaris",
    "tipo": "Auto economico",
    "disponible": True
}

print("vehiculo: ", vehiculo)
print("tipo: ", type(vehiculo))

print("\n--- Conjunto ---")

sucursales = {
    "Quito",
    "Guayaquil",
    "Cuenca"
}

print("sucursales: ", sucursales)
print("tipo: ", type(sucursales))
