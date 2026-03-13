letter = input()

if letter.islower():
    letter = letter.upper()

asc = ord(letter)


for a in range(65, asc+1):
    row = ""
    row += " "*(asc - a)

    for b in range(65, a+1):
        row += chr(b)
    for b in range(a-1, 64, -1):
        row += chr(b)
        
    row += " " * (asc -a)

    print(row)

for a in range(asc, 64, -1):
    row = ""
    row += " " * (asc - a + 1)

    for b in range(65, a):
        row += chr(b)
    for b in range(a-2, 64, -1):
        row += chr(b)

    row += " " * (asc - a+ 1)
    print(row)
