def generate_sequence(number):

    digits = [int(i) for i in str(number)]

    product = 1
    for digit in digits:
        product *= digit

    sequence = []

    for digit in digits:
        sequence.append(product // digit)

    return sequence

try:
    while True:
        number = int(input())
        if number == -1:
            break
        print(*generate_sequence(number))

except Exception as e:
    print("Error occurred",e)