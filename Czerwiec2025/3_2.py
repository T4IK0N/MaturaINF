with open("materialy/dane.txt") as f:
    lines = "".join(f.readlines())
    najwieksza_ilosc = 0
    najwieksza_cyfra = 0
    cyfra = 0
    while cyfra < 10:
        ilosc = lines.count(str(cyfra))
        if ilosc > najwieksza_ilosc:
            najwieksza_ilosc = ilosc
            najwieksza_cyfra = cyfra
        cyfra+=1

    print(najwieksza_cyfra, najwieksza_ilosc)