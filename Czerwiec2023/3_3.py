with open("materialy/anagram.txt") as f:
    lines = [line.strip() for line in f.readlines()]
    najwieksza_wartosc = 0
    for i in range(len(lines)-1):
        wartosc = abs(int(lines[i], 2) - int(lines[i+1], 2))
        if wartosc > najwieksza_wartosc:
            najwieksza_wartosc = wartosc

    print(bin(najwieksza_wartosc))