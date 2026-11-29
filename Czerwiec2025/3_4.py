with open("materialy/dane.txt") as f:
    lines = "".join(f.readlines())
    numery = []
    i = 1
    while i < len(lines)-9:
        if lines[i].isnumeric() and not lines[i-1].isnumeric() and not lines[i+9].isnumeric():
            numer = ""
            zatrzymaj = False
            for j in range(i, i+9):
                if not lines[j].isnumeric():
                    zatrzymaj = True
            if not zatrzymaj:
                for j in range(i, i+9):
                    numer+=lines[j]
            numery.append(numer)
        i+=1

    numery_lista = []
    for numer in numery:
        if numer != "":
            numery_lista.append(numer)
    numery = numery_lista

    najmniejsza_ilosc = 100000
    najmniejsze_numery = []
    for numer in numery:
        ilosc = 0
        for cyfra in range(0, 10):
            if str(cyfra) in list(numer):
                ilosc+=1
        if ilosc < najmniejsza_ilosc:
            najmniejsza_ilosc = ilosc

    for numer in numery:
        ilosc = 0
        for cyfra in range(0, 10):
            if str(cyfra) in list(numer):
                ilosc+=1
        if ilosc == najmniejsza_ilosc:
            najmniejsze_numery.append(numer)

    print(najmniejsza_ilosc, " ".join(najmniejsze_numery))