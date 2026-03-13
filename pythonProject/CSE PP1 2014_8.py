def is_palindrome(num):
    string = str(num)
    return True if string == string[::-1] else False



while True:

    num = int(input())

    if num == -1:
        break
        
    calc = 0
    after_cal = num
    while not is_palindrome(after_cal):
        after_cal += int(str(after_cal)[::-1])
        calc += 1

    print(calc)