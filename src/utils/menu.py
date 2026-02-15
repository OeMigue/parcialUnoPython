import os


def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')


def mostrar_menu_principal():
    print("\n" + "="*50)
    print("MENÚ PRINCIPAL")
    print("="*50)
    print("1. Registrar mediciones del día")
    print("2. Generar reporte de reciclaje")
    print("3. Salir")
    print("="*50)
    
    opcion = input("\nSeleccione una opción: ").strip()
    return opcion
