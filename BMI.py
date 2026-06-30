weight = float(input("Enter your weight: "))
height = float(input("Enter your height: "))
bmi = lambda weight, height: weight / height 
result = bmi(weight, height)
print("BMI =", result)
if result < 18.5:
    print("Underweight")
elif result <= 24.9:
    print("Healthy")
else:
    print("Overweight")