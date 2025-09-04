#define the function
def factorial(n):
    if n<0:
        return("invalid entry")
    
    elif n == 1 or n==0:
        return(1)
    
    #recursion
    return(n*factorial(n-1))   #5*4*3*2*1=120
n=int(input("Enter your number: "))
factorial_=factorial(n) #calling a function
try:
    print("%d!= %d" %(n,factorial_))
except:
    print(factorial_)