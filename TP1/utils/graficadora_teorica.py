
import matplotlib.pyplot as plt
import numpy as np

n = np.array([5, 10, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28])

tiempos = np.array([
    23.220, 26.005, 31.649, 27.693,
    30.366, 31.620, 30.867, 26.695,
    31.630, 31.666, 31.770, 31.823
])

# Ajuste de la curva teórica T(n) = c * 2^n
c = np.sum(tiempos * 2**n) / np.sum((2**n)**2)

# Valores para dibujar la curva teórica
n_teorico = np.linspace(n.min(), n.max(), 200)
tiempos_teoricos = c * 2**n_teorico

plt.figure(figsize=(8, 5))

# Valores medidos
plt.plot(
    n,
    tiempos,
    marker="s",
    label="Valores medidos"
)

# Curva teórica O(2^n)
plt.plot(
    n_teorico,
    tiempos_teoricos,
    linestyle="--",
    label=r"Ajuste teórico $O(2^n)$"
)

plt.title("Tiempo de Ejecución según cantidad de objetos")
plt.xlabel("Cantidad de objetos (n)")
plt.ylabel("Tiempo (ms)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.show()

print(f"Constante de ajuste: c = {c:.10e}")
