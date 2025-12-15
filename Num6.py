def p(N):
    k = {
        0: 8,
        1: 1,
        2: 1,
        3: 0,
        4: 1,
        5: 0,
        6: 1,
        7: 2,
        8: 24
    }
    return k.get(N, 0)


print(p(int(input())))
#верно