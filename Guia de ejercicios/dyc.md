### 1 - Ejercicios aplicando el Teorema Maestro

Indicar,  utilizando  el  Teorema  Maestro,  la  complejidad  de  cada  una  de  las  siguientes 
ecuaciones de recurrencia: 

- $A(n) = 2A(n/4) + √n$  
- $B(n) = 2B(n/4) + n$  
- $C(n) = 2C(n/4) + n²$ 
- $D(n) = 3D(n/3) + √n$  
- $E(n) = 3E(n/3) + n$  
- $F(n) = 3F(n/3) + n²$ 
- $G(n) = 4G(n/2) + √n$  
- $H(n) = 4H(n/2) + n$  
- $I(n) = 4I(n/2) + n²$ 

Respuestas:

- $A(n) = O(\sqrt n\log(n))$
- $B(n) = O(n)$
- $C(n) = O(n²)$
- $D(n) = O(n^{\log_3(3)}) = O(n)$
- $E(n) = O(n\log(n))$
- $F(n) = O(n²)$
- $G(n) = O(n^{\log_2(4)}) = O(n²)$
- $H(n) = O(n^{\log_2(4)}) = O(n²)$
- $I(n) = O(n²\log(n))$

### 2 - Arreglo ordenado o desordenado

Implementar,  por  división  y  conquista,  una  función  que,  dado  un  arreglo  y  su  tamaño 
(cantidad de elementos), determine si el mismo se encuentra ordenado. Indicar y justificar el 
orden. 

```python
def _ordenado_dyc(arreglo, izq, der, asc) -> bool:
    if izq >= der:
        return True
    
    mid = (izq + der) // 2
    
    izq_ok = ordenado_dyc(arreglo, izq, mid, asc)
    if not izq_ok:
        return False
    
    der_ok = ordenado_dyc(arreglo, mid +1, der, asc)
    if not der_ok:
        return False
    
    return arreglo[mid] <= arreglo[mid +1] and asc

def ordenado(arreglo) -> bool:
    n = len(arreglo)
    if n <= 2: 
        return True
    asc = True if arreglo[0] < arreglo[1] else False
    return _ordenado_dyc(arreglo, 0, n -1, asc)
```

Ecuacion de recurrencia: $T(n) = 2T(n/2) + O(1)$

Complejidad: $O(n^{\log_b(a)}) = O(n)$.

### 3 - Encontrar el duplicado

Se  cuenta  con  un  arreglo  de  enteros  ordenado  de  manera  ascendente,  que  contiene 
exactamente un número duplicado (es decir, todos los demás elementos son distintos, sin 
duplicados).  Implementar  una  función  que  encuentre  dicho  número  utilizando  división  y 
conquista. Indicar y justificar la complejidad del algoritmo, utilizando el Teorema Maestro.

```python
def _duplicado_dyc(arreglo, izq, der):
    if izq >= der:
        return None
    
    mid = (izq + der) // 2
    
    if arreglo[mid] == arreglo[mid +1]:
        return arreglo[mid]
    
    izq_ = _duplicado_dyc(arreglo, izq, mid)
    
    if izq_ != None:
        return izq_
    
    return _duplicado_dyc(arreglo, mid +1, der)
        
def duplicado(arreglo):
    return _duplicado_dyc(arreglo, 0, len(arreglo) -1)
```

Ecuacion de recurrencia: $T(n) = 2T(n/2) + O(1)$

Complejidad: $O(n^{\log_b(a)}) = O(n)$.

### 4 - Arreglo de unos y ceros

Se tiene un arreglo tal que [1,1,1,...,0,0,...] (es decir, unos seguidos de ceros). 

Se pide: 

1.  Una función de orden $O(log n)$ que encuentre el índice del primer 0. Si no hay ningún 0 (solo hay unos), debe devolver -1. 

2.  Demostrar con el Teorema Maestro que la función es, en efecto, $O(log n)$.

Ejemplos: 

[1, 1, 0, 0, 0] →  2 

[0, 0, 0, 0, 0] →  0 

[1, 1, 1, 1, 1] → -1

```python
def _ceros_y_unos_dyc(arreglo, izq, der):
    if izq >= der:
        return -1 if der else 0
    
    mid = (izq + der) //2
    
    if arreglo[mid] and arreglo[mid +1]:
        return _ceros_y_unos_dyc(arreglo, mid +1, der)
    elif not arreglo[mid] and not arreglo[mid +1]:
        return _ceros_y_unos_dyc(arreglo, izq, mid)
    
    return mid +1

def ceros_y_unos(arreglo):
    return _ceros_y_unos_dyc(arreglo, 0, len(arreglo) -1)
```

### 5 - Parte entera de la Raíz Cuadrada

Implementar un algoritmo que, por división y conquista, permita obtener la parte entera de la 
raíz  cuadrada  de  un  número  n,  en  tiempo  $O(log  n)$.  Por  ejemplo,  para  n=10  debe 
devolver 3, y para n=25 debe devolver 5.

```python
def _raiz_cuadrada_dyc(num, izq, der):
    if izq >= der:
        return -1
    
    mid = (izq + der) // 2
    
    cuadrado = mid**2
    if cuadrado <= num and (mid +1)**2 > num:
        return mid
    elif cuadrado > num:
        return _raiz_cuadrada_dyc(num, izq, mid)
    
    return _raiz_cuadrada_dyc(num, mid +1, der)
    
def raiz_cuadrada(num):
    if num == 1: return 1
    return _raiz_cuadrada_dyc(num, 0, num)
```

### 6 - Encontrar el Pico

Se tiene un arreglo de n>=3 elementos en forma de pico, esto es: estrictamente creciente 
hasta  una  determinada  posición  p,  y  estrictamente  decreciente  a  partir  de  ella  (con 
0<p<n-1). Por ejemplo, en el arreglo [1,2,3,1,0,-2] la posición del pico es p=2. Se pide: 

1. Implementar  un  algoritmo  de  división  y  conquista  de  orden  O(log  n)  que 
encuentre la posición p del pico: 

    func PosicionPico(v []int, ini, fin int) int
    
    La  función  será  invocada  inicialmente como: PosicionPico(v, 0, len(v)-1), y 
    tiene como precondición que el arreglo tenga forma de pico.

2. Justificar el orden del algoritmo mediante el Teorema Maestro

```python
def _posicion_pico_dyc(arreglo, izq, der):
    if izq >= der:
        return -1
    
    mid = (izq + der) // 2
    
    if arreglo[mid -1] < arreglo[mid] > arreglo[mid +1]:
        return mid
    elif arreglo[mid -1] > arreglo[mid]:
        return _posicion_pico_dyc(arreglo, izq, mid -1)
    
    return _posicion_pico_dyc(arreglo, mid +1, der)

def posicion_pico(arreglo):
    if len(arreglo) < 3: return -1
    return _posicion_pico_dyc(arreglo, 0, len(arreglo) -1)
```

Ecuacion de recurrencia: $T(n) = T(n/2) + O(1)$

Complejidad: $O(\log(n))$

### 7 - MergeSort Modificado

Se quiere implementar MergeSort pero, en vez de dividir en dos partes el arreglo, dividirlo 
en  tres,  llamando  recursivamente  al  algoritmo  para  cada  una  de  las  partes  y  luego 
uniéndolas.

1. Suponiendo que el merge de las tres partes se realiza en tiempo lineal, calcular el orden del algoritmo.
2. Si en vez de dividir en tres partes, se dividiera el arreglo en n, siendo n la cantidad 
de elementos del arreglo ¿a qué otro algoritmo de ordenamiento se asemeja esta 
implementación? ¿Cuál es el orden de dicho algoritmo? 
3. Dado lo obtenido en los puntos anteriores ¿tiene sentido implementar MergeSort con 
k separaciones, para k>2?

### 8 - Producto de Matrices

Un  algoritmo  sencillo  para  multiplicar  matrices  de  n  x  n  demora  O(n3).  El  algoritmo  de 
Strassen (que utiliza División y Conquista) lo hace en O(n2,8 ). La profesora Manterola quiere 
implementar un algoritmo de División y Conquista que sea aún más veloz, donde divida al 
problema en A subproblemas de tamaño de n/4, y que juntar las soluciones parciales sea 
O(n2). ¿Cuál es el máximo A para que el orden del algoritmo sea menor que el del algoritmo 
de Strassen? Justificar. 

### 9 - Encontrar el elemento

Implementar una función (que utilice división y conquista) de orden O(n log n) que, dado 
un arreglo de n números enteros, devuelva true o false según si existe algún elemento 
que aparezca más de la mitad de las veces. Justificar el orden de la solución. Ejemplos: 

[1, 2, 1, 2, 3] -> false 

[1, 1, 2, 3] -> false 

[1, 2, 3, 1, 1, 1] -> true 

[1] -> true

```python

```

Ecuacion de recurrencia:

Complejidad: