with open("materialy/liczby.txt") as f:
    lines = [line.strip() for line in f.readlines()]

    ilosc=0
    for line in lines:
        zero_count = line.count("0")
        one_count = line.count("1")
        if zero_count > one_count:
            ilosc+=1
    print(ilosc)