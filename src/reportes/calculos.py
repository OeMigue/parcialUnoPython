def calcular_promedio(lista):
    if len(lista) == 0:
        return 0
    return sum(lista) / len(lista)


def clasificar_material(promedio):
    if promedio < 8:
        return "Bajo"
    elif promedio <= 15:
        return "Estable"
    else:
        return "Alto"


def clasificar_global(promedio_global):
    if promedio_global < 10:
        return "Alerta"
    elif promedio_global < 15:
        return "Operación normal"
    else:
        return "Jornada sobresaliente"


def obtener_mensaje_clasificacion(clasificacion, es_global=False):
    mensajes = {
        "Bajo": "hay que mejorar cultura/flujo",
        "Estable": "rendimiento aceptable",
        "Alto": "excelente... o están reciclando hasta la paciencia",
        "Alerta": "se requiere atención urgente",
        "Operación normal": "dentro de los parámetros esperados",
        "Jornada sobresaliente": "desempeño excepcional"
    }
    return mensajes.get(clasificacion, "")
