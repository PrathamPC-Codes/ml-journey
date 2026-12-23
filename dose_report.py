import csv
def daily_dose(dose_mg, times_per_day):
    toatl = dose_mg *times_per_day
    return toatl
with open("patients.csv") as file:
    for row in csv.DictReader(file):
        daily = daily_dose(int(row["dose_mg"]), int(row["times_per_day"]))
        weekly = daily *7
        monthly = daily * 30
        yearly = daily * 365
        print(row["patient_id"], row["drug"], weekly, monthly, yearly)
        if daily >= 2000:
            print(row["patient_id"], row["drug"], daily)