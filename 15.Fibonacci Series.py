N = int(input("Enter the range for Fibonacci sequence: "))

a , b = 0, 1
if N <= 0:
    print("Please enter a positive integer.")
else:
    print("Fibonacci sequence: ")
    for i in range(N):
        print(a, end=" ")
        a = b
        b = a + b

print("\nThis is the end of the Fibonacci sequence.")