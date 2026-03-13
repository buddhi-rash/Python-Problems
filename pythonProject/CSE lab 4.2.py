# Taking the input number
num = int(input("Input number: "))

# Check if the input is valid or not and print invalid input if invalid
if num < 2:
    print("Invalid Input")

# continue if valid
else:
    # declare a variable to count the abundant numbers in between
    ab_count = 0

    # check whether the considering number(i) is abundant or not

    # iterate through all the numbers between 2 and n inclusively
    for i in range(2, num + 1):

        # declare a variable to calculate the sum of factorials and assign it to 1 because 1 is always a factor
        factor_sum = 1

        # iterate from 2 to num//2 to find all the divisors except number itself
        for j in range(2, i // 2 + 1):
            if i % j == 0:
                factor_sum += j

        # check if the sum of factorials is greater than the number itself
        if factor_sum > i:
            ab_count += 1

    # print the count of abundant numbers in between
    print("Number of abundant numbers from 1 to {} is {}".format(num, ab_count))