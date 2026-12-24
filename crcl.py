def crcl(age, weight_kg, creatinine, sex):
    upar = (140 - age) * weight_kg
    neeche = 72 * creatinine
    result = upar / neeche
    if sex == "F":
        result = result * 0.85
    return result
print(crcl(60, 72, 1.0, "M"))
print(crcl(60, 72, 1.0, "F"))
