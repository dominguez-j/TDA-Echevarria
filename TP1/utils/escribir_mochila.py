from common.mochila import Elemento

def escribir_mochila(nombre_archivo: str, solucion: list[Elemento]) -> None:
    nombre = "resultados/" + nombre_archivo
    arch = open(nombre, "w", encoding="utf-8")

    peso_total = sum(elem[0] for elem in solucion)
    valor_total = sum(elem[1] for elem in solucion)

    arch.write(f"Peso total: {peso_total}\n")
    arch.write(f"Valor total: {valor_total}\n")
    arch.write("Elementos (valor, peso):\n")

    for valor, peso in solucion:
        arch.write(f"{peso},{valor}\n")

    arch.close()