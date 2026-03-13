message = input()
letters = list(set(message))
letters.sort()
letters.remove(" ")
swapped_list = []

l, r = 0, len(letters)-1

while l < len(letters):
    swapped_list.append(letters[r])
    r -= 1
    l += 1

encrypted = ""
pairs = {}
for i in range(len(letters)):
    pairs[letters[i]] = swapped_list[i]

for char in message:
    if char in pairs:
        encrypted += pairs[char]
    else:
        encrypted += char

print(encrypted)


