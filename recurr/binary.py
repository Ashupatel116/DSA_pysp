# binary of a given number with the recursion 
# inp = 10 otp = 1010

 
n = 10
def binof(n):
    if n>1 :
        binof(n//2)
    print (n%2, end ='')

      