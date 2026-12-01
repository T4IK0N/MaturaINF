with open("materialy/anagram.txt") as f:
    lines_binarnie = [line.strip() for line in f.readlines()]
    lines = []
    for line in lines_binarnie:
        lines.append(int(line, 2))

    ilosc = 0
    for line in lines:
        if str(line).count("0") == 0:
            ilosc+=1
    print(ilosc)

    liczba = ""
    najwieksza_suma = 0
    for line in lines:
        line_oryginal = line
        line = "".join(set(str(line)))
        suma = 0
        for char in line:
            suma += int(char)
        if suma > najwieksza_suma:
            najwieksza_suma = suma
            liczba = line_oryginal
    print(liczba)