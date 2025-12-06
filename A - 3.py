def fact(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n*fact(n-1)
    
n=int(input("Enter a number: "))
if n<0:
    print("Factorial for negative numbers does not exist.")
else:
    print("The factorial of",n,"is",fact(n))