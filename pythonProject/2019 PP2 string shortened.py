def shortened(s):
    prev_seen = s[0]
    i = 1
    shortened_string = s[0]
    while i < len(s):
        while i < len(s) and s[i] == prev_seen:
            i += 1

        if i >= len(s):
            continue
        prev_seen = s[i]
        shortened_string += s[i]

    return shortened_string

def get_char(s,n):
    if n > len(s):
        return "Positin out of range"
    return s[n-1]

string = input()
k = int(input())

print(shortened(string))
print(get_char(shortened(string),k))