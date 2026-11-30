from common.mochila import *
from utils.leer_mochila import leer_mochila
from time import time

def mochila_fb(objetos: list[Elemento], capacidad: int, sol_parcial: Mochila, solucion: Mochila, idx: int) -> None:
    if idx == len(objetos):
        if sol_parcial.valor > solucion.valor and sol_parcial.peso <= capacidad:
            solucion.reemplazar(sol_parcial)
        return

    sol_parcial.agregar(objetos[idx])
    mochila_fb(objetos, capacidad, sol_parcial, solucion, idx +1)

    sol_parcial.sacar()
    mochila_fb(objetos, capacidad, sol_parcial, solucion, idx +1)

def problema_mochila_fb(objetos: list[Elemento], capacidad: int) -> list[Elemento]:
    solucion: Mochila = Mochila()

    objetos_ord = sorted(objetos, key=lambda x: x[0], reverse=True)
    mochila_fb(objetos_ord, capacidad, Mochila(), solucion, 0)
    return solucion.elementos

archivo = "mochila5.txt"
objetos, capacidad = leer_mochila("muestras/" + archivo)
tiempo = time()
resultado = problema_mochila_fb(objetos, capacidad)
print(f"Resultado: {resultado}")
print(f"Tiempo de ejecución: {(time() - tiempo)*1000} ms")