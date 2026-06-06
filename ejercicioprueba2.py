import os, time

cant_cupos = 75
cant_maxima =75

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
        time.sleep(2)
        break
    elif opc == "2":
        os.system("cls")
        try:
            cant_soli = int(input("Ingrese la cantidad de cupos que quiere: "))
            if cant_soli <= cant_cupos:
                cant_cupos -=cant_soli
                break
            else:
                print("Error! La cantidad no puede super el limete de cupos!")
                time.sleep(3)
        except:
            print("Error! La cantidad no puede ser negativa! ")
            time.sleep(3)
    elif opc == "3":
        os.system("cls")
        try:
            canc_reser = int(input("Ingrese la cantidad de reservas que quiere cancelar: "))
            if canc_reser < cant_cupos:
                cant_cupos +=canc_reser
                break
            elif canc_reser > cant_maxima:
                print("Error! la cantidad a cancelar no puede ser mayor al maximo cupo del gimnasio(75)!")
                break
        except:
            print("Error! la cantidad a cancelar no puede ser mayor al maximo cupo del gimnasio(75)!")
            time.sleep(3)
    elif opc == "4":
        os.system("cls")
        print("HISTORIAL DE RESERVA")
        try:
            if cant_soli == 0:
                print("Error! no tiene ningun cupo solicitado vuelva a la 2 opción")
                time.sleep(3)
                break
            else:
                print(f"La cantidad de reservas que tines es de {cant_soli}")
                break
        except:
            print("Error! no tiene ningun cupo solicitado vuelva a la 2 opción")
            time.sleep(3)
            break
    elif opc == "5":
        os.system("cls")
        print("Gracias por utilizar nuestro software, hasta la próxima")
        exit()
    else:
        print("Error! debe ingresar una de las opciónes del menú")
        time.sleep(3)
        break
