print("\n--- POO: herencia de vehículos ---")

class Vehiculo:
    modelo: str
    categoria: str

    def __init__(self, modelo: str, categoria: str):
        self.modelo = modelo
        self.categoria = categoria

    def mostrar_info(self):
        print("Modelo ", self.modelo)
        print("Categoria ", self.categoria)

class Moto(Vehiculo):
    def __init__(self, modelo: str, categoria: str):
        super().__init__(modelo, categoria)

    def muestra_modelo(self):
        print("Modelo: ", self.modelo)

class Camioneta(Vehiculo):
    def __init__(self, modelo: str, categoria: str):
        super().__init__(modelo, categoria)

    def activar_traccion_4x4(self):
        print(self.modelo, "activa la traccion 4x4")

print("\n--- Usando la clase hija Moto ---")

mt07 = Moto("Yamaha MT-07", "Moto")
cb190 = Moto("Honda CB190", "Moto")
mt07.mostrar_info()
cb190.mostrar_info()
mt07.muestra_modelo()
cb190.muestra_modelo()

print("\n--- Usando la clase hija Camioneta ---")

dmax = Camioneta("Chevrolet D-Max", "Camioneta")
dmax.mostrar_info()
dmax.activar_traccion_4x4()
