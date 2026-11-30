from random import randint

def crear_mochila_alt(n):
    nombre="muestras_alt/mochila"+str(n)+".txt"
    arch=open(nombre,"w")
    cap=n*1000
    arch.write(str(cap)+"\n")
    for i in range (n):
        peso=randint(1,2000);
        valor=randint(1,20);
        arch.write(str(peso)+","+str(valor)+"\n")
    arch.close()

for n in [5, 10, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28]:
    crear_mochila_alt(n)

# Variante de crear_mochila.py pensada para favorecer el planteo alternativo de PD
# (minimizar el peso para un beneficio fijo), que conviene cuando los pesos/capacidad
# son grandes y los beneficios son chicos.
