from typing import List
import json

input1: str = '[{"name": "pen", "category": "office"}, {"name": "cup", "category": "kitchen"}, {"name": "paper", "category": "office"}]'

items: List[dict] = json.loads(input1)
category_counts: dict = {}

for iten in items:
    if iten['category'] in category_counts:
        category_counts[iten['category']] += 1
    else: 
        category_counts.setdefault(iten['category'], 1)

for key, value in category_counts.items():
    print(f"{key}: {value}")