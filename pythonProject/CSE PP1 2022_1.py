keys = [" ", ".", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]

sentence = input()
previous = None

total_time = 0

for char in sentence:
    for i in range(len(keys)):
        if char in keys[i]:
            index = i
            times = keys[i].index(char)

            if index == previous:
                total_time += 0.7 + 0.2 * (times + 1)
            else:
                total_time += 0.4 + 0.2 * (times + 1)

            previous = index
total_time -= 0.4

print("{:.1f}".format(total_time))
