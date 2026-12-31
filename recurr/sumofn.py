# sum of digits in the number 
n = 80321 
def sumofdigi(n):
    if n==0 :
        return 0  
    else :
        return n%10 + sumofdigi(n//10)
print(sumofdigi(n))
      