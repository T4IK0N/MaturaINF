with open("materialy/anagram.txt") as f:
    lines = [line.strip() for line in f.readlines()]
    zrownowazone_ilosc, prawie_zrownowazone_ilosc = 0, 0
    for line in lines:
        zero_count = line.count("0")
        one_count = line.count("1")
        if zero_count == one_count:
            zrownowazone_ilosc += 1
        if abs(zero_count - one_count) == 1:
            prawie_zrownowazone_ilosc += 1
    print(zrownowazone_ilosc, prawie_zrownowazone_ilosc)