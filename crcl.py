def crcl(age, weight_kg, creatinine):
    upar = (140 - age) * weight_kg
    neeche = 72 * creatinine
    result = upar / neeche
    return result
print(crcl(60, 72, 1.0))
print(crcl(60, 72, 2.0))
