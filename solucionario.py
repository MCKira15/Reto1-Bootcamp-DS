import os
import time 

# Configuración inicial
TIPO_DECAMBIO = 3

while True:
    # Corrección: cls debe ir entre comillas para que Windows lo entienda
    os.system("cls") 
    
    print("""
            =============================================
                        CONVERTIDOR DE MONEDAS
            =============================================
                    [1] CONVERTIR SOLES A DOLARES
                    [2] CONVERTIR DOLARES A SOLES
                    [3] SALIR
            =============================================
        """)
    
    opcion = int(input("Ingrese una opción: "))

    if opcion == 3:
        print("GRACIAS, HASTA LUEGO!!!")
        break # Detiene el bucle inmediatamente

    if opcion == 1:
        print("\n>>> CONVERTIR DE SOLES A DOLARES")
        moneda_origen = "SOLES"
        moneda_destino = "DOLARES"
        monto_origen = float(input(f"Ingrese el monto en {moneda_origen}: "))
        monto_destino = monto_origen / TIPO_DECAMBIO
        
    elif opcion == 2:
        print("\n>>> CONVERTIR DE DOLARES A SOLES")
        moneda_origen = "DOLARES"
        moneda_destino = "SOLES"
        monto_origen = float(input(f"Ingrese el monto en {moneda_origen}: "))
        monto_destino = monto_origen * TIPO_DECAMBIO
        
    else:
        print("OPCIÓN NO VALIDA")
        time.sleep(2)
        continue # Regresa al inicio del menú

    # Mostrar datos de salida DENTRO del bucle para que el usuario los vea
    print(f"\nRESULTADO: {monto_origen} {moneda_origen} SON {monto_destino:.2f} {moneda_destino}")
    
    # Pausa para que el usuario pueda leer el resultado antes de limpiar pantalla
    print("\nRegresando al menú en 3 segundos...")
    time.sleep(3)