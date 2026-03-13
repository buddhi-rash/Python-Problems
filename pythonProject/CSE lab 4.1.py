import math  # import math library to access sqrt method

# Taking integer inputs from a while True loop
while True:
    num = int(input())

    # Break the infinite loop if negative value is entered
    if num < 0:
        break

    # declare a isprime variable as true assuming the given input is a prime value
    isprime = True

    # Check whether the given input is 0 or 1 and assign a isprime variable as false
    if num == 0 or num == 1:
        isprime = False

    # Check whether the number is prime or a not
    else:
        # check if the input is a even number
        if num % 2 == 0 and num != 2:
            isprime = False
        else:
            # check whether if are there any factors of the input lesser than the floor of the squareroot of the input
            for i in range(3, int(math.sqrt(num)) + 1, 2):
                if num % i == 0:
                    isprime = False
    print("prime") if isprime else print("non-prime")