import json

input1: str = '{"name": "Alex Smith", "age": 30}'

person: dict = json.loads(input1)

print(f"Name: {person['name']}, Age: {person['age']}")

