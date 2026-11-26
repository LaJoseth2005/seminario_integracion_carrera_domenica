print("\n--- POO: clase Vehiculo ---")

class Vehiculo:
    modelo: str
    categoria: str

    def __init__(self, modelo:str, categoria:str):
        self.modelo = modelo
        self.categoria = categoria

    def mostrar_info(self):
        print("Modelo ", self.modelo)
        print("Categoria ", self.categoria)

yaris = Vehiculo("Toyota Yaris", "Auto")
moto = Vehiculo("Yamaha MT-07", "Moto")
dmax = Vehiculo("Chevrolet D-Max", "Camioneta")
h1 = Vehiculo("Hyundai H1", "Van")

print("\n--- Mostrando la información de cada vehículo ---")

yaris.mostrar_info()
moto.mostrar_info()
dmax.mostrar_info()
h1.mostrar_info()
