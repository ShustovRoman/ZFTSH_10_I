import math

def sieve_of_eratosthenes(limit):
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False

    for p in range(2, int(math.sqrt(limit)) + 1):
        if is_prime[p]:
            for i in range(p * p, limit + 1, p):
                is_prime[i] = False

    return [p for p in range(2, limit + 1) if is_prime[p]]

def count_digit(n, m):
    s = str(n)
    m_char = str(m)
    return s.count(m_char)
def solve():
    # Чтение X и M
    data = list(map(int, input().split()))
    X = data[0]
    M = data[1]
    P_MAX = 10000

    all_primes = sieve_of_eratosthenes(P_MAX)

    valid_primes = []
    for p in all_primes:
        if count_digit(p, M) == 1:
            valid_primes.append(p)

    found_numbers = set()

    for i in range(len(valid_primes)):
        P1 = valid_primes[i]
        for j in range(i, len(valid_primes)):
            P2 = valid_primes[j]
            N = P1 * P2
            if N > X and len(found_numbers) >= 5 and N > sorted(list(found_numbers))[-1] + P1:
                break

            if N > X:
                found_numbers.add(N)

    sorted_numbers = sorted(list(found_numbers))

    print(*(sorted_numbers[:5]))

solve()