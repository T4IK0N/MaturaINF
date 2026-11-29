with open("materialy/dane.txt") as f:
    lines = "".join(f.readlines())
    ilosc = 0
    i = 1
    while i < len(lines)-1:
        if lines[i].isnumeric() and lines[i+1].isnumeric():
            if int(lines[i] + lines[i+1]) == 50 and not lines[i-1].isnumeric():
                for j in range(i+2, len(lines)-1):
                    if not lines[j].isnumeric():
                        i = j-1
                        break
                ilosc += 1
        i+=1
    print(ilosc)