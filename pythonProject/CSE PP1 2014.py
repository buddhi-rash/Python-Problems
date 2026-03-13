def separate(integer):
    number = str(integer)
    digits = [[int(i) for i in number],
              [int(number[:2]),int(number[2:])],
              [int(number[0]),int(number[1:3]),int(number[3])],
              [int(number[0]),int(number[1]),int(number[2:])],
              [int(number[:2]), int(number[2]), int(number[3])]
              ]

    return digits

def encode(digits):
    code = ""
    for digit in digits:
        if digit > 26:
            return
        code += chr(96+digit)
    return code

try:
    num = int(input())
    digits = separate(num)
    code_list = []

    for digit in digits:
        if encode(digit):
            code_list.append(encode(digit))

    print(code_list,len(code_list))

except Exception:
    print("Enter a valid 4 digit number")