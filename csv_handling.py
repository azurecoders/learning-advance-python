import csv

# * Read data from CSV

# with open("default.csv", "r") as file:
#     reader = csv.reader(file)

#     for row in reader:
#         print(row)

# * Write CSV

# with open("students.csv", "w") as file:
#     writer = csv.writer(file)

#     writer.writerow(["Name", "Age"])
#     writer.writerow(["Ali", 18])
#     writer.writerow(["Sara", 20])

# * Read Using DictReader

# with open("default.csv", "r") as file:
# reader = csv.DictReader(file)
#
# for row in reader:
# print(row["Name"], row["Age"], row["City"])

# * Write Using DictWriter

# with open("students.csv", "w", newline="") as file:
#     writer = csv.DictWriter(file, fieldnames=["Name", "Age"])

#     writer.writeheader()

#     writer.writerow({"Name": "Ahmed", "Age": 20})
#     writer.writerow({"Name": "Nadeem", "Age": 24})
