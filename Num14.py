import math

def sieve_of_eratosthenes(limit):
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False

    for p in range(2, int(math.sqrt(limit)) + 1):
        if is_prime[p]:
            for i in range(p * p, limit + 1, p):
                is_prime[i] = False

    return is_prime

def count_digit(n, m):
    s = str(n)
    m_char = str(m)
    return s.count(m_char)

def is_prime(n, is_prime_array):
    if n < len(is_prime_array):
        return is_prime_array[n]

    if n <= 1: return False
    if n <= 3: return True
    if n % 2 == 0 or n % 3 == 0: return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def solve():
    data = list(map(int, input().split()))
    X = data[0]
    M = data[1]

    LIMIT_SMALL = 20000

    is_prime_small = sieve_of_eratosthenes(LIMIT_SMALL)

    valid_primes_small = []
    for p in range(2, LIMIT_SMALL + 1):
        if is_prime_small[p] and count_digit(p, M) == 1:
            valid_primes_small.append(p)

    found_numbers = set()

    for P1 in valid_primes_small:

        P2_start = X // P1
        if X % P1 != 0:
            P2_start += 1

        if P2_start < P1:
            P2_start = P1

        P2_limit = (X + 100000) // P1

        P2 = P2_start

        while P2 <= P2_limit and len(found_numbers) < 10:

            if is_prime(P2, is_prime_small):
                if count_digit(P2, M) == 1:
                    N = P1 * P2
                    if N > X:
                        found_numbers.add(N)

            P2 += 1

            if P2 > 2000000:
                break

    sorted_numbers = sorted(list(found_numbers))

    print(*(sorted_numbers[:5]))

solve()