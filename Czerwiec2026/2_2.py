def funkcja(n, T):
    k = n-1
    while k > 0:
        czy_podobne = True
        i = 0
        while i < k:
            if T[i] != T[n-k + i]:
                czy_podobne = False
            i += 1
        if czy_podobne:
            return k
        k -= 1
    return 0


print(funkcja(7, [1, 2, 1, 1, 2, 1, 1]))
print(funkcja(10, [3,5,3,5,3,5,3,5,3,5]))

# algorytm do przepisania na kartke
"""
k = n-1
while k > 0:
    czy_podobne = True
    i = 0
    while i < k:
        if T[i] != T[n-k + i]:
            czy_podobne = False
        i += 1
    if czy_podobne == False:
        k -= 1
"""