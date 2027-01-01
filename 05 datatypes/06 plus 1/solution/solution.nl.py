def plus_een(cijfers):
    getal = 0
    n = len(cijfers)
    for i in range(n):
        getal += cijfers[n - i - 1] * 10**i
    
    getal += 1
    nieuw = []
    while getal > 0:
        e = getal % 10
        getal //= 10
        nieuw = [e] + nieuw
    
    return nieuw
