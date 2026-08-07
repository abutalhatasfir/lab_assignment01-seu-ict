marks = int(input("Enter your marks: "))

if marks >= 80:
    print("Your GPA: A+ 4.00")
elif marks >= 75:
    print("Your GPA: A 3.75")
elif marks >= 70:
    print("Your GPA: A- 3.50")
elif marks >= 65:
    print("Your GPA: B+ 3.25")
elif marks >= 60:
    print("Your GPA: B 3.00")
elif marks >= 55:
    print("Your GPA: B- 2.75")
elif marks >= 50:
    print("Your GPA: C 2.50")
elif marks >= 45:
    print("Your GPA: D 2.00")
else:
    print("Your GPA: F 0.00")