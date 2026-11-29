def ostatnia(x):
    return int(str(x)[-1])

def dopisz(x):
    if x == 0:
        return 0
    return x*10

def skroc(x):
    if len(str(x)) == 1:
        return 0
    return x//10

ilosc = 0
def f(a, b):
    global ilosc
    # ilosc+=1
    if b == 0:
        return 0
    k = ostatnia(b)
    w = f(a, skroc(b))
    w = dopisz(w)
    while k > 0:
        w += a
        ilosc+=1
        k -= 1
    return w

# print(f(42, 2))
# print(f(4, 125))
# print(f(103, 104))
# print(f(987654321, 123456789), ilosc)
print(f(2024, 1000), ilosc)
print(f(2024, 1234), ilosc)