from visualizaciones import graficar_fuerzas, graficar_campo
from fuerzas import calcular_fuerzas
from campo_electrico import calcular_campo
from validaciones import leer_numero, leer_entero, validar_posiciones


def ingresar_cargas(dimension):
    cargas = []
    minimo = 2 if dimension == 1 else 3

    cantidad = leer_entero(
        f"\nCuantas cargas desea ingresar? (minimo {minimo}): ",
        minimo=minimo
    )

    for i in range(cantidad):
        while True:
            print(f"\n--- CARGA {i + 1} ---")

            q = leer_numero("Valor de la carga (C): ")

            if dimension == 1:
                x = leer_numero("Posicion X (m): ")
                posicion = [x]
            else:
                x = leer_numero("Posicion X (m): ")
                y = leer_numero("Posicion Y (m): ")
                posicion = [x, y]

            cargas.append({"q": q, "pos": posicion})

            try:
                validar_posiciones(cargas)
                break
            except ValueError:
                print("Error: esa posicion ya esta ocupada.")
                cargas.pop()

    return cargas


def mostrar_fuerzas(cargas):
    print("\nSeleccione la carga sobre la que desea calcular la fuerza:")

    for i, carga in enumerate(cargas):
        print(f"{i + 1}. Carga {i + 1}: {carga['q']:.4e} C")

    seleccion = leer_entero(
        "Numero de carga: ",
        minimo=1,
        maximo=len(cargas)
    )

    indice = seleccion - 1
    fuerzas, neta, magnitud = calcular_fuerzas(cargas, indice)

    print("\n========== FUERZAS ==========")

    for fuerza in fuerzas:
        print(f"\nFuerza ejercida por carga {fuerza['indice'] + 1}:")
        print(f"Distancia: {fuerza['distancia']:.6f} m")
        print(f"Fx: {fuerza['vector'][0]:.8e} N")

        if len(neta) == 2:
            print(f"Fy: {fuerza['vector'][1]:.8e} N")

    print("\n--------- FUERZA NETA ---------")
    print(f"Fx neta: {neta[0]:.8e} N")

    if len(neta) == 2:
        print(f"Fy neta: {neta[1]:.8e} N")

    print(f"Magnitud: {magnitud:.8e} N")

    if len(neta) == 1:
        if neta[0] > 0:
            print("Direccion: derecha (+X)")
        elif neta[0] < 0:
            print("Direccion: izquierda (-X)")
        else:
            print("Direccion: fuerza nula")
    return fuerzas, neta, indice



def ingresar_puntos(dimension, cargas):
    cantidad = leer_entero(
        "\nCuantos puntos desea evaluar? (minimo 3): ",
        minimo=3
    )

    puntos = []

    for i in range(cantidad):
        while True:
            print(f"\n--- PUNTO {i + 1} ---")

            x = leer_numero("Coordenada X (m): ")

            if dimension == 1:
                punto = [x]
            else:
                y = leer_numero("Coordenada Y (m): ")
                punto = [x, y]

            # Comprobar si el punto coincide con alguna carga
            coincide = any(
                punto == carga["pos"]
                for carga in cargas
            )

            if coincide:
                print("Error: el punto coincide con una carga.")
                print("Introduce otras coordenadas.")
                continue

            puntos.append(punto)
            break

    return puntos



def mostrar_campos(cargas, puntos):
    print("\n========== CAMPO ELECTRICO ==========")
    campos = []

    for i, punto in enumerate(puntos):
        campo, magnitud = calcular_campo(cargas, punto)
        campos.append(campo)

        print(f"\nPunto {i + 1}: {punto}")
        print(f"Ex: {campo[0]:.8e} N/C")

        if len(campo) == 2:
            print(f"Ey: {campo[1]:.8e} N/C")

        print(f"Magnitud: {magnitud:.8e} N/C")
    return campos


def main():
    print("================================")
    print("   SIMULADOR DE CARGAS ELECTRICAS")
    print("================================")

    print("\nSeleccione la dimension:")
    print("1. Una dimension (1D)")
    print("2. Dos dimensiones (2D)")

    dimension = leer_entero("Opcion: ", minimo=1, maximo=2)

    cargas = ingresar_cargas(dimension)

    print("\nCargas ingresadas correctamente.")

    fuerzas, neta, indice = mostrar_fuerzas(cargas)

    puntos = ingresar_puntos(dimension, cargas)

    campos = mostrar_campos(cargas, puntos)

    graficar_fuerzas(cargas, indice, fuerzas, neta)

    graficar_campo(cargas, puntos, campos)


if __name__ == "__main__":
    main()
