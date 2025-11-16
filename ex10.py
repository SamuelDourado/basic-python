from typing import List
import json

input1: str = '[{"a": 10, "b": 3}, {"a": 2, "b": 4}]'

pairs: List[dict] = json.loads(input1)

for pair in pairs:
    print(f"{pair['a']} % {pair['b']} = {pair['a'] % pair['b']}, {pair['a']} ** {pair['b']} = {pair['a'] ** pair['b']}")