# Sistema de Reciclaje - Medellín Recicla

Sistema de control de reciclaje para empresas del Valle de Aburrá desarrollado en Python.

## Descripción

La alianza "Medellín Recicla" coordina la recolección interna de residuos en 4 empresas principales: Bancolombia, EPM, Grupo Nutresa y Postobón. Este sistema permite registrar, gestionar y generar reportes sobre las recolecciones diarias de materiales reciclables.

## Materiales Gestionados

- **PET** (Plástico)
- **Cartón**
- **Vidrio**
- **Metal**

## Características

- Autenticación de usuarios con máximo 3 intentos
- Registro de 20 mediciones por material (80 mediciones totales)
- Opción de ingreso manual o automático de mediciones
- Cálculo de promedios por material y global
- Clasificación automática del desempeño
- Reportes detallados de reciclaje

## Requisitos

- Python 3.6 o superior
- No requiere librerías externas (solo módulos estándar)

## Estructura del Proyecto

```
medellin_recicla/
│
├── main.py                          # Punto de entrada principal
├── README.md                        # Este archivo
│
└── src/
    ├── usuarios/
    │   ├── gestion_usuarios.py      # Gestión de usuarios
    │   └── autenticacion.py         # Sistema de login
    │
    ├── recolecciones/
    │   └── registro.py              # Registro de mediciones
    │
    ├── reportes/
    │   ├── calculos.py              # Cálculos y clasificaciones
    │   └── generador.py             # Generación de reportes
    │
    └── utils/
        └── menu.py                  # Menú y utilidades
```

## Instalación

1. Clonar o descargar el proyecto
2. Navegar a la carpeta del proyecto:
   ```bash
   cd medellin_recicla
   ```

## Uso

Ejecutar el programa desde la carpeta raíz:

```bash
python main.py
```

## Usuarios Disponibles

El sistema cuenta con 5 gestores ambientales pre-registrados:

| Nombre | Correo | Contraseña | Empresa |
|--------|--------|------------|---------|
| Carlos Mendoza | carlos.mendoza@bancolombia.com | banco123 | Bancolombia |
| Ana Rojas | ana.rojas@epm.com.co | epm456 | EPM |
| Luis Torres | luis.torres@nutresa.com | nutresa789 | Grupo Nutresa |
| María Pérez | maria.perez@postobon.com | posto321 | Postobón |
| Jorge Gutiérrez | jorge.gutierrez@bancolombia.com | jorge654 | Bancolombia |

## Flujo de Trabajo

1. **Login**: Ingresar con correo y contraseña (máximo 3 intentos)
2. **Menú Principal**:
   - Opción 1: Registrar mediciones del día
   - Opción 2: Generar reporte de reciclaje
   - Opción 3: Salir
3. **Registro de Mediciones**:
   - Por cada material se registran 20 mediciones
   - Opción de ingreso manual o automático
4. **Reporte**:
   - Muestra promedios por material
   - Clasificación por material
   - Promedio global
   - Evaluación general

## Criterios de Clasificación

### Por Material (promedio en kg)
- **< 8 kg**: Bajo (hay que mejorar cultura/flujo)
- **8 a 15 kg**: Estable
- **> 15 kg**: Alto (excelente)

### Global (promedio global en kg)
- **< 10 kg**: Alerta
- **10 a 14.99 kg**: Operación normal
- **>= 15 kg**: Jornada sobresaliente

## Ejemplo de Uso

```
1. Ejecutar: python main.py
2. Login con: carlos.mendoza@bancolombia.com / banco123
3. Seleccionar opción 1 (Registrar mediciones)
4. Para cada material, elegir manual (m) o automático (a)
5. Seleccionar opción 2 para ver el reporte
```

## Notas Técnicas

- El sistema valida que las mediciones sean numéricas y positivas
- Los archivos `__init__.py` permiten que Python reconozca las carpetas como paquetes
- Se utiliza `if __name__ == "__main__"` para controlar el flujo de ejecución
- La generación automática usa valores aleatorios entre 5 y 20 kg

## Autor

Proyecto desarrollado para la alianza "Medellín Recicla"
