data = list(map(int, input().split()))
A = data[0]
B = data[1]
def find_digit_position(A, B):

    E = (2**150 + 2**20) - (2**80 + 2**15)

    position = 0
    current_number = E

    if current_number == 0 and B == 0:
        return 0

    while current_number > 0:
        digit = current_number % A

        if digit == B:
            return position

        current_number //= A
        position += 1

    return None

result = find_digit_position(A, B)

if result is not None:
    print(result)