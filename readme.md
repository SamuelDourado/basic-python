Here’s your full **HackerRank-style test** with all 10 questions, followed by a **Solutions** section at the end.
temas:
- Operadores aritméticos básicos
- Loop `for` em lista
- Manipulação de strings
- Uso de underscores em números grandes
- Atribuição múltipla
- `json.loads` com tratamento de erro
- Uso de `dict.setdefault` para inicializar e adicionar em listas dentro de dicionário
---

# Python Information Retrieval – Practice Test

---

## 1. Total and Average Score

**Problem**  
You will receive a line containing space-separated integer scores of a student.  
Your task is to:

- Read all scores.
- Calculate the **total** and the **average** using only integer and float arithmetic operators from the reference material.
- Print the total and the average (average as a float).

**Input Format**
- A single line with `N` integers separated by spaces. Example:  
    `10 20 30 40`
    
**Output Format**

Two lines:

- First line: `Total: <total>`
    
- Second line: `Average: <average>`
    

**Example**

```text
Input
10 20 30 40

Output
Total: 100
Average: 25.0
```

---

## 2. Filter Items by Prefix

**Problem**  
You receive a list of item names as a single line, separated by spaces, and a prefix.  
Your job:

- Read the items into a list.
    
- Iterate through the list using a `for` loop.
    
- Print only the items whose names **start** with the given prefix.
    

**Input Format**

- First line: a string prefix, e.g. `c`
    
- Second line: item names separated by spaces, e.g.  
    `cup card pen cable shoe`
    

**Output Format**

- Print each matching item on its own line, in the original order.
    

**Example**

```text
Input
c
cup card pen cable shoe

Output
cup
card
cable
```

---

## 3. Normalize Full Names

**Problem**  
You will receive a person’s first name and last name on separate lines.  
Your task:

- Build a full name string using string formatting.
    
- Print:
    
    - The full name in **title case**
        
    - The full name in **upper case**
        
    - The full name in **lower case**
        

**Input Format**

- First line: first name (e.g. `ada`)
    
- Second line: last name (e.g. `lovelace`)
    

**Output Format**

Three lines:

- `Title: <Full Name in Title Case>`
    
- `Upper: <FULL NAME UPPER>`
    
- `Lower: <full name lower>`
    

**Example**

```text
Input
ada
lovelace

Output
Title: Ada Lovelace
Upper: ADA LOVELACE
Lower: ada lovelace
```

---

## 4. Big Number: Age of the Universe

**Problem**  
You are given an integer that represents the age of the universe in years.

Your tasks:

- Store the value in a variable (you are expected to know the underscore notation for big numbers).
    
- Print the value (Python will print it without underscores).
    
- Then calculate how many years this would be if divided by 2 (half the age) and print the result.
    

**Input Format**

- A single integer (e.g. `14000000000`).
    

**Output Format**

Two lines:

- `Universe age: <original_integer>`
    
- `Half age: <half_as_float>`
    

**Example**

```text
Input
14000000000

Output
Universe age: 14000000000
Half age: 7000000000.0
```

---

## 5. Swap Values with Multiple Assignment

**Problem**  
You will receive two integers representing the values of `x` and `y`.  
Using **multiple assignment**, you must:

- Swap the values of `x` and `y`.
    
- Print them after the swap.
    

**Input Format**

- First line: integer `x`
    
- Second line: integer `y`
    

**Output Format**

- A single line: `x=<new_x> y=<new_y>`
    

**Example**

```text
Input
5
10

Output
x=10 y=5
```

---

## 6. Parse Person JSON and Retrieve Fields

**Problem**  
You are given a JSON string representing a person with at least the fields `"name"` and `"age"`.

You must:

- Use the JSON parsing helper function from the reference material to safely parse the JSON string into a dictionary.
    
- Retrieve the `"name"` and `"age"` values from the dictionary.
    
- Print them in the format:  
    `Name: <name>, Age: <age>`
    

If parsing fails or the JSON is empty, print:  
`Invalid data`

**Input Format**

- A single line containing a JSON string, e.g.  
    `{"name": "Alex Smith", "age": 30}`
    

**Output Format**

- If valid: `Name: <name>, Age: <age>`
    
- If invalid or empty: `Invalid data`
    

**Example**

```text
Input
{"name": "Alex Smith", "age": 30}

Output
Name: Alex Smith, Age: 30
```

---

## 7. Extract City from Address JSON

**Problem**  
You will receive a JSON string representing an address, with fields such as `"street"`, `"city"`, `"country"`.

Tasks:

- Use the JSON parsing helper from the reference.
    
- Retrieve the value of `"city"`.
    
- If `"city"` exists, print it. Otherwise print `"Unknown"`.
    

**Input Format**

- A single line containing a JSON string, for example:  
    `{"street": "Main St", "city": "New York", "country": "USA"}`
    

**Output Format**

- A single line: `City: <city_or_Unknown>`
    

**Example**

```text
Input
{"street": "Main St", "city": "New York", "country": "USA"}

Output
City: New York
```

---

## 8. Group Names by First Letter (Dictionary & setdefault)

**Problem**  
You will receive a list of names separated by spaces.  
Your task is to build a dictionary that groups all names by their first letter. Use the pattern from the reference that:

- Adds a value to a dictionary using a key.
    
- If the key does not exist, creates it and initializes a list.
    

Steps:

1. Read all names.
    
2. For each name, use the dictionary method shown in the reference to:
    
    - Create a list for the first letter if it doesn’t exist.
        
    - Append the name to the appropriate list.
        
3. At the end, print all keys and their lists, in alphabetical order of the keys.
    

**Input Format**

- One line: space-separated names. Example:  
    `Jon Jack Alice Ana Bob`
    

**Output Format**

- For each letter key, print in the format:  
    `<letter>: [name1, name2, ...]`
    

**Example**

```text
Input
Jon Jack Alice Ana Bob

Output
A: ['Alice', 'Ana']
B: ['Bob']
J: ['Jon', 'Jack']
```

---

## 9. Count Items by Category from JSON

**Problem**  
You are given a JSON string representing a list of products. Each product has at least `"name"` and `"category"` fields.

Your tasks:

- Use the JSON parsing helper from the reference to parse the JSON string into a Python object.
    
- For each product, count how many products exist in each category.
    
- Use the same dictionary pattern from the reference (the one that creates a list or counter for a missing key) to accumulate counts.
    
- Print each category and its total count, one per line, in any order.
    

**Input Format**

- A single line JSON string, representing a list of dictionaries, for example:  
    `[{"name": "pen", "category": "office"}, {"name": "cup", "category": "kitchen"}, {"name": "paper", "category": "office"}]`
    

**Output Format**

- One line per category:  
    `<category>: <count>`
    

**Example**

```text
Input
[{"name": "pen", "category": "office"}, {"name": "cup", "category": "kitchen"}, {"name": "paper", "category": "office"}]

Output
office: 2
kitchen: 1
```

---

## 10. Calculate Remainder and Power for Multiple Pairs

**Problem**  
You will receive `N` pairs of integers. For each pair `(a, b)`:

- Compute the remainder of `a` divided by `b`.
    
- Compute `a` raised to the power of `b`.
    

Use the arithmetic operators from the reference material (modulo and exponentiation).

**Input Format**

- First line: integer `N` – number of pairs.
    
- Next `N` lines: two integers `a` and `b` separated by a space.
    

**Output Format**

For each pair, print one line in the format:  
`a % b = <remainder>, a ** b = <power>`

**Example**

```text
Input
2
10 3
2 4

Output
10 % 3 = 1, 10 ** 3 = 1000
2 % 4 = 2, 2 ** 4 = 16
```

---

# Solutions

> These are sample reference solutions in Python 3.

---

### Solution 1 – Total and Average Score

```python
scores_line = input().strip()
scores = list(map(int, scores_line.split()))

total = sum(scores)
average = total / len(scores)

print(f"Total: {total}")
print(f"Average: {average}")
```

---

### Solution 2 – Filter Items by Prefix

```python
prefix = input().strip()
items_line = input().strip()
items = items_line.split()

for item in items:
    if item.startswith(prefix):
        print(item)
```

---

### Solution 3 – Normalize Full Names

```python
first_name = input().strip()
last_name = input().strip()

full_name = f"{first_name} {last_name}"

print(f"Title: {full_name.title()}")
print(f"Upper: {full_name.upper()}")
print(f"Lower: {full_name.lower()}")
```

---

### Solution 4 – Big Number: Age of the Universe

```python
age_input = input().strip()
age_universe = int(age_input)  # could have been written in code as 14_000_000_000

half_age = age_universe / 2

print(f"Universe age: {age_universe}")
print(f"Half age: {half_age}")
```

---

### Solution 5 – Swap Values with Multiple Assignment

```python
x = int(input().strip())
y = int(input().strip())

x, y = y, x

print(f"x={x} y={y}")
```

---

### Solution 6 – Parse Person JSON and Retrieve Fields

```python
import json

def parse_json_safe(s: str):
    s = s.strip()
    if not s:
        return None
    try:
        return json.loads(s)
    except json.JSONDecodeError:
        return None

line = input()
data = parse_json_safe(line)

if not data or "name" not in data or "age" not in data:
    print("Invalid data")
else:
    name = data["name"]
    age = data["age"]
    print(f"Name: {name}, Age: {age}")
```

---

### Solution 7 – Extract City from Address JSON

```python
import json

def parse_json_safe(s: str):
    s = s.strip()
    if not s:
        return None
    try:
        return json.loads(s)
    except json.JSONDecodeError:
        return None

line = input()
address = parse_json_safe(line)

if not address:
    print("City: Unknown")
else:
    city = address.get("city")
    if city:
        print(f"City: {city}")
    else:
        print("City: Unknown")
```

---

### Solution 8 – Group Names by First Letter (Dictionary & setdefault)

```python
names_line = input().strip()
names = names_line.split()

groups = {}

for name in names:
    first_letter = name[0].upper()
    groups.setdefault(first_letter, []).append(name)

for letter in sorted(groups.keys()):
    print(f"{letter}: {groups[letter]}")
```

---

### Solution 9 – Count Items by Category from JSON

```python
import json

def parse_json_safe(s: str):
    s = s.strip()
    if not s:
        return None
    try:
        return json.loads(s)
    except json.JSONDecodeError:
        return None

line = input()
products = parse_json_safe(line)

if not products:
    # If input is invalid, nothing is printed (or you could choose to print an error).
    pass
else:
    counts = {}
    for product in products:
        category = product.get("category", "Unknown")
        counts[category] = counts.get(category, 0) + 1

    for category, count in counts.items():
        print(f"{category}: {count}")
```

---

### Solution 10 – Calculate Remainder and Power for Multiple Pairs

```python
n = int(input().strip())

for _ in range(n):
    line = input().strip()
    a_str, b_str = line.split()
    a = int(a_str)
    b = int(b_str)

    remainder = a % b
    power = a ** b

    print(f"{a} % {b} = {remainder}, {a} ** {b} = {power}")
```

---

If you want, I can now convert this into a **.md file structure** (with sections, page breaks, etc.) or create a **“solutions-only”** version to hand out later.