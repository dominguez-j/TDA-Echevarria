import matplotlib.pyplot as plt
import numpy as np

n_elementos = [5, 10, 25, 50, 75, 100, 125, 150, 175, 200]
tiempos_gd = [0.0015, 0.0024, 0.0049, 0.0083, 0.0130, 0.0163, 0.0217, 0.0262, 0.0309, 0.0360]
tiempos_r = [0.234, 0.386, 0.816, 1.456, 2.301, 2.955, 3.793, 4.509, 5.334, 6.240]
tiempos_pd = [0.14, 0.56, 3.64, 15.87, 37.85, 68.29, 108.27, 157.65, 214.83, 288.13]
capacidad_por_elemento = 50

x_data = np.array(n_elementos, dtype=float)
x_suave = np.linspace(min(x_data), max(x_data), 200)

def ajustar(y_data, termino_teorico):
    return np.sum(y_data * termino_teorico) / np.sum(termino_teorico ** 2)

def n_log_n(x):
    return x * np.log2(x)

def n_por_w(x):
    return x * (capacidad_por_elemento * x)

y_gd = np.array(tiempos_gd, dtype=float)
y_r = np.array(tiempos_r, dtype=float)
y_pd = np.array(tiempos_pd, dtype=float)

c_gd = ajustar(y_gd, n_log_n(x_data))
c_r = ajustar(y_r, n_log_n(x_data))
c_pd = ajustar(y_pd, n_por_w(x_data))

def r_cuadrado(y_data, y_ajuste):
    return 1 - np.sum((y_data - y_ajuste) ** 2) / np.sum((y_data - np.mean(y_data)) ** 2)

plt.figure(figsize=(8, 5))
plt.plot(x_data, y_r, marker="s", color="royalblue", label="Randomizado Medido")
plt.plot(x_suave, c_r * n_log_n(x_suave), linestyle="--", color="crimson", label=r"Ajuste Teórico $O(n \, \log n)$")
plt.title("Tiempo de Ejecución - Algoritmo Randomizado")
plt.xlabel("Cantidad de elementos (n)")
plt.ylabel("Tiempo (ms)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig("graficos/randomizado.png", dpi=150)
plt.close()

plt.figure(figsize=(9, 6))
plt.plot(x_data, y_gd, marker="s", color="seagreen", label="Greedy Medido")
plt.plot(x_suave, c_gd * n_log_n(x_suave), linestyle="--", color="seagreen", alpha=0.6, label=r"Ajuste Greedy $O(n \, \log n)$")
plt.plot(x_data, y_r, marker="s", color="royalblue", label="Randomizado Medido")
plt.plot(x_suave, c_r * n_log_n(x_suave), linestyle="--", color="royalblue", alpha=0.6, label=r"Ajuste Randomizado $O(n \, \log n)$")
plt.plot(x_data, y_pd, marker="s", color="crimson", label="Prog. Dinámica Medido")
plt.plot(x_suave, c_pd * n_por_w(x_suave), linestyle="--", color="crimson", alpha=0.6, label=r"Ajuste Prog. Dinámica $O(n \cdot W)$")
plt.yscale("log")
plt.title("Tiempo de Ejecución - Randomizado vs Greedy vs Programación Dinámica")
plt.xlabel("Cantidad de elementos (n)")
plt.ylabel("Tiempo (ms, escala logarítmica)")
plt.grid(True, which="both", linestyle="--", alpha=0.4)
plt.legend(loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=3, fontsize=8)
plt.tight_layout()
plt.savefig("graficos/randomizado_vs_gd_pd.png", dpi=150, bbox_inches="tight")
plt.close()

print(f"Greedy:            c = {c_gd:.3e}  R2 = {r_cuadrado(y_gd, c_gd * n_log_n(x_data)):.4f}")
print(f"Randomizado:       c = {c_r:.3e}  R2 = {r_cuadrado(y_r, c_r * n_log_n(x_data)):.4f}")
print(f"Prog. Dinámica:    c = {c_pd:.3e}  R2 = {r_cuadrado(y_pd, c_pd * n_por_w(x_data)):.4f}")
