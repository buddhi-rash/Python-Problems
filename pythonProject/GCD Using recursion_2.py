#GCD Using Recursion

def gcd(x, y):
    if x > y:
        d = gcd(x-y, y)
    elif y > x:
        d = gcd(x, y-x)
    else:
        d = x
    return d

num = input().split()
x, y = int(num[0]), int(num[1])

print(gcd(x, y))