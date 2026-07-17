#

# * Convert Python -> JSON
import json

# student = {"name": "Ali", "age": 20}

# json_data = json.dumps(student)
# print(json_data)

# * Convert JSON -> Python

# data = '{"name": "Ali", "age": 20}'
#
# student_converted = json.loads(data)
# print(student_converted)
# print(type(student_converted))

# * Save JSON to a file

# student = {"name": "Ali", "age": 20}

# with open("student.json", "w") as file:
#     json.dump(student, file, indent=4)

# * Load JSON Data from a file

# with open("student.json") as file:
#     student = json.load(file)

# print(student)

# ^ Real World Example

import requests

response = requests.get("https://fakestoreapi.com/products/")

data = response.json()

with open("json-data.json", "w") as file:
    json.dump(data, file, indent=4)
