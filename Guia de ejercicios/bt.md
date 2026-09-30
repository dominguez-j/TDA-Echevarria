### 1 - Suma de Dados 
Implementar un algoritmo de backtracking que reciba una cantidad de dados n y una suma s 
que devuelva todas las tiradas posibles de n dados cuya suma es s. 

Ejemplo:
- Supongamos que recibimos como entrada n=2 y s=5 
- El algoritmo podría devolver [[1, 4], [2, 3], [3, 2], [4, 1]] (no importa el orden).

```python
def es_compatible(parcial, s, num):
    if sum(parcial) + num <= s:
        return True
    return False

def suma_dados_bt(n, s, parcial, solucion, dado):
    if dado == n:
        if len(parcial) == n and sum(parcial) == s:
            solucion.add(tuple(parcial))
        return
    
    if sum(parcial) == s:
        return
        
    for j in range(1, 7):
        if es_compatible(parcial, s, j):
            parcial.append(j)
            suma_dados_bt(n, s, parcial, solucion, dado +1)
            parcial.pop()
    suma_dados_bt(n, s, parcial, solucion, dado +1)
    
def suma_dados(n, s):
    solucion = set()
    suma_dados_bt(n, s, [], solucion, 0)
    return solucion
```

### 2 - Maximizar sumatoria a N
Dada  una  lista  de  enteros  positivos  L  y  un  entero  n,  implementar  un  algoritmo  de 
backtracking que devuelva un subconjunto de L que sume exactamente n, o, en caso de no 
existir, que devuelva el subconjunto de suma máxima sin superar el valor de n. 

Ejemplo con subconjunto que suma exactamente:  
- Supongamos que recibimos como entrada L=[1, 2, 4, 6] y n=10 
- El algoritmo deberá devolver [4, 6] ya que no hay otro subconjunto que sume 
exactamente 10.

Ejemplo con suma directa no existente por lo que se busca maximizar la suma:
- Supongamos que recibimos como entrada L=[3, 5, 8, 12] y n=14
- El algoritmo deberá devolver [5, 8] que suma 13 (máxima suma posible 
utilizando los elementos del conjunto L).

```python
def es_compatible(n, parcial, num):
    if sum(parcial) + num <= n:
        return True
    return False

def sumatoria_n_bt(L, n, parcial, solucion, idx):
    if sum(parcial) == n:
        solucion[:] = parcial
        return
    
    if idx == len(L):
        if sum(solucion) < sum(parcial):
            solucion = parcial
        return
    
    if es_compatible(n, parcial, L[idx]):
        parcial.append(L[idx])
        sumatoria_n_bt(L, n, parcial, solucion, idx +1)
        parcial.pop()
        
    sumatoria_n_bt(L, n, parcial, solucion, idx +1)
    
def sumatoria_n(L, n):
    solucion = []
    sumatoria_n_bt(L, n, [], solucion, 0)
    return solucion
```

### 3 - N Reinas 
Dado  un  tablero  de  ajedrez n x n, implementar un algoritmo de backtracking que ubique 
exactamente  (si  es  posible)  a  n  reinas  de  tal  manera  que  ninguna  pueda  comerse  con 
ninguna.

- Se desplaza en horizontal, vertical y diagonal.
- Puede avanzar cualquier número de casillas libres en una sola jugada.

```python
```

### 4 - Sudoku 
Dada una matriz de n x n, implementar un algoritmo de backtracking que llene la matriz con 
números del 1 al 9, dadas las condiciones del Sudoku (si es posible). Las condiciones son:  
- Las celdas están dispuestas en 9 subgrupos de 3 x 3.
- Cada columna y cada fila no puede repetir número.
- Cada subgrupo de 3 x 3 no puede repetir número. 

```python
```

### 5 - Knight Tour 
Implementar un algoritmo de backtracking que, dado una pieza de caballo en un tablero de 
ajedrez de 8 x 8, determine los movimientos a realizar para que el caballo logre pasar por 
todos los casilleros del tablero una única vez.
- Dos casilleros en una dirección, y un casillero en forma perpendicular. 
- Se mueve en forma de L.

```python
```

### 6 - Coloreo de Grafos
Implementar un algoritmo que reciba un grafo y un número n que, utilizando backtracking, 
indique si es posible pintar cada vértice con n colores, de tal forma que no haya dos vértices 
adyacentes con el mismo color.

```python
```

### 7 - Camino Hamiltoniano
Un camino hamiltoniano es un camino de un grafo que visita todos los vértices del grafo una 
sola vez. Implementar un algoritmo de backtracking que encuentre un camino hamiltoniano 
de un grafo dado.

```python
```

### 8 - Maximum Independent Set
Implementar  un  algoritmo  que,  dado  un  grafo  no  dirigido,  nos  devuelva  un  conjunto  de 
vértices  que  representen  un  Maximum  Independent  Set  del mismo. Recordemos que un 
Independent Set es un subconjunto de vértices del grafo en el cual ningún par de ellos es 
adyacente entre sí.

```python
```

### 9 - Isomorfismo de Grafos 
Implementar  un  algoritmo  de  backtracking que, dados dos grafos, determine si existe un 
Isomorfismo  entre  ambos.  Recordemos  que  dos  grafos  son  isomorfos  si  existe  una 
correspondencia  biyectiva  entre  sus  vértices  que  preserva  las  adyacencias;  en  otras 
palabras,  si  estructuralmente  son  exactamente  el  mismo  grafo aunque estén "dibujados" 
distinto.  

```python
```

### 10 - Cuadrados de Lagrange
El  teorema  de  los  cuadrados  de  Lagrange  especifica  que  cualquier  número  entero  no 
negativo n puede expresarse como la suma de cuatro cuadrados de enteros no negativos: n 
=  w^2  +  x^2  +  y^2  +  z^2.  Implementar  un  algoritmo de backtracking que, dado el valor de n, 
indique cuales son los cuadrados que lo componen. ¿Cuál es su complejidad? 
Ejemplos:
- 42 = 4^2 + 4^2 + 3^2 + 1^2
- 310 = 17^2 + 4^2 + 2^2 + 1^2 
```python
```

### 11 - SEND + MORE = MONEY
Para el problema de fuerza bruta “SEND + MORE = MONEY” que vimos en la primera clase 
(8 ciclos anidados de 0 a 9), indicar qué podas realizarías para agilizar su resolución por 
backtracking. No se pide pseudocódigo, sólo explicar las podas. 