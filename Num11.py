def get_three_largest_divisors(N):
    small_divisors = []
    limit = int(N**0.5)
    for d in range(2, limit + 1):
        if N % d == 0:
            small_divisors.append(d)

    all_divisors = []
    for d in small_divisors:
        all_divisors.append(d)
        other_d = N // d
        if other_d != d:
            all_divisors.append(other_d)

    unique_divisors = sorted(list(set(all_divisors)))

    if len(unique_divisors) < 3:
        return []
    else:
        return unique_divisors[-3:]

def check_non_decreasing(number):
    s = str(number)
    if len(s) <= 1:
        return True

    for i in range(len(s) - 1):
        if s[i] > s[i+1]:
            return False
    return True

def solve():
    M = int(input())
    N = M + 1
    found_S_values = []
    target_count = 5

    while len(found_S_values) < target_count:

        largest_divisors = get_three_largest_divisors(N)

        S_N = 0

        if len(largest_divisors) == 3:
            S_N = sum(largest_divisors)

            if check_non_decreasing(S_N):
                found_S_values.append(S_N)

        N += 1

    print(*(found_S_values))

solve()