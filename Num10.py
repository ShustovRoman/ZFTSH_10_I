def solve_base_non_increasing_digits():
    N = int(input())
    sum_of_bases = 0
    for b in range(2, 11):

        current_N = N
        digits = []

        while current_N > 0:
            digit = current_N % b
            digits.append(digit)
            current_N //= b

        is_non_increasing = True

        for i in range(len(digits) - 1):
            if digits[i] > digits[i + 1]:
                is_non_increasing = False
                break

        if is_non_increasing:
            sum_of_bases += b

    return sum_of_bases

print(solve_base_non_increasing_digits())