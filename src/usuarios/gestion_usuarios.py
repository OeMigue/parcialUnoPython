def obtener_usuarios():
    usuarios = [
        {
            "nombre": "Carlos Mendoza",
            "correo": "carlos.mendoza@bancolombia.com",
            "password": "banco123",
            "empresa": "Bancolombia",
            "rol": "Gestor Ambiental"
        },
        {
            "nombre": "Ana Rojas",
            "correo": "ana.rojas@epm.com.co",
            "password": "epm456",
            "empresa": "EPM",
            "rol": "Coordinadora Sostenibilidad"
        },
        {
            "nombre": "Luis Torres",
            "correo": "luis.torres@nutresa.com",
            "password": "nutresa789",
            "empresa": "Grupo Nutresa",
            "rol": "Gestor Ambiental"
        },
        {
            "nombre": "María Pérez",
            "correo": "maria.perez@postobon.com",
            "password": "posto321",
            "empresa": "Postobón",
            "rol": "Analista Ambiental"
        },
        {
            "nombre": "Jorge Gutiérrez",
            "correo": "jorge.gutierrez@bancolombia.com",
            "password": "jorge654",
            "empresa": "Bancolombia",
            "rol": "Gestor Ambiental"
        }
    ]
    return usuarios


def buscar_usuario(usuarios, correo):
    for usuario in usuarios:
        if usuario["correo"] == correo:
            return usuario
    return None
