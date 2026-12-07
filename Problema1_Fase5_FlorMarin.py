# Problema 1: Evaluación del Nivel de Compromiso en Sesiones de Clientes
# Curso: Fundamentos de Programación (213022) - Fase 5 (Evaluación Final POA)
# Estudiante: Flor María Marín Montoya
# Grupo: 213022_205 | CEAD Medellín - Zona Occidente

# Matriz inicial de sesiones: [ID del Cliente, Duración (segundos), Número de clics]
DATOS_SESIONES = [
    ["CLI-001", 240, 12],   # Alto: duracion > 180 y clics > 8
    ["CLI-002", 45, 5],     # Bajo: duracion < 60
    ["CLI-003", 150, 6],    # Medio: caso intermedio
    ["CLI-004", 210, 2],    # Bajo: clics < 3 (evaluado antes o según regla)
    ["CLI-005", 195, 10],   # Alto: duracion > 180 y clics > 8
    ["CLI-006", 120, 9],    # Medio: duracion no supera 180
]


def clasificar_compromiso(duracion, clics):
    """
    Determina el nivel de compromiso de una sesión según su duración y cantidad de clics.

    Reglas de negocio:
    - "Alto": duración > 180 segundos Y clics > 8.
    - "Bajo": duración < 60 segundos O clics < 3.
    - "Medio": cualquier otro caso.

    Args:
        duracion (int | float): Duración de la sesión en segundos.
        clics (int): Cantidad de clics realizados durante la sesión.

    Returns:
        str: Nivel de compromiso ("Alto", "Bajo" o "Medio").
    """
    if duracion < 60 or clics < 3:
        return "Bajo"
    elif duracion > 180 and clics > 8:
        return "Alto"
    else:
        return "Medio"


def generar_informe_compromiso(matriz_sesiones):
    """
    Recorre la matriz de sesiones, evalúa cada registro e imprime el informe de compromiso.

    Args:
        matriz_sesiones (list[list]): Matriz con [ID_Cliente, Duracion, Clics].
    """
    print("=======================================================")
    print("   INFORME DE COMPROMISO DE SESIONES - PLATAFORMA      ")
    print("=======================================================")
    print(f"{'ID Cliente':<14} | {'Duración (s)':<14} | {'Clics':<8} | {'Compromiso'}")
    print("-" * 55)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<14} | {duracion:<14} | {clics:<8} | {nivel}")

    print("=======================================================")


if __name__ == "__main__":
    generar_informe_compromiso(DATOS_SESIONES)
