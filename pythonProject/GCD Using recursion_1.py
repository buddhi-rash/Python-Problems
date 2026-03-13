#GCD Using Recursion

def gcd(n_1, n_2,d):
    if n_1 % d == 0 and n_2 % d == 0:
        return d
    else:
        return gcd(n_1,n_2,d-1)


n_1 = int(input("Enter number 1: "))
n_2 = int(input("Enter number 2: "))
if n_1 > n_2:
    d = n_2
else:
    d = n_1
print(gcd(n_1, n_2, d))