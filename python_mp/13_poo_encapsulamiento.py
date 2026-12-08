print("\n--- POO: encapsulamiento del kilometraje ---")

class Vehiculo:
    modelo: str
    __kilometraje: int

    def __init__(self, modelo:str, kilometraje:int):
        self.modelo = modelo
        self.__kilometraje = kilometraje

    def mostrar_info(self):
        print("Modelo ", self.modelo)
        print("Kilometraje ", self.__kilometraje)

yaris = Vehiculo("Toyota Yaris", 9000)
moto = Vehiculo("Yamaha MT-07", 6000)
dmax = Vehiculo("Chevrolet D-Max", 10000)
h1 = Vehiculo("Hyundai H1", 5000)

print("\n--- Mostrando la información de cada vehículo ---")

yaris.mostrar_info()
moto.mostrar_info()
dmax.mostrar_info()
h1.mostrar_info()

print("\n--- Intentando acceder directamente al atributo privado ---")

try:
    print(yaris.__kilometraje)
except AttributeError:
    print("No se puede acceder: el kilometraje es privado")
