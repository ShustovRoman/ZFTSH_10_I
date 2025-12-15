a, b = map(int, input().split())

if b < 2:
    print(0)
else:
    n = b
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False

    p = 2
    while p * p <= n:
        if is_prime[p]:
            for i in range(p * p, n + 1, p):
                is_prime[i] = False
        p += 1

    count = 0
    start = max(2, a)

    for i in range(start, b + 1):
        if is_prime[i]:
            count += 1

    print(count)
    #верно