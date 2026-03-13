def separate(string):
    mid = len(string) // 2
    if len(string) % 2 == 0:
        return [string[:mid], string[mid:]]
    else:
        return [string[:mid],string[mid+1:]]

def is_lindrome(string_list):
    set1 = set(string_list[0])
    set2 = set(string_list[1])

    if set1 != set2:
        return False

    for element in set1:
        if string_list[0].count(element) != string_list[1].count(element):
            return False
    return True

while True:
    phrase = input()

    if phrase == "0":
        break

    print("Yes" if is_lindrome(separate(phrase)) else "No")

