import random
from common.mochila import *
from utils.leer_mochila import leer_mochila
from time import time

ITERACIONES = 100
DELTA = 0.1

def llenar_greedy(objetos: list[Elemento], orden: list[int], capacidad: int) -> Mochila:
    mochila = Mochila()
    espacio_libre = capacidad
    for i in orden:
        if objetos[i][PESO] <= espacio_libre:
            mochila.agregar(objetos[i])
            espacio_libre -= objetos[i][PESO]
            if espacio_libre == 0:
                break
    return mochila

def problema_mochila_randomizado(objetos: list[Elemento], capacidad: int,
                                 iteraciones: int = ITERACIONES, delta: float = DELTA,
                                 semilla: int | None = None) -> Mochila:
    azar = random.Random(semilla)
    n = len(objetos)
    densidades = [v / p for p, v in objetos]

    mejor_mochila = Mochila()
    que_entran = [i for i in range(n) if objetos[i][PESO] <= capacidad]
    if que_entran:
        mejor_mochila.agregar(objetos[max(que_entran, key=lambda i: objetos[i][VALOR])])

    for t in range(iteraciones):
        if t == 0:
            claves = densidades
        else:
            claves = [d * azar.uniform(1 - delta, 1 + delta) for d in densidades]

        orden = sorted(range(n), key=lambda i: claves[i], reverse=True)
        mochila_actual = llenar_greedy(objetos, orden, capacidad)

        if mochila_actual.valor > mejor_mochila.valor:
            mejor_mochila = mochila_actual

    return mejor_mochila

archivo = "mochila200.txt"
objetos, capacidad = leer_mochila("muestras/" + archivo)

tiempo = time()
resultado = problema_mochila_randomizado(objetos, capacidad)
print(f"Resultado: {resultado.elementos}")
print(f"Valor: {resultado.valor} - Peso: {resultado.peso}/{capacidad}")
print(f"Tiempo de ejecución: {(time() - tiempo)*1000} ms")
