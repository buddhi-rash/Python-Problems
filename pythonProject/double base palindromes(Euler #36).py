def convert(n, k):
    con = ""
    while n > 0:
        con = str(n % k) + con
        n //= k

    return con


def ispalindrome(n):
    if n == n[::-1]:
        return True
    return False


n, k = list(map(int, input().split()))

palindrome = []

for i in range(1, n):
    if ispalindrome(str(i)) and ispalindrome(convert(i, k)):
        palindrome.append(i)

print(sum(palindrome))