from common.mochila import *
from utils.leer_mochila import leer_mochila
#from utils.escribir_mochila import escribir_mochila
from time import time
import pulp


def problema_mochila_pl(objetos: list[Elemento], capacidad: int) -> list[Elemento]:

    problema = pulp.LpProblem("Problema_Mochila", pulp.LpMaximize)

    #Para cada objeto colocamos 1 (seleccionado) o 0 (no) 
    x = [pulp.LpVariable(f"x_{i}", cat=pulp.LpBinary) for i in range(len(objetos))]

    #Definimos la funcion objetivo (maximizar el valor en la mochila)
    problema += pulp.lpSum(objetos[i][VALOR] * x[i]for i in range(len(objetos)))

    #Agregamos la restriccion (no superar la capacidad de la mochila)
    problema += pulp.lpSum(objetos[i][PESO] * x[i]for i in range(len(objetos))) <= capacidad

    problema.solve(pulp.PULP_CBC_CMD(msg=False))

    solucion = Mochila()

    if pulp.LpStatus[problema.status] == "Optimal":
        for i in range(len(objetos)):
            if pulp.value(x[i]) == 1:
                solucion.agregar(objetos[i])

    return solucion.elementos


archivo = "mochila28.txt"
objetos, capacidad = leer_mochila("muestras/" + archivo)
tiempo = time()
resultado = problema_mochila_pl(objetos, capacidad)
print(f"Resultado: {resultado}")
print(f"Tiempo de ejecución: {(time() - tiempo) * 1000} ms")
#escribir_mochila("programacion_lineal" +"/" + archivo, resultado)
