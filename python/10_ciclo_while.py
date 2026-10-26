poder = 2000
while poder < 10000:
    print ( "Vegeta esta entrenando")
    poder +=2000

print ("Vegeta alcanzo su objetivo")

while poder > 0:
    print ("Majin Buu tiene ", poder, " de poder")
    poder -= 500

print ("Majin buu quedo sin enegia")

print ("Continue y Break")
dia = 0
while dia < 0:
    dia += 1
    if dia == 4:
        print("Dia 4: Gohan estudia")
        continue
    print ("Dia ", dia, " Gohan entrena")
    if dia == 8:
        print ("Fin del sistema")
        break


#Ejercicio
for sector in range(1, 11):
    if sector == 3:
        print(f"Sector {sector}: Trunks omite este sector porque detecta una zona destruida")
        continue
    print(f"Sector {sector}: Trunks realiza la exploración normalmente")

    if sector == 7:
        print(f"Sector {sector}: Se encuentran los androides 17 y 18")
        break
print("Fin del programa")
