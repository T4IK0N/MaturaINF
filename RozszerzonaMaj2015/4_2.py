with open("materialy/liczby.txt") as f:
    lines = [line.strip() for line in f.readlines()]

    ilosc_2 = 0
    ilosc_8 = 0
    for line in lines:
        if int(line) % 2 == 0:
            ilosc_2 += 1
        if int(line) % 8 == 0:
            ilosc_8 += 1
    print(ilosc_2, ilosc_8)