from utils.leer_mochila import leer_mochila
from mochila_s import problema_mochila_sahni
from utils.mochila_pd import problema_mochila_pd
from utils.cotas import cota_relajacion_lineal, cota_martello_toth

archivos = ["mochila5.txt", "mochila10.txt", "mochila25.txt", "mochila50.txt", 
            "mochila75.txt", "mochila100.txt", "mochila125.txt", "mochila150.txt", 
            "mochila175.txt", "mochila200.txt"]

with open("tabla_comparativa.tex", "w", encoding="utf-8") as f:
    f.write("\\begin{table}[h!]\n\\centering\n")
    f.write("\\begin{tabular}{|l|c|c|c|c|}\n\\hline\n")
    f.write("\\textbf{Instancia} & \\textbf{Sahni ($k=2$)} & \\textbf{Óptimo (PD)} & \\textbf{Martello y Toth ($U_1$)} & \\textbf{Relaj. Lineal ($U_0$)} \\\\ \\hline\n")

    for archivo in archivos:
        objetos, capacidad = leer_mochila("muestras/" + archivo)
        
        val_sahni = problema_mochila_sahni(objetos, capacidad, k=2).valor
        val_optimo = problema_mochila_pd(objetos, capacidad).valor
        val_mt = int(cota_martello_toth(objetos, capacidad))
        val_rl = int(cota_relajacion_lineal(objetos, capacidad))
        
        # Escapar guiones bajos si hubiera en el nombre del archivo
        nombre_tex = archivo.replace("_", "\\_")
        f.write(f"{nombre_tex} & {val_sahni} & {val_optimo} & {val_mt} & {val_rl} \\\\ \\hline\n")

    f.write("\\end{tabular}\n")
    f.write("\\caption{Comparación de valores aproximados, óptimos y cotas superiores.}\n")
    f.write("\\end{table}\n")

print("Tabla exportada a tabla_comparativa.tex")