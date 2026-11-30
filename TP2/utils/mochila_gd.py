from common.mochila import *

def mochila_gd(objetos: list[Elemento], capacidad_max: int) -> Mochila:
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
        return mochila_parcial
    else:
        mejor_mochila = Mochila()
        mejor_mochila.agregar(objeto_critico)
        return mejor_mochila