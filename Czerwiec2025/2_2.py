def ciecie(k: int):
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

    x = 0
    i = 0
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

    return a, b

def nwd(a, b):
    while b != 0:
        if a > b:
            a -= b
        else:
            b -= a
    return a

with open("materialy/liczby1.txt", "r") as f:
    lines = [line.strip() for line in f.readlines()]
    ilosc=0
    for line in lines:
        a, b = ciecie(int(line))
        if nwd(a, b) == 1:
            ilosc+=1
    print(ilosc)