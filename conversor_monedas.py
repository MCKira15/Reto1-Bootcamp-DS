selec = 1
while(selec != 3):
    
    
    print("=============================================")
    print("CONVERTIDOR DE MONEDAS")
    print("=============================================")
    print(" [1] CONVERTIR SOLES A DOLARES\n [2] CONVERTIR DOLARES A SOLES\n [3] SALIR")
    print("=============================================")
    selec = int(input("Seleccione una opción: "))
    tipo_cambio = 3
    
    if selec == 1:
        print(f'Ha seleccionado la opción 1, ingrese la cantidad en soles')
        sol = int(input())
        conv = sol / tipo_cambio
        print(f'El valor de S/.{sol} a dolar/es es: ${conv}')
    
    elif selec == 2:
        print(f'Ha seleccionado la opción 2, ingrese la cantidad en dolares')
        dolar = int(input()) 
        conv = tipo_cambio * dolar
        print(f'El valor de ${dolar} a sol/es es: S/.{conv}')
    
    elif selec == 3:
        print("Hasta luego")
        break
    
    else:
        print("Opción no valida, por favor seleccione un número válido")
        