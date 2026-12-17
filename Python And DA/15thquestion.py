import json
import csv

students = [
    {"id": 1, "name": "Asha", "age": 21, "city": "Mumbai"},
    {"id": 2, "name": "Rahul", "age": 22, "city": "Pune"},
    {"id": 3, "name": "Meera", "age": 20, "city": "Nashik"}
]

# Create JSON file
with open("students.json", "w") as json_file:
    json.dump(students, json_file, indent=4)

print("JSON file created successfully!")
with open("students.csv", "w", newline="") as csv_file:

    fieldnames = ["id", "name", "age", "city"]

    writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(students)

print("CSV file created successfully!")