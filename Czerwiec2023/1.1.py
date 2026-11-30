ilosc = 0
def iloczyn(x, y):
    global ilosc
    if y == 1:
        return x
    else:
        k = y // 2
        ilosc+=1
        print("ilosc", ilosc)
        print("x, k:", x, k)
        z = iloczyn(x, k)
        print("k, z:", k, z)
        if y % 2 == 0:
            return z+z
        else:
            return x+z+z

print(iloczyn(9, 11))
print("\n\n")
print(iloczyn(10, 45))