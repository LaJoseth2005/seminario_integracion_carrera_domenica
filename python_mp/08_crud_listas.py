print("\n--- CRUD DE LA FLOTA DE KIKU'S MOTORS ---")
flota = [
    {"id": 1, "modelo": "Toyota Yaris", "categoria": "Auto", "estado": "Disponible"},
    {"id": 2, "modelo": "Yamaha MT-07", "categoria": "Moto", "estado": "Disponible"},
    {"id": 3, "modelo": "Chevrolet D-Max", "categoria": "Camioneta", "estado": "Alquilado"}
]

id_publico = 4
def create():
    global id_publico
    print("\n--- Registrar vehículo ---")
    modelo = input("Modelo del vehículo: ")
    categoria = input("Categoría (Auto, Moto, Camioneta): ")
    estado = input("Estado (Disponible, Alquilado, Mantenimiento): ")
    nuevo_vehiculo = {
        "id": id_publico,
        "modelo": modelo,
        "categoria": categoria,
        "estado": estado
    }
    flota.append(nuevo_vehiculo)
    id_publico += 1

def read():
    print("\n--- Lista de vehículos ---")
    for vehiculo in flota:
        print(f"{vehiculo['id']} - modelo : {vehiculo['modelo']}")

def update():
    print("\n--- Actualizar vehículo ---")
    id_update = int(input("Id a modificar: "))
    for vehiculo in flota:
        if (vehiculo["id"] == id_update):
            vehiculo["modelo"] = input("Nuevo modelo: ")
            vehiculo["categoria"] = input("Nueva categoría: ")
            vehiculo["estado"] = input("Nuevo estado: ")
            print("actualizado")

def delete():
    print("\n--- Dar de baja un vehículo ---")
    id_update = int(input("Id a borrar: "))
    for vehiculo in flota:
        if (vehiculo["id"] == id_update):
            flota.remove(vehiculo)
            print("vehículo eliminado")

def menu():
    while True:
        print("\n--- Menú de la flota ---")
        print("1. Crear")
        print("2. Leer")
        print("3. Modificar")
        print("4. Eliminar")
        print("5. Salir")
        option=input("Seleccione 1 al 5: ")
        if option=="1":
            create()
        elif option=="2":
            read()
        elif option=="3":
            update()
        elif option=="4":
            delete()
        elif option=="5":
            print("Cerrando sistema")
            break
        else:
            print("Ingrese una opcion valida")

menu()
