print("\n--- Ciclo for: días de alquiler ---")
for dia in range (1,6):
    print("Dia de alquiler", dia)

print("\n--- Ciclo for: tabla de tarifas ---")
for tabla in range (1,11):
    print("Tarifa del dia", tabla)

print("\n--- Ciclo for: costo por días a $35 ---")
for numero in range(1,11):
    print("Costo", 35, "*", numero, "=", 35 * numero)

print("\n--- Ciclo for sobre una lista de diccionarios: flota ---")

flota= [
    {"id": 1, "modelo": "Toyota Yaris", "categoria": "Auto", "estado": "Disponible"},
    {"id": 2, "modelo": "Yamaha MT-07", "categoria": "Moto", "estado": "Disponible"},
    {"id": 3, "modelo": "Chevrolet D-Max", "categoria": "Camioneta", "estado": "Alquilado"}
]

print ("Lista de vehiculos")
for vehiculo in flota:
    print (f"{vehiculo['id']} - modelo : {vehiculo['modelo']}")

print("\n--- Ciclo for sobre una lista: clientes ---")
clientes = ["Domenica", "Ana", "Luis"]
for cliente in clientes:
    print ("Cliente actual: ", cliente)

print("\n--- Ciclo for sobre un diccionario: kilometraje ---")
kilometraje_flota = {
    "Toyota Yaris": 9500,
    "Kia Rio": 6000,
    "Hyundai H1": 6000,
    "Yamaha MT-07": 4500
}

for modelo, km in kilometraje_flota.items():
    if km >= 9000:
        print(modelo, " necesita mantenimiento")
    else: 
        print(modelo, " esta en buen estado")


print("\n--- Ciclos anidados: revisión de la flota ---")
modelos = ["Toyota Yaris", "Kia Rio", "Hyundai H1", "Yamaha MT-07", "Chevrolet D-Max"]
for modelo in modelos:
    print ("Revision de: ", modelo)
    for punto in range (1,4):
        print ("Punto de revision: ", punto)

print ("\n--- Break y Continue ---")
for modelo in modelos:
    if (modelo == "Yamaha MT-07"):
        break
    if (modelo == "Kia Rio"):
        continue
    print ("Vehiculo", modelo)
