from src.reportes.calculos import calcular_promedio, clasificar_material, clasificar_global, obtener_mensaje_clasificacion


def generar_reporte_completo(recolecciones, usuario):
    print("\n" + "="*60)
    print("REPORTE DE RECICLAJE - MEDELLÍN RECICLA")
    print("="*60)
    print(f"Empresa: {usuario['empresa']}")
    print(f"Gestor: {usuario['nombre']}")
    print(f"Rol: {usuario['rol']}")
    print("="*60)
    
    total_mediciones = sum(len(mediciones) for mediciones in recolecciones.values())
    
    if total_mediciones == 0:
        print("\nNo hay mediciones registradas todavía.")
        print("Por favor, registre las mediciones primero (Opción 1).")
        input("\nPresione Enter para continuar...")
        return
    
    print("\n--- RESUMEN POR MATERIAL ---\n")
    
    promedios_materiales = {}
    
    for material, mediciones in recolecciones.items():
        if len(mediciones) > 0:
            promedio = calcular_promedio(mediciones)
            promedios_materiales[material] = promedio
            clasificacion = clasificar_material(promedio)
            mensaje = obtener_mensaje_clasificacion(clasificacion)
            
            print(f"{material}:")
            print(f"  Mediciones registradas: {len(mediciones)}")
            print(f"  Promedio: {promedio:.2f} kg")
            print(f"  Clasificación: {clasificacion} ({mensaje})")
            print()
    
    if promedios_materiales:
        promedio_global = sum(promedios_materiales.values()) / len(promedios_materiales)
        clasificacion_global = clasificar_global(promedio_global)
        mensaje_global = obtener_mensaje_clasificacion(clasificacion_global)
        
        print("="*60)
        print("--- EVALUACIÓN GLOBAL ---\n")
        print(f"Promedio Global: {promedio_global:.2f} kg")
        print(f"Clasificación: {clasificacion_global}")
        print(f"Observación: {mensaje_global}")
        print("="*60)
    
    input("\nPresione Enter para continuar...")
