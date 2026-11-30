
import math

# Constante de Coulomb
K = 8.99e9


def calcular_campo(cargas, punto):
    """
    Calcula el campo electrico total producido por
    un conjunto de cargas en un punto determinado.

    cargas: lista de diccionarios con q y pos.
    punto: coordenadas [x] o [x, y].
    """

    dimension = len(punto)

    campo_total = [0.0] * dimension

    for carga in cargas:

        q = carga["q"]
        posicion = carga["pos"]

        # Vector desde la carga hasta el punto
        desplazamiento = [
            punto[j] - posicion[j]
            for j in range(dimension)
        ]

        distancia = math.sqrt(
            sum(componente**2 for componente in desplazamiento)
        )

        if distancia == 0:
            raise ValueError(
                "No se puede calcular el campo en la posicion de una carga."
            )

        factor = K * q / distancia**3

        campo = [
            factor * componente
            for componente in desplazamiento
        ]

        for j in range(dimension):
            campo_total[j] += campo[j]

    magnitud = math.sqrt(
        sum(componente**2 for componente in campo_total)
    )

    return campo_total, magnitud
