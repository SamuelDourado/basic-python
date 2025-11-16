import json

input1: str = '{"street": "Main St", "city": "New York", "country": "USA"}'
# input1: str = '{"street": "Main St", "country": "USA"}'

address: dict = json.loads(input1)

print(f"City: {address.get('city', 'Unknown')}")