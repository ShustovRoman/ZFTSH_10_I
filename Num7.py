def solve():
    line = input()
    A, B = map(int, line.split())
    count = 0
    for b in range(1, B):
        a = b * B - 5 * A
        if 0 <= a <= A - 1:
            count += 1
    print(count)
solve()