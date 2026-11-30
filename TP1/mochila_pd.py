from common.mochila import *
from utils.leer_mochila import leer_mochila
from time import time

def mochila_pd(objetos: list[Elemento], capacidad: int) -> Mochila:
    n = len(objetos)
    dp: list[list[int]] = [[0] * (capacidad + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        peso, valor = objetos[i - 1]
        for w in range(capacidad + 1):
            dp[i][w] = dp[i - 1][w]
            if peso <= w and dp[i - 1][w - peso] + valor > dp[i][w]:
                dp[i][w] = dp[i - 1][w - peso] + valor
    solucion = Mochila()
    w = capacidad
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            peso, _ = objetos[i - 1]
            solucion.agregar(objetos[i - 1])
            w -= peso

    return solucion

def problema_mochila_pd(objetos: list[Elemento], capacidad: int) -> list[Elemento]:
    solucion = mochila_pd(objetos, capacidad)
    return solucion.elementos


def mochila_pd_beneficio(objetos: list[Elemento], capacidad: int) -> Mochila:
    n = len(objetos)
    valor_total = sum(valor for _, valor in objetos)
    INF = float("inf")
    dp: list[list[float]] = [[INF] * (valor_total + 1) for _ in range(n + 1)]
    dp[0][0] = 0
    for i in range(1, n + 1):
        peso, valor = objetos[i - 1]
        for b in range(valor_total + 1):
            dp[i][b] = dp[i - 1][b]
            if valor <= b and dp[i - 1][b - valor] + peso < dp[i][b]:
                dp[i][b] = dp[i - 1][b - valor] + peso
    mejor_b = 0
    for b in range(valor_total, -1, -1):
        if dp[n][b] <= capacidad:
            mejor_b = b
            break
    solucion = Mochila()
    b = mejor_b
    for i in range(n, 0, -1):
        if dp[i][b] != dp[i - 1][b]:
            _, valor = objetos[i - 1]
            solucion.agregar(objetos[i - 1])
            b -= valor

    return solucion

def problema_mochila_pd_beneficio(objetos: list[Elemento], capacidad: int) -> list[Elemento]:
    solucion = mochila_pd_beneficio(objetos, capacidad)
    return solucion.elementos

archivo = "mochila20.txt"
objetos, capacidad = leer_mochila("muestras/" + archivo)

tiempo = time()
resultado = problema_mochila_pd(objetos, capacidad)
print(f"Resultado (tradicional): {resultado}")
print(f"Tiempo de ejecución: {(time() - tiempo)*1000} ms")

tiempo = time()
resultado = problema_mochila_pd_beneficio(objetos, capacidad)
print(f"Resultado (alternativo): {resultado}")
print(f"Tiempo de ejecución: {(time() - tiempo)*1000} ms")
