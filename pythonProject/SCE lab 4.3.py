# Taking the input string and base
message = input("Enter message: ")
base = int(input("Enter base: "))

# declare a string variable for encrypted message
encrypted = ""

# iterate through letters in the given message
for letter in message:

    # take the ascii values of each letter
    asc = ord(letter)

    # declare a string variable for base converted ascii value
    base_convert = ""

    # converting the ascii value to the given base
    while asc > 0:
        base_convert = str(asc % base) + base_convert
        asc //= base
    encrypted += base_convert

# print the encrypted message
print(encrypted)