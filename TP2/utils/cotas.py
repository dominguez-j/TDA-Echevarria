import math
from common.mochila import *

def cota_relajacion_lineal(objetos: list[Elemento], capacidad: int) -> float:
    # Ordenar por densidad valor/peso decreciente
    ordenados = sorted(objetos, key=lambda x: x[VALOR] / x[PESO], reverse=True)
    peso_acum = 0
    valor_acum = 0.0

    for p, v in ordenados:
        if peso_acum + p <= capacidad:
            peso_acum += p
            valor_acum += v
        else:
            espacio = capacidad - peso_acum
            valor_acum += espacio * (v / p)
            break
    return math.floor(valor_acum)

def cota_martello_toth(objetos: list[Elemento], capacidad: int) -> int:
    ordenados = sorted(objetos, key=lambda x: x[VALOR] / x[PESO], reverse=True)
    n = len(ordenados)
    peso_acum = 0
    valor_acum = 0
    s = -1

    for i in range(n):
        if peso_acum + ordenados[i][PESO] <= capacidad:
            peso_acum += ordenados[i][PESO]
            valor_acum += ordenados[i][VALOR]
        else:
            s = i
            break

    if s == -1:
        return valor_acum

    c = capacidad - peso_acum
    p_s, v_s = ordenados[s]

    # U_0' : Sin el elemento crítico s (completa con s+1 si existe)
    if s + 1 < n:
        u_prime = valor_acum + math.floor(c * (ordenados[s + 1][VALOR] / ordenados[s + 1][PESO]))
    else:
        u_prime = valor_acum

    # U_0'' : Forzando el elemento crítico s (quita fracción de s-1 si existe)
    if s - 1 >= 0:
        u_double_prime = valor_acum + v_s - math.ceil((p_s - c) * (ordenados[s - 1][VALOR] / ordenados[s - 1][PESO]))
    else:
        u_double_prime = 0

    return max(u_prime, u_double_prime)