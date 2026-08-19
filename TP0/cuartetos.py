import time

def es_primo(n, primos):
    limite = n ** 0.5
    for p in primos:
        if p > limite:
            break
        if n % p == 0:
            return False
    primos.append(n)
    return True

def prog():
    t1=time.time()
    primos = [2,3,5,7]
    for i in range (11,1000000,10):
        cond1 = es_primo(i, primos)
        cond2 = es_primo(i+2, primos)
        cond3 = es_primo(i+6, primos)
        cond4 = es_primo(i+8, primos)
        if cond1 and cond2 and cond3 and cond4:
            print (i, i+2, i+6, i+8)
    t2=time.time()
    print(t2-t1)
   
prog()