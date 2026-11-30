ilosc = 0
def czy_mniejszy(n, s, k1, k2):
    global ilosc
    i = k1-1
    j = k2-1
    while i<n and j<n:
        if s[i] == s[j]:
            ilosc += 1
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

print(czy_mniejszy(10, "aaaaaaaaaa", 2, 5))
print(ilosc)