drug = "Paracetamol"
dose_mg = 1000
times_per_day = 3
total = dose_mg * times_per_day
print(f"{drug} total daily dose: {total} mg")
if total > 4000:
    print("WARNING: daily limit se zyada!")
else:
    print("Dose limit ke andar hai")
