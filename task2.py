import csv
with open("students.csv", newline="") as file:
    cvs_file=csv.DictReader(file)
    for lines in cvs_file:
        print(lines)