n = int(input("Enter a positive number to check divisors: "))
count = 0
if n >= 0:
    for i in range(1,n+1):
        if n%i==0:
            count += 1
    print(f"Total divisors: {count}")
else:
    print("Invalid input. Please enter a positive integer.")
