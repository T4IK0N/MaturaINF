with open("materialy/liczby.txt") as f:
    lines = [line.strip() for line in f.readlines()]

    najmniejsza, najwieksza = "1000000000000000000000000", "0"
    najmniejsza_index, najwieksza_index = 0, 0

    for index, line in enumerate(lines):
        if int(line) > int(najwieksza):
            najwieksza = line
            najwieksza_index = index
        if int(line) < int(najmniejsza):
            najmniejsza = line
            najmniejsza_index = index
    print(najmniejsza_index+1)
    print(najwieksza_index+1)