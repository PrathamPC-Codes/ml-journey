import csv

senior = []

with open("day6_patients.csv") as file:
    for row in csv.DictReader(file):
        if int(row["age"]) > 60:
            senior.append(row["patient_id"])

print(len(senior))
print(senior[0])
print(senior[1])