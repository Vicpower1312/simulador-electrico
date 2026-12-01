
import matplotlib.pyplot as plt
import math


def graficar_fuerzas(cargas, indice_objetivo, fuerzas, fuerza_neta):
    dimension = len(cargas[0]["pos"])
    objetivo = cargas[indice_objetivo]["pos"]

    fig, ax = plt.subplots(figsize=(9, 6))

    # Representar las cargas
    for i, carga in enumerate(cargas):
        x = carga["pos"][0]
        y = carga["pos"][1] if dimension == 2 else 0

        color = "red" if carga["q"] > 0 else "blue"
        ax.scatter(x, y, color=color, s=100)

        ax.annotate(
            f"Q{i + 1} = {carga['q']:.2e} C",
            (x, y),
            xytext=(7, 8),
            textcoords="offset points"
        )

    # Representar fuerzas individuales y resultante
    vectores = [
        (f["vector"], f"F{f['indice'] + 1}", "green")
        for f in fuerzas
    ]

    vectores.append((fuerza_neta, "F neta", "black"))

    maximo = max(
        math.sqrt(sum(c**2 for c in vector))
        for vector, _, _ in vectores
    )

    if maximo == 0:
        maximo = 1

    escala = maximo / 2

    for vector, etiqueta, color in vectores:
        magnitud = math.sqrt(sum(c**2 for c in vector))

        if dimension == 1:
            x = objetivo[0]
            y = 0
            dx = vector[0] / escala
            dy = 0

        else:
            x, y = objetivo
            dx = vector[0] / escala
            dy = vector[1] / escala

        ax.annotate(
            "",
            xy=(x + dx, y + dy),
            xytext=(x, y),
            arrowprops=dict(arrowstyle="->", color=color, lw=2)
        )

        ax.text(
            x + dx,
            y + dy,
            f" {etiqueta}",
            color=color
        )

        xs = [c["pos"][0] for c in cargas]
    ys = [c["pos"][1] if dimension == 2 else 0 for c in cargas]

    for vector, _, _ in vectores:
        xs.append(objetivo[0] + vector[0] / escala)
        ys.append((objetivo[1] + vector[1] / escala) if dimension == 2 else 0)

    ax.set_xlim(min(xs) - 0.5, max(xs) + 0.5)
    ax.set_ylim(min(ys) - 0.5, max(ys) + 0.5)
    
    ax.set_title("Fuerzas electricas sobre la carga seleccionada")
    ax.set_xlabel("Posicion X (m)")
    ax.set_ylabel("Posicion Y (m)" if dimension == 2 else "Eje de referencia")
    ax.grid(True)
    ax.axhline(0, color="gray", linewidth=0.7)

    if dimension == 2:
        ax.axvline(0, color="gray", linewidth=0.7)
        ax.set_aspect("equal", adjustable="datalim")

    fig.tight_layout()
    fig.savefig("fuerzas.png", dpi=300)
    plt.show()


def graficar_campo(cargas, puntos, campos):
    dimension = len(puntos[0])

    fig, ax = plt.subplots(figsize=(9, 6))

    # Representar las cargas
    for i, carga in enumerate(cargas):
        x = carga["pos"][0]
        y = carga["pos"][1] if dimension == 2 else 0

        color = "red" if carga["q"] > 0 else "blue"
        ax.scatter(x, y, color=color, s=100)

        ax.annotate(
            f"Q{i + 1}",
            (x, y),
            xytext=(7, 8),
            textcoords="offset points"
        )

    # Representar los puntos y el campo eléctrico
    maximo = max(
        math.sqrt(sum(c**2 for c in campo))
        for campo in campos
    )

    if maximo == 0:
        maximo = 1

    escala = maximo / 2

    for i, (punto, campo) in enumerate(zip(puntos, campos)):
        x = punto[0]
        y = punto[1] if dimension == 2 else 0

        dx = campo[0] / escala
        dy = campo[1] / escala if dimension == 2 else 0

        ax.scatter(x, y, color="purple", marker="x", s=70)

        ax.annotate(
            "",
            xy=(x + dx, y + dy),
            xytext=(x, y),
            arrowprops=dict(arrowstyle="->", color="purple", lw=2)
        )

        ax.annotate(
            f"P{i + 1}",
            (x, y),
            xytext=(5, -15),
            textcoords="offset points"
        )

    ax.set_title("Campo electrico en los puntos evaluados")
    ax.set_xlabel("Posicion X (m)")
    ax.set_ylabel("Posicion Y (m)" if dimension == 2 else "Eje de referencia")
    ax.grid(True)
    ax.axhline(0, color="gray", linewidth=0.7)

    if dimension == 2:
        ax.axvline(0, color="gray", linewidth=0.7)
        ax.set_aspect("equal", adjustable="datalim")

    fig.tight_layout()
    fig.savefig("campo_electrico.png", dpi=300)
    plt.show()
