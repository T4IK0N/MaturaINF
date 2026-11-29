with open("materialy/dane.txt") as f:
    lines = "".join(f.readlines())
    numery = []
    i = 1
    while i < len(lines)-9:
        if lines[i].isnumeric() and int(lines[i]) == 5 and not lines[i-1].isnumeric() and not lines[i+9].isnumeric():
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

    for numer in numery:
        if numer != "":
            print(numer)