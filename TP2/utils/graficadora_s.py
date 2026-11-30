import matplotlib.pyplot as plt
import numpy as np

n_elementos = [5, 10, 25, 50, 75, 100, 125, 150, 175, 200]
tiempos = [0.000, 0.000, 3.080, 14.997, 49.001, 111.534, 227.234, 385.911, 656.163, 966.765]
k = 2

x_data = np.array(n_elementos, dtype=float)
y_data = np.array(tiempos, dtype=float)

# Ajuste de la curva teórica: f(n) = c * n^(k+1) con NumPy
termino_teorico = x_data ** (k + 1)
c = np.sum(y_data * termino_teorico) / np.sum(termino_teorico ** 2)

x_suave = np.linspace(min(x_data), max(x_data), 200)
y_ajuste = c * (x_suave ** (k + 1))

plt.figure(figsize=(8, 5))

plt.plot(x_data, y_data, marker="s", color="royalblue", label=f"Sahni Medido (k={k})")
plt.plot(x_suave, y_ajuste, linestyle="--", color="crimson", label=f"Ajuste Teórico $O(n^{{{k+1}}})$")

plt.title(f"Tiempo de Ejecución - Algoritmo de Sahni (k={k})")
plt.xlabel("Cantidad de elementos (n)")
plt.ylabel("Tiempo (ms)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()

plt.show()