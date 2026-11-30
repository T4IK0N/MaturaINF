def czy_mniejszy(n, s, k1, k2):
    i = k1-1
    j = k2-1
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

f1 = open("materialy/DANE_M/slowa1.txt", "r")
f2 = open("materialy/DANE_M/slowa2.txt", "r")
f3 = open("materialy/DANE_M/slowa3.txt", "r")
slowa1 = [line.strip() for line in f1.readlines()]
slowa2 = [line.strip() for line in f2.readlines()]
slowa3 = [line.strip() for line in f3.readlines()]
print("TAK" if czy_mniejszy(int(slowa1[0]), slowa1[1], int(slowa1[2].split()[0]), int(slowa1[2].split()[1])) else "NIE")
print("TAK" if czy_mniejszy(int(slowa2[0]), slowa2[1], int(slowa2[2].split()[0]), int(slowa2[2].split()[1])) else "NIE")
print("TAK" if czy_mniejszy(int(slowa3[0]), slowa3[1], int(slowa3[2].split()[0]), int(slowa3[2].split()[1])) else "NIE")