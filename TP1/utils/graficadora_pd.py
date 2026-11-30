import matplotlib.pyplot as plt

n = [5, 10, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28]

# muestras/
trad_muestras = [0.136, 0.551, 1.251, 2.302, 2.447, 2.909, 3.195, 3.495, 3.611, 3.997, 4.278, 4.764]
alt_muestras  = [0.854, 4.917, 11.042, 25.850, 21.975, 25.559, 33.036, 34.444, 41.538, 37.930, 38.681, 43.014]

# muestras_alt/
trad_muestras_alt = [2.805, 11.142, 26.267, 47.901, 52.555, 57.391, 65.850, 69.796, 77.043, 81.253, 90.232, 93.930]
alt_muestras_alt  = [0.028, 0.125, 0.298, 0.447, 0.466, 0.605, 0.642, 0.636, 0.621, 0.657, 0.804, 0.762]

plt.figure(figsize=(8, 5))
plt.plot(n, trad_muestras, marker="s", color="crimson", label="Tradicional")
plt.plot(n, alt_muestras, marker="s", color="royalblue", label="Alternativo")
plt.title("Tiempo de Ejecución - muestras/ (V >> W)")
plt.xlabel("Cantidad de objetos (n)")
plt.ylabel("Tiempo (ms)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig("graficos/pd_trad_vs_alt_muestras.png", dpi=150)
plt.close()

plt.figure(figsize=(8, 5))
plt.plot(n, trad_muestras_alt, marker="s", color="crimson", label="Tradicional")
plt.plot(n, alt_muestras_alt, marker="s", color="royalblue", label="Alternativo")
plt.title("Tiempo de Ejecución - muestras_alt/ (W >> V)")
plt.xlabel("Cantidad de objetos (n)")
plt.ylabel("Tiempo (ms)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig("graficos/pd_trad_vs_alt_muestras_alt.png", dpi=150)
plt.close()
