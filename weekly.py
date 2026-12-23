def daily_dose(dose_mg, times_per_day):
    total = dose_mg * times_per_day
    return total
daily = daily_dose(1000, 5)
weekly = daily * 7
print(f"weekly dose: {weekly} mg")