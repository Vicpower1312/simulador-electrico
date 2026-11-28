
from fuerzas import calcular_fuerzas

# Tres cargas en dos dimensiones
cargas = [
    {"q": 2e-6, "pos": [0, 0]},
    {"q": -3e-6, "pos": [3, 0]},
    {"q": 4e-6, "pos": [0, 4]}
]

# Calcular la fuerza sobre la primera carga
fuerzas, neta, magnitud = calcular_fuerzas(cargas, 0)

print("FUERZAS SOBRE LA CARGA 1")
print("-------------------------")

for fuerza in fuerzas:
    fx, fy = fuerza["vector"]

    print(f"Fuerza ejercida por carga {fuerza['indice'] + 1}:")
    print(f"Distancia: {fuerza['distancia']:.3f} m")
    print(f"Fx: {fx:.8f} N")
    print(f"Fy: {fy:.8f} N")

print("-------------------------")
print(f"Fuerza neta en X: {neta[0]:.8f} N")
print(f"Fuerza neta en Y: {neta[1]:.8f} N")
print(f"Magnitud neta: {magnitud:.8f} N")
