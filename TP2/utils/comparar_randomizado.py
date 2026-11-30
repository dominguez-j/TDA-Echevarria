from time import perf_counter
from utils.leer_mochila import leer_mochila
from utils.mochila_gd import mochila_gd
from utils.mochila_pd import mochila_pd
from mochila_r import problema_mochila_randomizado, ITERACIONES, DELTA

archivos = ["mochila5.txt", "mochila10.txt", "mochila25.txt", "mochila50.txt",
            "mochila75.txt", "mochila100.txt", "mochila125.txt", "mochila150.txt",
            "mochila175.txt", "mochila200.txt"]

SEMILLA = 42

def medir(funcion, *args):
    inicio = perf_counter()
    resultado = funcion(*args)
    return resultado, (perf_counter() - inicio) * 1000

tiempos_gd, tiempos_pd, tiempos_r = [], [], []

with open("tabla_randomizado.tex", "w", encoding="utf-8") as f:
    f.write("\\begin{table}[h!]\n\\centering\n")
    f.write("\\begin{tabular}{|l|c|c|c|c|c|c|c|}\n\\hline\n")
    f.write("\\textbf{Instancia} & \\textbf{Greedy} & \\textbf{t (ms)} & "
            "\\textbf{Randomizado} & \\textbf{t (ms)} & \\textbf{Óptimo (PD)} & \\textbf{t (ms)} & "
            "\\textbf{\\% del óptimo} \\\\ \\hline\n")

    for archivo in archivos:
        objetos, capacidad = leer_mochila("muestras/" + archivo)

        gd, t_gd = medir(mochila_gd, objetos, capacidad)
        r, t_r = medir(problema_mochila_randomizado, objetos, capacidad, ITERACIONES, DELTA, SEMILLA)
        pd, t_pd = medir(mochila_pd, objetos, capacidad)

        tiempos_gd.append(round(t_gd, 3))
        tiempos_r.append(round(t_r, 3))
        tiempos_pd.append(round(t_pd, 3))

        porcentaje = 100 * r.valor / pd.valor
        print(f"{archivo:15} GD={gd.valor:6} ({t_gd:8.3f} ms)  R={r.valor:6} ({t_r:8.3f} ms)  "
              f"PD={pd.valor:6} ({t_pd:9.3f} ms)  R/OPT={porcentaje:.2f}%")

        nombre_tex = archivo.replace("_", "\\_")
        f.write(f"{nombre_tex} & {gd.valor} & {t_gd:.3f} & {r.valor} & {t_r:.3f} & "
                f"{pd.valor} & {t_pd:.3f} & {porcentaje:.2f} \\\\ \\hline\n")

    f.write("\\end{tabular}\n")
    f.write("\\caption{Comparación del algoritmo randomizado con Greedy y Programación Dinámica.}\n")
    f.write("\\end{table}\n")

print("\nTiempos para la graficadora (ms):")
print(f"greedy      = {tiempos_gd}")
print(f"randomizado = {tiempos_r}")
print(f"pd          = {tiempos_pd}")
print("Tabla exportada a tabla_randomizado.tex")
