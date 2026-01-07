# --- Programa de Ahorro para la Laptop ---

print("Bienvenido a tu control de ahorros para la laptop.")

total_ahorrado = 0  # <--- Esta es la variable clave, empieza en cero.
precio_meta = 200   # <--- Precio estimado de la laptop usada en USD.

opcion = ""

while opcion != "3":
    print("\n--- MENÚ DE AHORROS ---")
    print(f"Total ahorrado: ${total_ahorrado} USD")
    print(f"Te faltan: ${precio_meta - total_ahorrado} USD")
    print("------------------------")
    print("1. Registrar un ingreso")
    print("2. Registrar un gasto (¡evítalos!)")
    print("3. Salir")
    
    opcion = input("Elige una opción: ")
    
    if opcion == "1":
        ingreso = float(input("¿Cuánto ingresaste hoy? $")) # Usamos 'float' para decimales
        total_ahorrado = total_ahorrado + ingreso
        print(f"¡Genial! Has añadido ${ingreso}.")
    elif opcion == "2":
        gasto = float(input("¿Cuánto gastaste hoy? $"))
        total_ahorrado = total_ahorrado - gasto
        print(f"Uy. Has gastado ${gasto}.")
    elif opcion == "3":
        print("Guardando progreso y saliendo...")
    else:
        print("Opción no válida.")

print("¡Hasta pronto! Vuelve mañana para seguir ahorrando.")

