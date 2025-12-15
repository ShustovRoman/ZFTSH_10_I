def convert(n):
    if n == 0:
        return 'a'

    res = ""
    base = 26

    while n > 0:
        remainder = n % base
        n = n // base
        char = chr(ord('a') + remainder)
        res = char + res

    return res

n = int(input())
print(convert(n))
#верно