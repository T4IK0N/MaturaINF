k = 123456

# algorytm 1
k1 = k
liczba_cyfr = 0
while k1 > 0:
    k1//=10
    liczba_cyfr+=1
podzielnik = liczba_cyfr//2
i = 0
a = 0
k2 = k
while i < podzielnik:
    a = k2 // 10
    k2 //= 10
    i+=1
i = 0
x = 0
while i < podzielnik:
    x *= 10
    x += k % 10
    k//=10
    i+=1
i = 0
b = 0
while i < podzielnik:
    b *= 10
    b += x % 10
    x //= 10
    i += 1

# algorytm 2
liczba_cyfr = 0
k1 = k
while k1 > 0:
    liczba_cyfr += 1
    k1//=10

liczba_zer = 1
i = 0
while i < liczba_cyfr/2:
    liczba_zer *= 10
    i+=1

a = k // liczba_zer
b = k % liczba_zer