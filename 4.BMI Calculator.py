wt = float(input("Enter your weight in kg: "))
ht = float(input("Enter your height in cm: "))

bmi = wt / (ht/100 * ht/100)
bmi = round(bmi, 2)
print(bmi, "is the your BMI")

if bmi <= 18.5 and bmi <= 0:
    print("Underweight : You should eat more nutritious food.")
elif bmi > 18.5 and bmi <= 25:
    print("Normal : Great! Maintain your current lifestyle.")
elif bmi > 25 and bmi < 30:
    print("Overweight : Try regular exercise and a balanced diet.")
else:
    print("Obese: Consult a doctor and follow a healthy plan.")