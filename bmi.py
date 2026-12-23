def bmi(weight_kg, height_m):
    result = weight_kg / height_m ** 2
    return result
print(round(bmi(80, 2), 1))
print(round(bmi(90, 1.8), 2))