# split string
# cast str to int
from typing import List

input: str = "10 20 30 40"
notas: List[str] = input.split()

total: int = 0
average: float = 0

for nota in notas:
    total += int(nota)

print(f"Total: {total}")
print(f"Average: {total/len(notas)}")
