### 1 - Envíos 1 - Mochila 
Los hermanos Pill y Tipp montaron su empresa de envíos. Por viaje, su repartidora estrella 
puede llevar hasta cierto máximo de peso. Tienen cierta cantidad de objetos a enviar, y cada 
objeto  tiene  un  cierto  peso  y  un  cierto  valor  monetario  por  ser  entregado.  Diseñar  un 
algoritmo  que  le  permita  a  los  hermanos  decidir  qué  objetos  darle  a  su  repartidor  para 
maximizar las ganancias

```python
def _mochila_greedy(objetos_ord, capacidad):
    mochila = []
    espacio = capacidad
    
    for peso, valor in objetos_ord:
        if espacio - peso >= 0:
            espacio -= peso
            mochila.append((peso, valor))
        
        if not espacio:
            break
    
    return mochila            
    
def mochila(objetos, capacidad):
    objetos_ord = sorted(objetos, key=lambda x: x[1] / x[0], reverse=True)
    return _mochila_greedy(objetos_ord, capacidad)
```

### 2 - Envíos 2 - Volumen 
Les llegó un pedido especial a los hermanos desde las montañas del norte. En este caso, la 
mercancía a entregar son jarras de pintura de laca que tienen un cierto volumen y peso, 
pero que valen todas lo mismo. Como la mercancía es delicada, su repartidora va a tener 
que utilizar un contenedor especial aislante que puede soportar hasta un máximo de peso y 
volumen. Diseñar un algoritmo que permita a los hermanos decidir cuáles jarrones enviar 
para maximizar la ganancia.

```python
def _volumen_greedy(jarras_ord, volumen, peso):
    contenedor = []
    volumen_restante = volumen
    peso_restante = peso
    
    for peso, volumen in jarras_ord:
        if peso_restante - peso >= 0 and volumen_restante - volumen >= 0:
            volumen_restante -= volumen
            peso_restante -= peso
            contenedor.append((peso, volumen))
        
        if not volumen_restante or not peso_restante:
            break
    
    return contenedor            
    
def volumen(jarras, volumen, peso):
    jarras_ord = sorted(jarras, key=lambda x: x[1]/volumen + x[0]/ peso, reverse=True)
    return _volumen_greedy(jarras_ord, volumen, peso)
```

### 3 - Envíos 3 - Mochila con volumen 
Tras  el  último  envío, la repartidora descubrió que es mucho mejor llevar paquetes de un 
tamaño  no muy grande, y les exige ahora a los hermanos que no le asignen más de un 
volumen máximo de objetos en los envíos (además de la restricción de peso). Modificar el 
algoritmo para que los hermanos puedan asignar los objetos a enviar teniendo en cuenta su 
peso, volumen y valor (que pueden ser todos distintos).

```python
def _mochila_greedy(objetos_ord, capacidad, volumen):
    mochila = []
    espacio = capacidad
    
    for peso, valor, vol in objetos_ord:
        if espacio - peso >= 0 and vol <= volumen:
            espacio -= peso
            mochila.append((peso, valor, vol))
        
        if not espacio:
            break
    
    return mochila            
    
def mochila_volumen(objetos, capacidad, volumen):
    objetos_ord = sorted(objetos, key=lambda x: x[1] / x[0], reverse=True)
    return _mochila_greedy(objetos_ord, capacidad, volumen)
```

### 4 - Envíos 4 - Múltiples repartidores
El negocio de envíos está siendo exitoso, así que los hermanos decidieron contratar a más 
repartidores para poder hacer envíos más grandes. Para cada envío, le pueden asignar a 
cada repartidor hasta cierto peso que es el mismo para todos los repartidores (por ahora no 
les importa el volumen), y envían a cuantos repartidores hagan falta para enviar todos los 
items.  Diseñar  un  algoritmo  que  divida  los  ítems  en  la  mínima  cantidad  de  repartidores 
posible.

```python
def _repartidores_greedy(objetos_ord, peso_max):
    repartidores = []
    for peso in objetos_ord:
        asignado = False

        for rep in repartidores:
            if rep["p_disp"] >= peso: 
                rep["p_disp"] -= peso
                rep.append(peso)
                asignado = True
        
        if not asignado:
            repartidores.append(
                {
                    "items": [peso],
                    "p_disp": peso_max - peso,
                }
            )
    
    return [rep["items"] for rep in repartidores]           
    
def repartidores(objetos, peso_max):
    objetos_ord = sorted(objetos, reverse=True)
    return _repartidores_greedy(objetos_ord, peso_max)
```

### 5 - Envíos 5 - Multivolumen
La  repartidora  estrella  les  contó  a  los  nuevos  sobre  el  máximo de volumen, y como les 
pareció una buena idea, decidieron entre todos armar un sindicato para exigir un máximo de 
volumen  por  repartidor  (que  también  es  el  mismo  para  todos,  fijado  por  el  sindicato). 
Modificar  el  algoritmo  para  que  realice  la  división  de  ítems  en  repartidores  tomando  en 
cuenta el peso y el volumen de cada ítem para minimizar la cantidad de repartidores.

```python
def _repartidores_greedy(objetos_ord, peso_max, vol_max):
    repartidores = []

    for peso, vol in objetos_ord:
        asignado = False
        
        for rep in repartidores:
            if peso <= rep["p_disp"] and vol <= rep["v_disp"]:
                rep["items"].append((peso, vol))
                rep["p_disp"] -= peso
                rep["v_disp"] -= vol
                asignado = True
                break

        if not asignado:
            repartidores.append(
                {
                    "items": [(peso, vol)],
                    "p_disp": peso_max - peso,
                    "v_disp": vol_max - vol,
                }
            )

    return [rep["items"] for rep in repartidores]


def repartidores(objetos, peso_max, vol_max):
    objetos_ord = sorted(
        objetos, key=lambda x: (x[0] / peso_max) + (x[1] / vol_max), reverse=True
    )
    return _repartidores_greedy(objetos_ord, peso_max, vol_max)
```

### 6 - Convención 1 - Charlas 
Camila se encuentra en medio de la “Convención de Diseño Eficiente de Algoritmos 2027”. 
Como es muy fan de los algoritmos, le interesan todas las charlas por igual. Por política del 
centro cultural donde se organiza el evento, una vez empezada una charla no se vuelven a 
abrir las puertas hasta que finaliza, por lo que si quiere ir a una en particular tiene que estar 
desde el inicio hasta el fin de la misma. Tiene una lista con el horario de inicio y fin de cada 
charla. Diseñar un algoritmo que le permita a Carla organizar su agenda para asistir a la 
mayor cantidad de charlas posible.

```python
def agenda_greedy(charlas_ord):
    charlas = []
    ultimo_fin = float("-inf")
    for inicio_charla, fin_charla in charlas_ord:
            if inicio_charla >= ultimo_fin:
                charlas.append((inicio_charla, fin_charla))
                ultimo_fin = fin_charla
    return charlas

def agenda(charlas):
    charlas_ord = sorted(charlas, key=lambda x: x[1], reverse=False)
    return agenda_greedy(charlas_ord)
```

### 7 - Convención 2 - Charlas con puntaje
Diego  también  asistió  a  CDEA  2027,  pero  a  diferencia  de  Camila,  él  es  mucho  más 
quisquilloso con las charlas a las que quiere asistir. Además de los horarios de inicio y fin, le 
asignó a cada charla un puntaje en función de qué tan interesante le parece. Diseñar un 
algoritmo que le permita a Diego organizar su agenda para maximizar el score de interés 
total entre todas las charlas a las que asistirá.

```python
```

### 8 - Convención 3 - Charlas cortables
Para CDEA 2028, encontraron un centro cultural buena onda que permite a los asistentes 
entrar y salir de las charlas en cualquier momento. Al escuchar esto, Camila decidió mejorar 
su  algoritmo  planificador  para  poder  asistir  a  más  charlas. Como le interesa conocer un 
poco de cada tema, no le importa llegar tarde o irse antes, siempre y cuando pueda asistir a 
por lo menos el 50% de la charla. Modificar el algoritmo para que Camila pueda organizar 
su agenda para maximizar la cantidad de charlas a las que asiste.

```python
```

### 9 - Convención 4 - Charlas cortables (cont.) 
Diego  también  asistirá  a  CDEA  2028,  y  quiere  mejorar  su  agenda  teniendo  las  nuevas 
políticas en cuenta. Como entra rápido en el tema, le parece bien entrar a una charla en 
cualquier momento antes de la mitad, pero como le gusta hacer preguntas a los oradores, 
quiere quedarse hasta el final en cada charla a la que asiste. Modificar el algoritmo para que 
Diego pueda organizar su agenda teniendo en cuenta estas restricciones. Puede considerar 
que todas las charlas le parecen igual de interesantes a Diego (el lineup de este año está 
mucho mejor).

```python
```

### 10 - Arquitecto 1 - Cobertura de puertas
Armando,  el  arquitecto,  fue  contratado  por  la  ciudad  para  diseñar  un  nuevo  aeropuerto 
internacional  con  una  capacidad  inigualable  para  mover  pasajeros.  Ya  tiene diseñado el 
plan  de  piso  de  la  terminal  A,  que  tiene  forma  de  un  largo pasillo recto con puertas de 
abordaje de un lado y locales de Duty Free del otro. Quiere colocar puestos para el personal 
de  seguridad  en  algunas  de  las  puertas,  de  tal  modo  que  ninguna  puerta  quede  a una 
distancia mayor de d metros de algún puesto de seguridad. Diseñar un algoritmo que, dado 
un arreglo con la ubicación de cada puerta (representada en metros desde el inicio de la 
terminal), le permita a Armando asignar la menor cantidad de puestos de seguridad posible. 

```python
def cobertura_greedy(puertas_ord, d):

    seguridad = list()
    puertas = list()

    for p in puertas_ord:
        if len(puertas) == 0:
            puertas.append(p)

        if abs(puertas[0] - p) <= d and abs(puertas[-1] - p) <= d:
            puertas.append(p)
        else:
            seguridad.append(puertas.copy())
            puertas.clear()
    return len(seguridad)

def cobertura(puertas, d):
    puertas_ord = sorted(puertas, reverse=False)

    return cobertura_greedy(puertas_ord, d)
```

### 11- Arquitecto 2 - Cobertura de puertas (cont.)
Armando diseñó ahora la terminal B del aeropuerto, pero por temas de espacio, no puede 
colocar los puestos de seguridad al lado de las puertas. Para resolver el problema, decidió 
utilizar  algunos  de  los  locales  del  Duty  Free  que  quedan  por  rentar  como  puestos  de 
seguridad. Diseñar un algoritmo que, dado un arreglo con la ubicación de las puertas y otro 
arreglo  con  la  ubicación de locales de Duty Free libres, le permita a Armando asignar la 
menor cantidad de puestos de seguridad posible para cubrir todas las puertas.

```python
```

### 12 - Arquitecto 3 - Stands separados (discreto)
Tras su éxito en el diseño aeroportuario, a Armando lo contrataron de nuevo de la ciudad, 
esta  vez  para  mejorar  sus  parques y espacios verdes. En el Parque El Rectángulo, que 
tiene  forma  de  tablero  de  n  x  m,  quieren  colocar  puestos  de  comida en algunas de las 
casillas.  Armando  tiene  un  mapa  del  parque  con las casillas donde pueden ir stands de 
comida  marcadas,  pero,  para  evitar  conflictos  entre  los  vendedores,  le  pidieron  que  no 
coloque 2 stands a menos de dos casillas de distancia uno del otro (para este propósito, 
cuentan las casillas a dos de distancia “en diagonal”). Diseñar un algoritmo que le permita a 
Armando asignar la mayor cantidad de puestos posibles. 

```python
```

### 13 - Arquitecto 4 - Stands separados (continuo)
Le  pidieron  a  Armando  que  también  ayude  a  asignar  los  stands  de  comida  en  Plaza 
Euclides.  A  diferencia  de  El  Rectángulo,  esta  plaza  tiene  una  forma  muy  rara  para  ser 
descrita  como  tablero,  así  que  los  lugares  posibles  para  stands  vienen   dados  como 
coordenadas (x, y), y la restricción es que no haya dos stands a menos de 5 metros uno del 
otro. Diseñar un algoritmo que ayude a Armando a asignar los stands en la plaza. 

```python
```

### 14 - Arquitecto 5 - Postas
Previo  al  verano,  a  Armando  lo  contrataron  de  una  ciudad  costera  para  ayudar  con  la 
planificación en “El Paseo del Sol”. La ciudad identificó ciertos lugares idóneos para colocar 
“postas de hidratación” durante las olas de calor para ofrecer agua fresca y tener personal 
de  primeros  auxilios.  También  identificó  ciertos  puntos  críticos  donde  los  turistas  suelen 
pasar  más  tiempo bajo el sol (p. ej. lugares comunes de fotos, comercios populares que 
suelen  tener  fila  larga,  etc.).  Diseñar  un  algoritmo  que,  dadas  las  coordenadas  de  los 
lugares  para  las postas y los puntos críticos, permita poner la menor cantidad de postas 
posibles de tal modo que ningún punto crítico quede a menos de cierta distancia d de una 
posta.

```python
```

### 15 - Manager 1 - Guardia mínima 
Reggie, el manager del resort Palm Woods, está trabajando en la asignación de horarios. El 
personal  del  spa  se  organiza  así:  cada  uno  tiene  un  turno  fijo  en  la  semana  en  donde 
trabaja de corrido determinada cantidad de horas. Algunos empleados se les superponen 
las  horas  con  otros  de  modo  que,  dependiendo  del  día  y  la  hora,  hay  más  o  menos 
empleados  en  el  spa.  Reggie  quiere  mantener una guardia mínima en el spa durante la 
temporada baja, pero siempre asegurando que haya al menos un empleado en el spa en 
todo  momento  para  garantizar  la  experiencia  Palm  Woods.  Diseñar  un  algoritmo  que  le 
permita a Reggie determinar el conjunto mínimo de trabajadores que mantener durante la 
temporada.

```python
```

### 16 - Manager 2 - Guardia mínima (cont.)
Ahora Reggie se encuentra revisando los puestos del bar de la pileta. Los meseros del bar 
también  tienen  horarios  fijos,  pero  pueden  venir  más  de  un  día  a  la  semana  (p.  ej.  un 
empleado puede venir los lunes y miércoles de 8 a 14 y los jueves de 12 a 18). Modificar el 
algoritmo  anterior  para  que  Reggie  pueda  encontrar  un  subconjunto  de  meseros  que  le 
permita  mantener  una  guardia  mínima  en  el  bar  minimizando  la  cantidad  de  meseros 
durante la temporada.

```python
```

### 17 - Manager 3 - Supervisores
Ya en vistas a la siguiente temporada, Reggie quiere promover a algunos empleados de la 
recepción a “manager asistente” para que lo ayuden a supervisar al resto de los empleados. 
Cada empleado de recepción trabaja un turno durante la semana. Para garantizar el mejor 
servicio Palm Woods, Reggie quiere asegurarse que todos los empleados de la recepción 
compartan  aunque  sea  una  fracción  de  su  turno  con  al  menos  un  manager  asistente. 
Diseñar un algoritmo que le permita a Reggie lograr este objetivo promoviendo a la menor 
cantidad de empleados posible

```python
```

### 18 - Cambio 1 - Monedas
En el reino de Pharloom, el intercambio económico se hace a base de cuentas y brazaletes 
de rosario. Existen cuentas/brazaletes con valor 1, 5, y 10, 20, 50, y 120. Jubilana quiere 
optimizar  procesos  en  su  negocio  por lo que está diseñando una caja registradora, pero 
está teniendo problemas con el cálculo del cambio. Diseñar un algoritmo que, dado el valor 
de  los  ítems  a  vender  y  la  cantidad  total de cuentas de cada tipo recibidas como pago, 
calcule cuántas cuentas de cada tipo le debe de cambio al cliente, tratando de minimizar la 
cantidad de cuentas totales.

```python
```

### 19 - Cambio 2 - Trueque
Jubilana ahora quiere aceptar trueque por distintos tesoros que le traigan aventureros de los 
confines de Pharloom. Modificar el algoritmo anterior para que, en vez de recibir la cantidad 
de cuentas de cada tipo dadas como pago, reciba el valor total de cuentas y/o ítems que el cliente  ofreció  como  pago  (que  puede  ser  cualquier  valor  entero  positivo  arbitrario),  y 
devuelva el vuelto a dar.

```python
```

### 20 - Reforma monetaria (bonus)

Tras ver los problemas que trajo el diseñar un algoritmo para calcular vueltos, los habitantes 
de  Pharloom decidieron que era hora de una reforma monetaria. Oyeron que en el reino 
vecino  de  Verdania  tenían  un  sistema  basado  en  hojas  de  lirio  místico,  que  tenía  la 
particularidad de que, debido a los valores que tenía cada hoja, el algoritmo greedy para 
calcular  vuelto  devolvía  siempre  el  vuelto  más  eficiente  en  cuanto  a  cantidad  de  hojas. 
Lamentablemente, este sistema quedó en el olvido junto con el reino de Verdania. Encontrar 
una base monetaria que tenga esta propiedad y demostrarlo.

```python
```