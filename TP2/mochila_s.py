from itertools import combinations
from common.mochila import *
from utils.leer_mochila import leer_mochila
from time import time

def problema_mochila_sahni(objetos: list[Elemento], capacidad: int, k: int = 2) -> Mochila:
    # Se ordena una copia de los objetos restantes por densidad v_i / p_i (decreciente)
    # manteniendo estabilidad
    n = len(objetos)
    mejor_mochila = Mochila()

    # Probar todos los conjuntos S de tamaño |S| <= k
    for r in range(0, min(k, n) + 1):
        for S in combinations(range(n), r):
            peso_S = sum(objetos[i][PESO] for i in S)
            if peso_S > capacidad:
                continue
            
            mochila_actual = Mochila()
            for i in S:
                mochila_actual.agregar(objetos[i])
            
            # Objetos no seleccionados en S, ordenados por relación valor/peso
            restantes = [i for i in range(n) if i not in S]
            restantes.sort(key=lambda i: objetos[i][VALOR] / objetos[i][PESO], reverse=True)

            # Algoritmo greedy para el espacio restante
            espacio_libre = capacidad - mochila_actual.peso
            for i in restantes:
                if objetos[i][PESO] <= espacio_libre:
                    mochila_actual.agregar(objetos[i])
                    espacio_libre -= objetos[i][PESO]
            
            if mochila_actual.valor > mejor_mochila.valor:
                mejor_mochila = mochila_actual

    return mejor_mochila.elementos

archivo = "mochila200.txt"
objetos, capacidad = leer_mochila("muestras/" + archivo)

tiempo = time()
resultado = problema_mochila_sahni(objetos, capacidad)
print(f"Resultado: {resultado}")
print(f"Tiempo de ejecución: {(time() - tiempo)*1000} ms")