import matplotlib.pyplot as plt
import numpy as np

n_elementos = [5, 10, 25, 50, 75, 100, 125, 150, 175, 200]
# Tiempos medidos (ms) con utils/comparar_aprox.py, uno por cada epsilon
tiempos = {
    0.5: [0.034, 0.152, 2.320, 18.673, 48.557, 122.120, 214.759, 393.719, 632.068, 949.823],
    0.2: [0.038, 0.338, 6.625, 35.397, 126.166, 324.435, 568.437, 1035.843, 1629.420, 2530.700],
    0.1: [0.064, 0.632, 11.696, 73.466, 255.938, 660.288, 1165.398, 2188.776, 3303.498, 5303.839],
}
colores = {0.5: "royalblue", 0.2: "seagreen", 0.1: "darkorange"}

x_data = np.array(n_elementos, dtype=float)
x_suave = np.linspace(min(x_data), max(x_data), 200)

plt.figure(figsize=(8, 5))

for epsilon, tiempos_eps in tiempos.items():
    y_data = np.array(tiempos_eps, dtype=float)

    # Ajuste de la curva teórica: f(n) = c * n^3 / epsilon con NumPy
    termino_teorico = x_data ** 3 / epsilon
    c = np.sum(y_data * termino_teorico) / np.sum(termino_teorico ** 2)
    y_ajuste = c * (x_suave ** 3 / epsilon)

    plt.plot(x_data, y_data, marker="s", color=colores[epsilon], label=f"Aproximado Medido (ε={epsilon})")
    plt.plot(x_suave, y_ajuste, linestyle="--", color=colores[epsilon], alpha=0.7,
             label=f"Ajuste Teórico $O(n^3/\\varepsilon)$ (ε={epsilon})")

plt.title("Tiempo de Ejecución - Algoritmo Aproximado (PD con reescalado)")
plt.xlabel("Cantidad de elementos (n)")
plt.ylabel("Tiempo (ms)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()

plt.show()
