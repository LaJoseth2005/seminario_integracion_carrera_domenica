from abc import ABC, abstractmethod

print("\n--- Clase abstracta: entrega de vehículos ---")

class Vehiculo(ABC):
    @abstractmethod
    def entregar(self):
        pass

class ToyotaYaris(Vehiculo):
    def entregar(self):
        return "Toyota Yaris entregado con el tanque lleno"

class YamahaMT07(Vehiculo):
    def entregar(self):
        return "Yamaha MT-07 entregada con casco y candado"

print("\n--- Usando las clases hijas ---")

yaris = ToyotaYaris()
print(yaris.entregar())

moto = YamahaMT07()
print(moto.entregar())

print("\n--- Intentando instanciar la clase abstracta ---")

try:
    vehiculo = Vehiculo()
except TypeError:
    print("No se puede crear un objeto de una clase abstracta")
