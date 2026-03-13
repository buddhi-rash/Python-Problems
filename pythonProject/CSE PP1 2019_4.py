def bouncy(num):
    digits = [int(i) for i in str(num)]
    i = 0
    while i < len(digits)-2 and digits[i] == digits[i+1]:
        i += 1

    if i == len(digits):
        return False

    type = 0
    if digits[i] < digits[i+1]:
        type = 1

    for i in range(1, len(digits)):
        if digits[i-1] < digits[i] and type == 0:
            return True
        elif digits[i-1] > digits[i] and type == 1:
            return True

    return False



start, end = map(int,input().split())
total = 0
for num in range(start,end+1):
    if bouncy(num):
        total += num

print(total)



