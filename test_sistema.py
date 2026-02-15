from src.usuarios.gestion_usuarios import obtener_usuarios
from src.recolecciones.registro import generar_mediciones_aleatorias
from src.reportes.generador import generar_reporte_completo
from src.reportes.calculos import calcular_promedio, clasificar_material, clasificar_global


def prueba_sistema():
    print("="*60)
    print("PRUEBA DEL SISTEMA - MEDELLÍN RECICLA")
    print("="*60)
    
    usuarios = obtener_usuarios()
    print(f"\n1. Usuarios registrados: {len(usuarios)}")
    for user in usuarios:
        print(f"   - {user['nombre']} ({user['empresa']})")
    
    usuario_test = usuarios[0]
    print(f"\n2. Usuario de prueba: {usuario_test['nombre']}")
    
    recolecciones = {"PET": [], "CARTON": [], "VIDRIO": [], "METAL": []}
    
    print("\n3. Generando mediciones automáticas...")
    for material in recolecciones.keys():
        mediciones = generar_mediciones_aleatorias(20)
        recolecciones[material] = mediciones
        promedio = calcular_promedio(mediciones)
        print(f"   {material}: {len(mediciones)} mediciones, promedio {promedio:.2f} kg")
    
    print("\n4. Calculando promedios y clasificaciones...")
    promedios = {}
    for material, mediciones in recolecciones.items():
        promedio = calcular_promedio(mediciones)
        promedios[material] = promedio
        clasificacion = clasificar_material(promedio)
        print(f"   {material}: {clasificacion}")
    
    promedio_global = sum(promedios.values()) / len(promedios)
    clasificacion_global = clasificar_global(promedio_global)
    print(f"\n5. Promedio global: {promedio_global:.2f} kg")
    print(f"   Clasificación global: {clasificacion_global}")
    
    print("\n6. Generando reporte completo...\n")
    generar_reporte_completo(recolecciones, usuario_test)
    
    print("\n" + "="*60)
    print("PRUEBA COMPLETADA EXITOSAMENTE")
    print("="*60)


if __name__ == "__main__":
    prueba_sistema()
