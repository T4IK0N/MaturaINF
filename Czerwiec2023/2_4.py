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

def najmniejszy_sufiks(n, s):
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

    A = ""
    for k in range(T[0]-1, n):
        A+=s[k]

    return A

with open("materialy/DANE_M/slowa4.txt") as f:
    slowa = [line.strip() for line in f.readlines()]

    for slowo in slowa:
        print(najmniejszy_sufiks(int(slowo.split()[0]), slowo.split()[1]))