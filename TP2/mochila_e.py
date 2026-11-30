from math import ceil
from common.mochila import *
from utils.leer_mochila import leer_mochila
from time import time

def reescalar_beneficios(objetos: list[Elemento], epsilon: float) -> tuple[list[Elemento], float]:
    if not 0 < epsilon <= 1:
        raise ValueError("epsilon debe estar entre 0 y 1")

    n = len(objetos)
    if n == 0:
        return [], 0

    beneficio_max = max(objeto[VALOR] for objeto in objetos)
    b = (epsilon / (2 * n)) * beneficio_max

    if b == 0:
        return objetos.copy(), b

    # Se reescala cada beneficio dividiendo por b y redondeando hacia arriba
    objetos_reescalados = []
    for peso, valor in objetos:
        nuevo_valor = ceil(valor / b)
        objetos_reescalados.append((peso, nuevo_valor))

    return objetos_reescalados, b

def problema_mochila_aprox(objetos: list[Elemento], capacidad: int, epsilon: float) -> Mochila:
    if not 0 < epsilon <= 1:
        raise ValueError("epsilon debe estar entre 0 y 1")
    if capacidad < 0:
        raise ValueError("La capacidad no puede ser negativa")
    if any(peso < 0 or valor < 0 for peso, valor in objetos):
        raise ValueError("Los pesos y beneficios deben ser no negativos")

    solucion = Mochila()

    # Se descartan los objetos que no entran o que no aportan beneficio
    objetos_validos = [
        (peso, valor) for peso, valor in objetos
        if peso <= capacidad and valor > 0
    ]
    if not objetos_validos:
        return solucion

    objetos_reescalados, _ = reescalar_beneficios(objetos_validos, epsilon)
    n = len(objetos_reescalados)
    valor_total = sum(objeto[VALOR] for objeto in objetos_reescalados)
    INF = float("inf")

    # dp[v] = peso minimo necesario para obtener beneficio (reescalado) v
    dp_anterior = [INF] * (valor_total + 1)
    dp_anterior[0] = 0

    decisiones = []

    for i in range(1, n + 1):
        peso, valor = objetos_reescalados[i - 1]
        dp_actual = dp_anterior.copy()
        selecciono = bytearray(valor_total + 1)

        for v in range(valor, valor_total + 1):
            candidato = dp_anterior[v - valor] + peso
            if candidato < dp_actual[v]:
                dp_actual[v] = candidato
                selecciono[v] = 1

        decisiones.append(selecciono)
        dp_anterior = dp_actual

    # Mayor beneficio reescalado cuyo peso minimo entra en la mochila
    mejor_v = 0
    for v in range(valor_total, -1, -1):
        if dp_anterior[v] <= capacidad:
            mejor_v = v
            break

    # Reconstruccion de la solucion con los objetos originales
    for i in range(n - 1, -1, -1):
        if decisiones[i][mejor_v]:
            solucion.agregar(objetos_validos[i])
            mejor_v -= objetos_reescalados[i][VALOR]

    return solucion

archivo = "mochila200.txt"
epsilon = 0.1
objetos, capacidad = leer_mochila("muestras/" + archivo)

tiempo = time()
resultado = problema_mochila_aprox(objetos, capacidad, epsilon)
print(f"Resultado: {resultado.elementos}")
print(f"Valor: {resultado.valor} - Peso: {resultado.peso}/{capacidad}")
print(f"Tiempo de ejecución: {(time() - tiempo)*1000} ms")
