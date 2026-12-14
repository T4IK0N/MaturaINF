def SumaKwCyfr(n):
    suma = 0
    while n > 0:
        n_mod = n%10
        suma+=n_mod*n_mod
        n//=10
    return suma

def czy_nudna(n):
    k = 0
    T = []
    while n != 1:
        T.append(n)
        n = SumaKwCyfr(n)
        for i in range(0, k):
            if T[i] == n:
                return False
        k+=1
    return True

print(czy_nudna(82))