#Operadores Aritmeticos
print("\n--- Operadores ---")

print("Operadores Aritmeticos")

print("+ Suma (dias totales): ", 5, "+", 3, "=", 5+3)
print("- Resta (dias restantes): ", 5, "-", 3, "=", 5-3)
print("* Multiplicacion (costo): ", 5, "*", 3, "=", 5*3)
print("/ Division (costo por dia): ", 15, "/", 3, "=", 15/3)
print("// Division entera (semanas completas): ", 10, "//", 3, "=", 10//3)
print("% Residuo (dias sobrantes): ", 10, "%", 3, "=", 10%3)
print("** Potencia: ", 2, "**", 3, "=", 2**3)

print("\n--- Tabla de costos: tarifa de $35 por dia ---")
print (35, "*", 1, "=", 35*1)
print (35, "*", 2, "=", 35*2)
print (35, "*", 3, "=", 35*3)
print (35, "*", 4, "=", 35*4)
print (35, "*", 5, "=", 35*5)
print (35, "*", 6, "=", 35*6)
print (35, "*", 7, "=", 35*7)
print (35, "*", 8, "=", 35*8)
print (35, "*", 9, "=", 35*9)
print (35, "*", 10, "=", 35*10)

print("\n--- OPERADORES DE COMPARACION ---")
print("== Igual a :", 5, "==", 5, 5==5)
print("== Igual a :", 5, "==", 4, 5==4)

print("!= Diferente de :", 5, "!=", 4, 5!=4)
print("!= Diferente de :", 5, "!=", 5, 5!=5)

print("> Mayor que: ", 10, ">", 8, 10>8)
print("> Mayor que: ", 10, ">", 18, 10>18)

print("< Menor que: ", 10, "<", 8, 10<8)
print("< Menor que: ", 10, "<", 18, 10<18)

print(">= Mayor o igual que: ", 10, ">=", 8, 10>=8)
print(">= Mayor o igual que: ", 10, ">=", 18, 10>=18)

print("<= Menor o igual que: ", 10, "<=", 8, 10<=8)
print("<= Menor o igual que: ", 10, "<=", 18, 10<=18)

print("\n--- OPERADORES LOGICOS ---")

print("Operador and : (5==5) and (4>3)", (5==5) and (4>3))
print("Operador and : (5==5) and (4>8)", (5==5) and (4>8))

print("Operador or : (5==5) or (4>8)", (5==5) or (4>8))
print("Operador or : (5==6) or (4>8)", (5==6) or (4>8))

print("Operador not : not (5==6)", not (5==6))
print("Operador not : not (5==5)", not (5==5))

print("\n--- Caso real: puede alquilar el cliente? ---")

tiene_licencia = True
vehiculo_disponible = True

puede_alquilar = tiene_licencia and vehiculo_disponible
print("¿Puede alquilar?", puede_alquilar)

print("\n--- Caso real: descuento para el cliente ---")

es_cliente_vip = True
tiene_deposito = False
acceso_descuento = es_cliente_vip or tiene_deposito
print("¿Descuento aprobado?", acceso_descuento)