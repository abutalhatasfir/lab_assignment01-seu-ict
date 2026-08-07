year = int(input("Enter the year: "))

if (year%400==0):
    print(f"The year {year} is a Leap Year")
elif year%4==0:
    if year%100==0:
        print(f"The year {year} is Not a Leap Year")
    else:
        print(f"The year {year} is a Leap Year")
else:
    print(f"The year {year} is Not a Leap Year")