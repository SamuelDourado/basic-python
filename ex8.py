input1: str = 'Jon Jack Alice Ana Bob'

names: str = input1.split()
names_for_letter: dict = {}

for name in names:
    names_for_letter.setdefault(name[0].upper(), []).append(name)

for key, value in names_for_letter.items():
    print(f"{key}: {value}")