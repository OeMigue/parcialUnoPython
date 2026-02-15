from src.usuarios.gestion_usuarios import buscar_usuario


def login(usuarios):
    intentos = 0
    max_intentos = 3
    
    while intentos < max_intentos:
        print(f"\n--- Login (Intento {intentos + 1}/{max_intentos}) ---")
        correo = input("Correo: ").strip()
        password = input("Contraseña: ").strip()
        
        usuario = buscar_usuario(usuarios, correo)
        
        if usuario and usuario["password"] == password:
            print(f"\n¡Login exitoso! Bienvenido/a {usuario['nombre']}")
            return usuario
        else:
            intentos += 1
            if intentos < max_intentos:
                print("Credenciales incorrectas. Intente nuevamente.")
            else:
                print("Máximo de intentos alcanzado.")
    
    return None
