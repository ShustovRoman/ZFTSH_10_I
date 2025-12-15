import math

def gcd(a, b):
    return math.gcd(a, b)

def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)

def sum_of_divisors(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1

    sum_div = 1 + n
    limit = int(n**0.5)

    for i in range(2, limit + 1):
        if n % i == 0:
            sum_div += i
            other_divisor = n // i
            if other_divisor != i:
                sum_div += other_divisor

    return sum_div

def check_mask(N_str):
    s = N_str
    L = len(s)

    if L < 5 or s[0] == '0' or s[1] != '6' or s[-1] != '6':
        return False

    first_inner_6_found = -1
    for i in range(2, L):
        if s[i] == '6':
            first_inner_6_found = i
            break

    if first_inner_6_found == -1:
        return False

    for j in range(first_inner_6_found, L - 2):
        if s[j] == '6':
            return True

    return False

def solve_mask_and_multiples():
    data = list(map(int, input().split()))

    A, B, C = data[0], data[1], data[2]

    target_lcm = lcm(lcm(A, B), C)

    found_count = 0
    results = []

    start_N = 16000

    if start_N % target_lcm != 0:
        N = start_N + (target_lcm - (start_N % target_lcm))
    else:
        N = start_N

    max_checks = 50000

    while found_count < 3 and max_checks > 0:

        N_str = str(N)

        if check_mask(N_str):
            S_N = sum_of_divisors(N)
            results.append((N, S_N))
            found_count += 1

        N += target_lcm
        max_checks -= 1

    for number, sum_div in results:
        print(f"{number} {sum_div}")

solve_mask_and_multiples()