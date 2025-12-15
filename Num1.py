n = int(input())

if n == 0:
    p = 0
else:
    p = 1
    s = str(abs(n))
    for c in s:
        p *= int(c)

print(p)
#верно