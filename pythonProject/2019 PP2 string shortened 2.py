def shortened(s):
    i = 1
    shortened_string = s[0]
    while i < len(s):
        if s[i] != shortened_string[-1]:
            shortened_string += s[i]
        i += 1

    return shortened_string

def get_char(s,n):

    if n > len(s):
        return "Position out of range"
    return s[n-1]

string = input()
k = int(input())

print(shortened(string))
print(get_char(shortened(string),k))