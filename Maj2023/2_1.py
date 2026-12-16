def algorytm(n):
    b = 1
    poprzednia = n%2
    n = n//2
    while n > 0:
        if n%2 != poprzednia:
            b+=1
            poprzednia=n%2
        n//=2
    return b