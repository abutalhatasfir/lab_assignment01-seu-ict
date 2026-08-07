num = int(input("Enter a three digit number: "))

c = num%10
b = (num//10)%10
a = (num//10)//10

if a**3+b**3+c**3==num:
    print("The number is an Armstrong number.")
else:
    print("The number is not an Armstrong number.")