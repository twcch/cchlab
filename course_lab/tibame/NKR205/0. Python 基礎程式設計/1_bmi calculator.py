BMI_CATEGORIES = [
    (18.5, 'Underweight'),
    (24, 'Normal range'),
    (27, 'Overweight'),
    (30, 'Mild obesity (Class I)'),
    (35, 'Moderate obesity (Class II)'),
    (float('inf'), 'Severe obesity (Class III)')
]

height = float(input('Please Enter your height (cm): '))
weight = float(input('Please Enter your weight (kg): '))

# bmi = weight (kg) / height (m)^2
bmi = weight / ((height / 100) ** 2)

category = ''
for limit, label in BMI_CATEGORIES:
    if bmi < limit:
        category = label
        break

print(f'Your BMI is {bmi:.2f}, {category} !!')
