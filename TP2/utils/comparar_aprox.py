import csv
from pathlib import Path
from time import perf_counter
from utils.leer_mochila import leer_mochila
from utils.mochila_pd import mochila_pd
from mochila_e import problema_mochila_aprox

EPSILONS = [0.5, 0.2, 0.1]

def ejecutar_experimentos() -> None:
    muestras = sorted(
        Path("muestras").glob("mochila*.txt"),
        key=lambda ruta: int(ruta.stem.removeprefix("mochila"))
    )
    if not muestras:
        raise FileNotFoundError("No hay muestras en TP2/muestras/")

    carpeta = Path("resultados")
    carpeta.mkdir(exist_ok=True)
    salida = carpeta / "comparacion_aprox.csv"

    with salida.open("w", newline="", encoding="utf-8") as f:
        columnas = [
            "muestra", "n", "epsilon", "capacidad", "beneficio_optimo",
            "beneficio_aprox", "peso_aprox",
            "tiempo_optimo_ms", "tiempo_aprox_ms",
        ]
        escritor = csv.DictWriter(f, fieldnames=columnas)
        escritor.writeheader()

        for ruta in muestras:
            objetos, capacidad = leer_mochila(str(ruta))
            inicio = perf_counter()
            optima = mochila_pd(objetos, capacidad)
            tiempo_optimo = (perf_counter() - inicio) * 1000

            for epsilon in EPSILONS:
                inicio = perf_counter()
                aprox = problema_mochila_aprox(objetos, capacidad, epsilon)
                tiempo_aprox = (perf_counter() - inicio) * 1000

                if aprox.peso > capacidad:
                    raise AssertionError("La solucion supera la capacidad")
                if aprox.valor > optima.valor:
                    raise AssertionError("La aproximacion supero al optimo: revisar el algoritmo")
                if optima.valor > 0 and aprox.valor < optima.valor / (1 + epsilon):
                    raise AssertionError("La aproximacion no respeta la garantia teorica")

                escritor.writerow({
                    "muestra": ruta.name,
                    "n": len(objetos),
                    "epsilon": epsilon,
                    "capacidad": capacidad,
                    "beneficio_optimo": optima.valor,
                    "beneficio_aprox": aprox.valor,
                    "peso_aprox": aprox.peso,
                    "tiempo_optimo_ms": round(tiempo_optimo, 3),
                    "tiempo_aprox_ms": round(tiempo_aprox, 3),
                })
                print(
                    f"{ruta.name:16} epsilon={epsilon:<4} "
                    f"aprox={aprox.valor:<7} optimo={optima.valor:<7} "
                    f"tiempo={tiempo_aprox:.1f} ms"
                )

    print(f"\nResultados guardados en {salida}")

ejecutar_experimentos()
