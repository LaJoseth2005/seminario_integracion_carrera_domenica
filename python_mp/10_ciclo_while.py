print("\n--- Ciclo while: kilometraje del Toyota Yaris ---")
kilometraje = 2000
while kilometraje < 10000:
    print ( "Toyota Yaris esta en ruta")
    kilometraje +=2000

print ("Toyota Yaris alcanzo el limite de kilometraje")

print("\n--- Ciclo while descendente: vida útil de las llantas ---")
while kilometraje > 0:
    print ("Las llantas del Hyundai H1 tienen ", kilometraje, " km de vida util")
    kilometraje -= 500

print ("Las llantas del Hyundai H1 quedaron sin vida util")

print ("\n--- Continue y Break: contrato de alquiler ---")
dia = 0
while dia < 10:
    dia += 1
    if dia == 4:
        print("Dia 4: Toyota Yaris en mantenimiento")
        continue
    print ("Dia ", dia, " Toyota Yaris en alquiler")
    if dia == 8:
        print ("Fin del contrato")
        break


#Ejercicio
print("\n--- Ejercicio: entregas por sectores de Quito ---")
for sector in range(1, 11):
    if sector == 3:
        print(f"Sector {sector}: El repartidor omite este sector porque la vía está cerrada")
        continue
    print(f"Sector {sector}: El repartidor realiza la entrega normalmente")

    if sector == 7:
        print(f"Sector {sector}: Se entrega el último vehículo del día")
        break
print("Fin del programa")
