
import math

# Constante de Coulomb
K = 8.99e9


def calcular_fuerzas(cargas, indice_objetivo):
    """
    Calcula las fuerzas individuales y la fuerza neta
    sobre una carga seleccionada.

    Cada carga debe tener esta estructura:
    {
        "q": valor_de_carga,
        "pos": [x]       # Para 1D
    }

    o:
    {
        "q": valor_de_carga,
        "pos": [x, y]    # Para 2D
    }
    """

    objetivo = cargas[indice_objetivo]
    q_objetivo = objetivo["q"]
    pos_objetivo = objetivo["pos"]

    dimension = len(pos_objetivo)

    fuerzas = []
    fuerza_neta = [0.0] * dimension

    for i, carga in enumerate(cargas):

        # No calcular la fuerza de una carga sobre sí misma
        if i == indice_objetivo:
            continue

        q_otra = carga["q"]
        pos_otra = carga["pos"]

        # Vector desde la otra carga hasta la carga objetivo
        desplazamiento = [
            pos_objetivo[j] - pos_otra[j]
            for j in range(dimension)
        ]

        # Distancia entre las cargas
        distancia = math.sqrt(
            sum(componente**2 for componente in desplazamiento)
        )

        if distancia == 0:
            raise ValueError("Dos cargas no pueden ocupar la misma posición.")

        # Factor de la ley de Coulomb
        factor = K * q_objetivo * q_otra / distancia**3

        # Componentes de la fuerza
        fuerza = [
            factor * componente
            for componente in desplazamiento
        ]

        fuerzas.append({
            "indice": i,
            "distancia": distancia,
            "vector": fuerza
        })

        # Sumar componentes para obtener la fuerza neta
        for j in range(dimension):
            fuerza_neta[j] += fuerza[j]

    magnitud_neta = math.sqrt(
        sum(componente**2 for componente in fuerza_neta)
    )

    return fuerzas, fuerza_neta, magnitud_neta
