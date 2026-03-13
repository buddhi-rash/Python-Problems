def breakdown(s,k):
    divisions = []
    for i in range(k,len(s)+1,k):
        divisions.append(s[i-k:i])

    return divisions
def substring(s):
    occurence = []
    substr = ""
    for let in s:
        if let in occurence:
            continue
        occurence.append(let)
        substr += let

    return substr

input_string = input()
k = int(input())

subdivisions = breakdown(input_string,k)
subsequences = []
for strings in subdivisions:
    subsequences.append(substring(strings))

print(*subsequences)