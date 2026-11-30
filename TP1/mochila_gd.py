from common.mochila import *
from utils.leer_mochila import leer_mochila
#from utils.escribir_mochila import escribir_mochila
from time import time

def problema_mochila_gd(objetos: list[Elemento], capacidad_max: int):
    objetos_ordenados = sorted(objetos, key=lambda x: x[VALOR] / x[PESO], reverse=True)
    mochila_parcial = Mochila()
    objeto_critico = None

    i = 0
    while i < len(objetos_ordenados) and not objeto_critico:
        elemento = objetos_ordenados[i]
        if mochila_parcial.peso + elemento[PESO] <= capacidad_max:
            mochila_parcial.agregar(elemento)
            i += 1
        else:
            objeto_critico = elemento

    if objeto_critico is None or mochila_parcial.valor >= objeto_critico[VALOR]:
        return mochila_parcial.elementos
    else:
        mejor_mochila = Mochila()
        mejor_mochila.agregar(objeto_critico)
        return mejor_mochila.elementos

archivo = "mochila5.txt"
objetos, capacidad = leer_mochila("muestras/" + archivo)
tiempo = time()
resultado = problema_mochila_gd(objetos, capacidad)
print(f"Resultado: {resultado}")
print(f"Tiempo de ejecución: {(time() - tiempo)*1000} ms")
#escribir_mochila("greedy" +"/" + archivo, resultado)