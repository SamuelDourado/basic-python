# How to check if a string start with a letter or prefix in python? varstr.startswith(prefix)

from typing import List 

input1: str = "c"
input2: str = "cup card pen cable shoe"

itens: List[str] = input2.split()
prefix: str = input1

for item in itens:
    if item.startswith(prefix):
        print(item)