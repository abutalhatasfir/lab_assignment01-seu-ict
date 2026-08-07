n = int(input("Enter a positive number to sum divisors: "))
sum = 0
if n >= 0:
    for i in range(1,n+1):
        if n%i==0:
            sum += i

    print(f"The sum of all the divisors is: {sum}")
else:
    print("Invalid input. Please enter a positive integer.")
