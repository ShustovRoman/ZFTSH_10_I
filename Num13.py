def find_numbers(a, b):
    sieve = [True] * (b + 1)
    sieve[0] = sieve[1] = False

    for i in range(2, int(b**0.5) + 1):
        if sieve[i]:
            for j in range(i*i, b + 1, i):
                sieve[j] = False

    primes = [i for i, flag in enumerate(sieve) if flag]

    cnt = 0
    mx = 0
    n = len(primes)

    for i in range(n):
        p = primes[i]
        if p * p * p > b:
            break
        for j in range(i + 1, n):
            q = primes[j]
            if p * q * q > b:
                break
            for k in range(j + 1, n):
                r = primes[k]
                num = p * q * r
                if num > b:
                    break
                if a <= num <= b:
                    cnt += 1
                    mx = max(mx, num)

    return cnt, mx

x, y = map(int, input().split())
result1, result2 = find_numbers(x, y)
print(result1, result2)