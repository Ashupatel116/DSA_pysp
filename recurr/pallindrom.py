# program to check the given string is pallindrom or not using recursion 

def isPallindrome(s):
    if len(s) == 0 :
        return "Pallindrome"
    elif s[0] != s[-1]:
        return "Not Pallindrome"
    else :
        return isPallindrome(s[1:-1])
print(isPallindrome("m"))