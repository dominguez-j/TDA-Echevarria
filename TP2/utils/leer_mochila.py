from common.mochila import Elemento

def leer_mochila(nombre_archivo: str) -> tuple[int, list[Elemento]]:
    elementos: list[Elemento] = []

    with open(nombre_archivo, "r", encoding="utf-8") as f:
        capacidad = int(f.readline().strip())

        for linea in f:
            linea = linea.strip()
            if not linea:
                continue
            peso_str, valor_str = linea.split(",")
            elementos.append((int(peso_str), int(valor_str)))

    return elementos, capacidad