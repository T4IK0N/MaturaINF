ilosc = 0
def iloczyn(x, y):
    global ilosc
    if y == 1:
        return x
    else:
        k = y // 2
        z = iloczyn(x, k)
        if y % 2 == 0:
            ilosc += 1
            print("ilosc", ilosc)
            return z+z
        else:
            ilosc += 2
            print("ilosc", ilosc)
            return x+z+z

print(iloczyn(112, 112))
print(ilosc)