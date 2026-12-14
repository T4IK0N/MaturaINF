def SumaKwCyfr(n):
    suma = 0
    while n > 0:
        n_mod = n%10
        suma+=n_mod*n_mod
        n//=10
    return suma

print(SumaKwCyfr(42))