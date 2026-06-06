import os, time

cant_cupos = 75
cant_maxima = 75
historial_reservas = []  # LISTA para guardar el historial de reservas

while True:
    os.system("cls")
    print("¡Bienvenido al sistema de gestión de cupos del Gimnasio Titan!\n")
    print("""*** MENU PRINCIPAL ***
    1.- Cupos disponibles.
    2.- Realizar reserva.
    3.- Cancelar reserva.
    4.- Historial de reservas.
    5.- Salir""")
    opc = input("Ingrese la opción que quiere ver: ")

    
    if opc == "1":
        os.system("cls")
        print("CUPOS DISPONIBLES")
        print(f"La cantidad de cupos es de {cant_cupos}\n")
        input("Presione Enter para continuar...")
        
    elif opc == "2":
        os.system("cls")
        try:
            cant_soli = int(input("Ingrese la cantidad de cupos que quiere: "))
            if cant_soli <= cant_cupos and cant_soli > 0:
                cant_cupos -= cant_soli
                # Agregar reserva al HISTORIAL (lista)
                historial_reservas.append({
                    "tipo": "RESERVA",
                    "cantidad": cant_soli,
                    "fecha": time.strftime("%d/%m/%Y %H:%M:%S")
                })
                print(f"✓ ¡Reserva exitosa! Reservaste {cant_soli} cupos")
                time.sleep(2)
            elif cant_soli <= 0:
                print("Error! La cantidad debe ser mayor a 0")
                time.sleep(2)
            else:
                print("Error! La cantidad no puede superar el límite de cupos!")
                time.sleep(2)
        except ValueError:
            print("Error! Debe ingresar un número válido")
            time.sleep(2)
            
    elif opc == "3":
        os.system("cls")
        try:
            canc_reser = int(input("Ingrese la cantidad de reservas que quiere cancelar: "))
            if canc_reser > 0 and canc_reser <= (cant_maxima - cant_cupos):
                cant_cupos += canc_reser
                # Agregar cancelación al HISTORIAL (lista)
                historial_reservas.append({
                    "tipo": "CANCELACIÓN",
                    "cantidad": canc_reser,
                    "fecha": time.strftime("%d/%m/%Y %H:%M:%S")
                })
                print(f"✓ Cancelaste {canc_reser} cupos exitosamente")
                time.sleep(2)
            elif canc_reser <= 0:
                print("Error! La cantidad debe ser mayor a 0")
                time.sleep(2)
            elif canc_reser > (cant_maxima - cant_cupos):
                print(f"Error! Solo puedes cancelar hasta {cant_maxima - cant_cupos} cupos")
                time.sleep(2)
        except ValueError:
            print("Error! Debe ingresar un número válido")
            time.sleep(2)
            
    elif opc == "4":
        os.system("cls")
        print("=== HISTORIAL DE RESERVAS ===\n")
        
        if len(historial_reservas) == 0:  # Verificar si la lista está vacía
            print("No hay reservas registradas aún")
            print("Por favor, realice una reserva en la opción 2")
        else:
            print(f"Total de movimientos: {len(historial_reservas)}\n")
            # Mostrar todos los elementos de la lista
            for i, registro in enumerate(historial_reservas, 1):
                print(f"{i}. [{registro['tipo']}] - {registro['cantidad']} cupos - Fecha: {registro['fecha']}")
            
            # Mostrar estadísticas
            total_reservas = sum(r['cantidad'] for r in historial_reservas if r['tipo'] == "RESERVA")
            total_cancelaciones = sum(r['cantidad'] for r in historial_reservas if r['tipo'] == "CANCELACIÓN")
            print(f"\n📊 Estadísticas:")
            print(f"   Total reservados: {total_reservas} cupos")
            print(f"   Total cancelados: {total_cancelaciones} cupos")
            print(f"   Cupos actuales: {cant_cupos}")
        
        input("\nPresione Enter para continuar...")
        
    elif opc == "5":
        os.system("cls")
        print("Gracias por utilizar nuestro software, hasta la próxima")
        print(f"Resumen final: {len(historial_reservas)} movimientos registrados")
        time.sleep(2)
        break  # Usar break en lugar de exit()
        
    else:
        print("Error! Debe ingresar una de las opciones del menú")
        time.sleep(2)