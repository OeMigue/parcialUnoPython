from src.usuarios.autenticacion import login
from src.usuarios.gestion_usuarios import obtener_usuarios
from src.recolecciones.registro import registrar_mediciones
from src.reportes.generador import generar_reporte_completo
from src.utils.menu import mostrar_menu_principal, limpiar_pantalla


def main():
    usuarios = obtener_usuarios()
    
    print("="*50)
    print("SISTEMA DE RECICLAJE - MEDELLÍN RECICLA")
    print("="*50)
    
    usuario_autenticado = login(usuarios)
    
    if usuario_autenticado is None:
        print("\nAcceso denegado. Hasta pronto.")
        return
    
    limpiar_pantalla()
    print(f"\nBienvenido/a, {usuario_autenticado['nombre']} ({usuario_autenticado['empresa']})")
    
    recolecciones = {"PET": [], "CARTON": [], "VIDRIO": [], "METAL": []}
    
    while True:
        opcion = mostrar_menu_principal()
        
        if opcion == "1":
            limpiar_pantalla()
            registrar_mediciones(recolecciones, usuario_autenticado)
        
        elif opcion == "2":
            limpiar_pantalla()
            generar_reporte_completo(recolecciones, usuario_autenticado)
        
        elif opcion == "3":
            print("\nGracias por usar el sistema. ¡Hasta pronto!")
            break
        
        else:
            print("\nOpción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()
