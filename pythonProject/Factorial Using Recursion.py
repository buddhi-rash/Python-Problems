# Factorial Using Recursion


# defining a factorial function
def factorial(num):
    if num == 1:
        return num
    else:
        return num * factorial(num - 1)


try:
    num = int(input("Enter Factorial Number: "))
    print(factorial(num))

except ValueError:
    print("Enter An Integer")

except RecursionError:
    print("Enter Valid Integer")