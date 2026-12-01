def ilosc_anagramow(liczba):
    zero_count = liczba.count("0")
    one_count = liczba.count("1")-1
    n = len(liczba)-1
    ilosc = 1

    while zero_count > 0 and one_count > 0:
        ilosc *= n
        n-=1
        one_count-=1
        zero_count-=1

    return ilosc

with open("materialy/anagram.txt") as f:
    lines = [line.strip() for line in f.readlines()]
    najwieksza_ilosc_anagramow = 0
    anagramy_tablica = []
    for line in lines:
        if len(line) == 8:
            if ilosc_anagramow(line) > najwieksza_ilosc_anagramow:
                najwieksza_ilosc_anagramow = ilosc_anagramow(line)
        if len(line) == 8:
            if ilosc_anagramow(line) == najwieksza_ilosc_anagramow:
                anagramy_tablica.append(line)
    print("\n".join(anagramy_tablica))