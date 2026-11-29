def ciecie(k: int, podzielnik: int):
    liczba_cyfr = 0
    k1 = k
    while k1 > 0:
        liczba_cyfr += 1
        k1 //= 10

    liczba_zer = 1 * 10**podzielnik

    a = k // liczba_zer
    b = k % liczba_zer

    return a, b

def najwiekszy_stopien_k(k: str):
    najwiekszy_stopien = 0
    for podzielnik in range(1, (len(k)*2)):
        k = int(k)
        k_kwadrat = int(k)**2
        a, b = ciecie(k_kwadrat, podzielnik)
        if a + b <= k:
            najwiekszy_stopien += 1
    return najwiekszy_stopien

with open("materialy/liczby2.txt", "r") as f:
    lines = [line.strip() for line in f.readlines()]
    najwiekszy_stopien = 0
    liczba = 0
    for line in lines:
        aktualny_stopien = najwiekszy_stopien_k(line)
        if aktualny_stopien > najwiekszy_stopien:
            najwiekszy_stopien = aktualny_stopien
            liczba = int(line)
    print(najwiekszy_stopien, liczba)