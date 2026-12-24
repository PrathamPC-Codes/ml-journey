import csv
from crcl import crcl
with open("kidney_patients.csv") as file:
     for row in csv.DictReader(file):
        answer = crcl(int(row["age"]), int(row["weight_kg"]), float(row["creatinine"]), row["sex"])
        if answer < 30:
            print(row["patient_id"], round(answer, 1))