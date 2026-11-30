from common.mochila import *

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
    return solucion