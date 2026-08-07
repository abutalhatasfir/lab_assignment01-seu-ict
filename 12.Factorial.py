n = int(input("Enter the number you want Factorial: "))
if n>0:
    fact = 1
    for i in range(1,n+1):
        fact *= i
    print(f"The Factorial of {n} is : {fact}")
else:
    print("Please enter a positive integer.")