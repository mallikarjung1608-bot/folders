'''
import csv
with open("Company_Data.csv", newline="") as file:
    cvs_file=csv.DictReader(file)
    for lines in cvs_file:
        print(lines)
        '''
import csv
with open(r"C:\\Users\\mallikarjun\\Documents\\New folder\\day6\\Company_Data.csv", newline="") as file:
    cvs_file=csv.DictReader(file)
    print(list(cvs_file)[0])
    for lines in cvs_file:
        print(lines)