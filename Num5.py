N = int(input())
results = []
for t in range(100):
    num = 12340058 + 100 * t
    if num % N == 0:
        results.append(str(num))
print(" ".join(results))
#верно