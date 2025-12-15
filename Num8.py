import sys

def base_to_dec(s, base, x_digit):
    decimal_value = 0
    power = 0
    s_substituted = s.replace('x', str(x_digit))

    for char in reversed(s_substituted):
        if '0' <= char <= '9':
            digit = int(char)
        elif 'A' <= char <= 'Z':
            digit = ord(char) - ord('A') + 10
        else:
            return -1

        if digit >= base:
            return -1

        decimal_value += digit * (base ** power)
        power += 1

    return decimal_value

def solve():
    line = sys.stdin.readline().strip()
    if not line:
        return
    A, B, C = map(int, line.split())

    operand1_str = "19x61"
    operand2_str = "3393x"
    rhs_str = "60x05"

    for x in range(10):
        dec1 = base_to_dec(operand1_str, A, x)
        dec2 = base_to_dec(operand2_str, B, x)
        dec_rhs = base_to_dec(rhs_str, C, x)

        if dec1 == -1 or dec2 == -1 or dec_rhs == -1:
            continue

        if dec1 + dec2 == dec_rhs:
            print(dec_rhs)
            return

solve()