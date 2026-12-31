# binary of a given number with the recursion 
# inp = 10 otp = 1010

 
n = 10
def binof(n):
    if n==0 :
        return 0  
    else :
        return  n%2 and binof(n//2)
print(binof(n))
      