print("\n--- Funciones ---")
print("Autor: Domenica Carrera")

print("\n--- Función sin parámetros: entrega del vehículo ---")

def entregar_vehiculo():
    print("El asesor revisa el vehiculo")
    print("¡Vehiculo entregado!")

entregar_vehiculo()

print("\n--- Función con parámetros: alquilar ---")

def alquilar(cliente):
    print(cliente, "realiza un alquiler")

alquilar("Domenica")
alquilar("Pedro")
alquilar("Ana")

print("\n--- Función con retorno: costo del alquiler ---")

def calcular_costo(tarifa_dia, dias):
    total = tarifa_dia * dias
    return total

resultado = calcular_costo(35,3)
print ("El costo del alquiler de Domenica Carrera es: ", resultado)

resultado = calcular_costo(35,30)
print ("El costo del plan mensual es: ", resultado)

print("\n--- Función con condicional: cliente VIP ---")

def verificar_cliente_vip(nombre, puntos):
    if puntos >= 900:
        print (f"{nombre} es cliente VIP de Kiku's Motors")
    else:
        print (f"{nombre} Necesita acumular mas puntos")

verificar_cliente_vip("Domenica Carrera", 500)
verificar_cliente_vip("Luis", 1500)

print("\n--- Funciones con tipado ---")

modelo: str = "Toyota Yaris"
anio: int = 2023
tarifa_hora: float = 4.5
disponible: bool = True

def calcular_recargo(tarifa: float, dias: int) -> float:
    return tarifa * dias

recargo: float = calcular_recargo(15.5, 2)
print ("Recargo calculado ", recargo)
