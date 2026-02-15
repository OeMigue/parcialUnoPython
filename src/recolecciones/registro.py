import random


def generar_mediciones_aleatorias(cantidad):
    mediciones = []
    for _ in range(cantidad):
        medicion = round(random.uniform(5, 20), 2)
        mediciones.append(medicion)
    return mediciones


def ingresar_mediciones_manual(cantidad):
    mediciones = []
    for i in range(cantidad):
        while True:
            try:
                medicion = float(input(f"  Medición {i+1}/{cantidad} (kg): "))
                if medicion >= 0:
                    mediciones.append(medicion)
                    break
                else:
                    print("  El valor debe ser positivo.")
            except ValueError:
                print("  Ingrese un número válido.")
    return mediciones


def registrar_mediciones(recolecciones, usuario):
    print("\n" + "="*50)
    print("REGISTRO DE RECOLECCIONES DEL DÍA")
    print("="*50)
    print(f"Empresa: {usuario['empresa']}")
    print(f"Gestor: {usuario['nombre']}\n")
    
    materiales = ["PET", "CARTON", "VIDRIO", "METAL"]
    mediciones_por_material = 20
    
    for material in materiales:
        print(f"\n--- Material: {material} ---")
        print(f"Se deben registrar {mediciones_por_material} mediciones.")
        
        opcion = input("¿Desea ingresar manualmente (m) o generar automáticamente (a)? [m/a]: ").strip().lower()
        
        if opcion == "m":
            mediciones = ingresar_mediciones_manual(mediciones_por_material)
        else:
            mediciones = generar_mediciones_aleatorias(mediciones_por_material)
            print(f"  {mediciones_por_material} mediciones generadas automáticamente.")
        
        recolecciones[material].extend(mediciones)
    
    print("\n¡Todas las mediciones han sido registradas exitosamente!")
    input("\nPresione Enter para continuar...")
