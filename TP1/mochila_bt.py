from common.mochila import *
from utils.leer_mochila import leer_mochila
# from utils.escribir_mochila import escribir_mochila
from time import time

def es_compatible(capacidad: int, sol_parcial: Mochila) -> bool:
    if sol_parcial.peso > capacidad:
        return False

    return True

def mochila_bt(objetos: list[Elemento], capacidad: int, sol_parcial: Mochila, solucion: Mochila, idx: int) -> None:
    if idx == len(objetos):
        if sol_parcial.valor > solucion.valor:
            solucion.reemplazar(sol_parcial)
        return
    
    sol_parcial.agregar(objetos[idx])

    if es_compatible(capacidad, sol_parcial):
        mochila_bt(objetos, capacidad, sol_parcial, solucion, idx +1)

    sol_parcial.sacar()
    mochila_bt(objetos, capacidad, sol_parcial, solucion, idx +1)
    
def problema_mochila_bt(objetos: list[Elemento], capacidad: int) -> list[Elemento]:
    solucion: Mochila = Mochila()

    objetos_ord = sorted(objetos, key=lambda x: x[PESO], reverse=True)
    mochila_bt(objetos_ord, capacidad, Mochila(), solucion, 0)
    return solucion.elementos

archivo = "mochila5.txt"
objetos, capacidad = leer_mochila("muestras/" + archivo)
tiempo = time()
resultado = problema_mochila_bt(objetos, capacidad)
print(f"Resultado: {resultado}")
print(f"Tiempo de ejecución: {(time() - tiempo)*1000} ms")
# escribir_mochila("backtracking" +"/" + archivo, resultado)