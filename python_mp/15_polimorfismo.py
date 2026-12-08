print("\n--- Polimorfismo: clase base Vehiculo ---")

class Vehiculo:
    modelo: str
    categoria: str

    def __init__(self, modelo:str, categoria:str):
        self.modelo = modelo
        self.categoria = categoria

    def mostrar_info(self):
        print("Modelo: ", self.modelo)
        print("Categoria: ", self.categoria)

print("\n--- Clase hija que sobrescribe mostrar_info ---")

class VehiculoDeportivo(Vehiculo):
    def __init__(self, modelo:str, categoria:str):
        super().__init__(modelo, categoria)

    def mostrar_info(self):
        print("El modelo deportivo : ", self.modelo, "Categoria: ", self.categoria)

print("\n--- Usando la clase hija ---")

mt07 = VehiculoDeportivo("Yamaha MT-07", "Moto")
ninja = VehiculoDeportivo("Kawasaki Ninja 400", "Moto")
mt07.mostrar_info()
ninja.mostrar_info()

print("\n--- Mismo método, distinto comportamiento según el objeto ---")

yaris = Vehiculo("Toyota Yaris", "Auto")
flota = [yaris, mt07, ninja]
for vehiculo in flota:
    vehiculo.mostrar_info()