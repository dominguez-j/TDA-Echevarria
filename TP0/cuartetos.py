import time

def es_primo(n, primos):
    for p in primos:
        if n % p == 0:
            return False
    return True

def prog():
    t1=time.time()
    primos = [2,3,5,7]
    for i in range (11,1000000,10):
        if not es_primo(i, primos):
            continue
        primos.append(i)
        if not es_primo(i+2, primos):
            continue
        primos.append(i+2)
        if not es_primo(i+6, primos):
            continue
        primos.append(i+6)
        if not es_primo(i+8, primos):
            continue
        primos.append(i+8)
        print (i, i+2, i+6,i+8)
    t2=time.time()
    print(t2-t1)
    
   
prog()