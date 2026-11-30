import matplotlib.pyplot as plt

capacidades = [5, 10, 15, 20, 21, 22, 23, 24 ,25, 26, 27, 28]
tiempos = [0.000, 0.000, 10.053, 303.284, 614.719, 1284.067, 2451.983, 4932.339, 9786.500, 20170.223, 38600.700, 80512.531]
tiempos2 = [0.089, 0.0818, 0.077, 0.088, 0.087, 0.081, 0.150, 0.094, 0.093, 0.083, 0.0801, 0.0910]

plt.figure(figsize=(8, 5))
#Donde dice label, hay que poner Greedy, etc
plt.plot(capacidades, tiempos, marker="s", color="crimson", label="Fuerza Bruta")
plt.plot(capacidades, tiempos2, marker="s", color="royalblue", label="Greedy")

plt.title("Tiempo de Ejecución según Capacidad")
plt.xlabel("Capacidad de la Mochila (W)")
plt.ylabel("Tiempo (ms)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()

plt.show()