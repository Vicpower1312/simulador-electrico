
def leer_numero(mensaje):
    """Solicita un número y evita entradas no numéricas."""
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Error: introduce un valor numerico valido.")


def leer_entero(mensaje, minimo=None, maximo=None):
    """Solicita un número entero dentro de un rango."""
    while True:
        try:
            valor = int(input(mensaje))

            if minimo is not None and valor < minimo:
                print(f"El valor minimo permitido es {minimo}.")
                continue

            if maximo is not None and valor > maximo:
                print(f"El valor maximo permitido es {maximo}.")
                continue

            return valor

        except ValueError:
            print("Error: introduce un numero entero valido.")


def validar_posiciones(cargas):
    """Comprueba que no existan cargas en la misma posición."""

    posiciones = [tuple(carga["pos"]) for carga in cargas]

    if len(posiciones) != len(set(posiciones)):
        raise ValueError("Dos cargas no pueden ocupar la misma posicion.")

    return True

if __name__ == "__main__":
    numero = leer_numero("Introduce una carga: ")
    print("Valor recibido:", numero)