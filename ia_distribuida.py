# ==========================================
# PROYECTO: INTELIGENCIA ARTIFICIAL DISTRIBUIDA
# Autor: Cristian Riascos
# ==========================================

print("\n====================================")
print(" SIMULACIÓN DE IA DISTRIBUIDA")
print("====================================\n")

# Datos de ventas a analizar
ventas = [120, 80, 150, 200, 90, 110, 170, 130, 160]

print("Ventas registradas:")
print(ventas)

# División de trabajo entre agentes
agente1 = ventas[0:3]
agente2 = ventas[3:6]
agente3 = ventas[6:9]

print("\n--- DISTRIBUCIÓN DE TAREAS ---")
print("Agente 1 recibe:", agente1)
print("Agente 2 recibe:", agente2)
print("Agente 3 recibe:", agente3)

# Procesamiento Agente 1
print("\n[AGENTE 1 TRABAJANDO]")
total1 = 0
for venta in agente1:
    print("Procesando venta:", venta)
    total1 += venta

print("Total Agente 1 =", total1)

# Procesamiento Agente 2
print("\n[AGENTE 2 TRABAJANDO]")
total2 = 0
for venta in agente2:
    print("Procesando venta:", venta)
    total2 += venta

print("Total Agente 2 =", total2)

# Procesamiento Agente 3
print("\n[AGENTE 3 TRABAJANDO]")
total3 = 0
for venta in agente3:
    print("Procesando venta:", venta)
    total3 += venta

print("Total Agente 3 =", total3)

# Coordinador recibe resultados
print("\n--- COORDINADOR RECIBIENDO RESULTADOS ---")

total_general = total1 + total2 + total3

print("\nRESULTADOS FINALES")
print("--------------------")
print("Resultado Agente 1:", total1)
print("Resultado Agente 2:", total2)
print("Resultado Agente 3:", total3)
print("--------------------")
print("TOTAL GENERAL:", total_general)

print("\nProceso completado correctamente.")