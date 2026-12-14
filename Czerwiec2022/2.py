ilosc = 0
def Koduj(n):
    global ilosc
    ilosc+=1
    if n == 1:
        return ""
    else:
        k = n // 2
        if k % 2 == 0:
            return Koduj(k) + 'A'
        else:
            return 'B'+Koduj(k)

# print(ilosc)
# print(Koduj(12))
# print(Koduj(33))
# print(Koduj(158))