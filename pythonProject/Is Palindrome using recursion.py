'''checking for palindrome using recursion'''


def is_palindrome(s):
    n = len(s)
    if n == 0 or n == 1:
        return True
    if s[0] == s[-1]:
        return is_palindrome(s[1:-1])
    else:
        return False

