def czy_mniejszy(n, s, k1, k2):
    i = k1
    j = k2
    while i<n and j<n:
        if s[i] == s[j]:
            i += 1
            j += 1
        else:
            if s[i] < s[j]:
                return True
            else:
                return False

    if j < n:
        return True
    else:
        return False

n = 11
s = "kalafiorowa"

# początek algorytmu
i = 0
T = [0] * n
while i < n:
    T[i] = i+1
    i+=1
i = 0
while i < n:
    j = 0
    while j < n-1:
        if czy_mniejszy(n, s, T[j+1]-1, T[j]-1):
            temp = T[j]
            T[j] = T[j+1]
            T[j+1] = temp
        j+=1
    i+=1
# koniec algorytmu
print(T)