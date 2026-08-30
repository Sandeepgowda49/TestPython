# Python Exercise Sheet for ABAP Developers
### From SAP ABAP → Python: Hands-On Practice

> **How to use this:** Open [Google Colab](https://colab.research.google.com), create a new notebook, and paste each exercise into a cell. Run with `Shift + Enter` — just like executing a program in SE38!

---

## Module 1: Variables & Output
### ABAP Reminder:
```abap
DATA: lv_name TYPE string,
      lv_age  TYPE i.
lv_name = 'Sandeep'.
lv_age  = 30.
WRITE: / 'Name:', lv_name, 'Age:', lv_age.
```

### Python Equivalent:
```python
name = "Sandeep"
age  = 30
print(f"Name: {name}, Age: {age}")
```

### ✏️ Exercise 1.1
Create three variables: your name, your years of ABAP experience, and your company name.
Print them in a single sentence like:
`"Sandeep has 8 years of ABAP experience at SAP."`

```python
# Your code here
name = ___
years = ___
company = ___
print(___)
```

### ✏️ Exercise 1.2
Python has no `TYPE` declaration. Try this — what happens?
```python
x = 10
x = "hello"   # reassigning to a different type
x = 3.14
print(x)
```
**Question:** What does this tell you about Python vs ABAP typing?

---

## Module 2: Conditions (IF / ELSE)
### ABAP Reminder:
```abap
IF lv_score >= 90.
  WRITE: / 'Grade: A'.
ELSEIF lv_score >= 75.
  WRITE: / 'Grade: B'.
ELSE.
  WRITE: / 'Grade: C'.
ENDIF.
```

### Python Equivalent:
```python
score = 85
if score >= 90:
    print("Grade: A")
elif score >= 75:
    print("Grade: B")
else:
    print("Grade: C")
```
> **Key difference:** No `ENDIF`. Python uses **indentation** to define blocks. Get this wrong and you get an error!

### ✏️ Exercise 2.1
Write a condition that checks a transaction code (string variable `tcode`).
- If it is `"SE38"` → print `"ABAP Editor"`
- If it is `"SE24"` → print `"Class Builder"`
- If it is `"ST22"` → print `"Short Dump Analysis"`
- Otherwise → print `"Unknown transaction"`

```python
tcode = "SE24"
# Your code here
```

### ✏️ Exercise 2.2
Write a condition that checks if a number is positive, negative, or zero.
Test it with: `42`, `-7`, `0`

```python
number = 42
# Your code here
```

---

## Module 3: Loops
### ABAP Reminder:
```abap
DO 5 TIMES.
  WRITE: / sy-index.
ENDDO.
```

### Python Equivalent:
```python
for i in range(1, 6):   # range(1,6) = 1,2,3,4,5
    print(i)
```

### ✏️ Exercise 3.1
Print the multiplication table for 7 (from 7×1 to 7×10).
Expected output:
```
7 x 1 = 7
7 x 2 = 14
...
7 x 10 = 70
```

```python
for i in range(1, 11):
    # Your code here
```

### ✏️ Exercise 3.2 — WHILE loop
In ABAP you use `WHILE`. Python has it too.
Count down from 10 to 1, then print `"Blast off!"`.

```python
count = 10
while count > 0:
    print(count)
    count -= 1   # same as count = count - 1
print("Blast off!")
```
**Task:** Modify this to only print even numbers during the countdown.
*(Hint: use `if count % 2 == 0:` — the `%` operator gives the remainder)*

---

## Module 4: Lists (Like Internal Tables!)
### ABAP Reminder:
```abap
DATA: lt_names TYPE TABLE OF string.
APPEND 'Alice' TO lt_names.
APPEND 'Bob'   TO lt_names.
LOOP AT lt_names INTO DATA(lv_name).
  WRITE: / lv_name.
ENDLOOP.
```

### Python Equivalent:
```python
names = ["Alice", "Bob", "Charlie"]
for name in names:
    print(name)
```

### ✏️ Exercise 4.1
Create a list of 5 SAP transaction codes.
Loop through them and print each one with its index number.
Expected output:
```
1. SE38
2. SE24
3. ST22
...
```
*(Hint: use `enumerate()`)*

```python
tcodes = ["SE38", "SE24", "ST22", "SU53", "SM30"]
for index, tcode in enumerate(tcodes, start=1):
    # Your code here
```

### ✏️ Exercise 4.2 — Filtering (like SELECT WHERE)
Given a list of numbers, create a new list containing only those greater than 10.
```python
numbers = [3, 15, 8, 22, 4, 17, 9, 11]
big_numbers = []
for n in numbers:
    # Your code here
print(big_numbers)
# Expected: [15, 22, 17, 11]
```

### ✏️ Exercise 4.3 — Useful list operations
```python
scores = [85, 92, 78, 95, 60]
print("Max score:", max(scores))
print("Min score:", min(scores))
print("Total:    ", sum(scores))
print("Average:  ", sum(scores) / len(scores))
```
**Task:** Add your own score to the list and recalculate the average.

---

## Module 5: Dictionaries (Like Structures / Work Areas)
### ABAP Reminder:
```abap
DATA: BEGIN OF ls_employee,
        name  TYPE string,
        role  TYPE string,
        years TYPE i,
      END OF ls_employee.
ls_employee-name  = 'Sandeep'.
ls_employee-role  = 'ABAP Developer'.
ls_employee-years = 8.
```

### Python Equivalent:
```python
employee = {
    "name":  "Sandeep",
    "role":  "ABAP Developer",
    "years": 8
}
print(employee["name"])   # Access like ls_employee-name
```

### ✏️ Exercise 5.1
Create a dictionary for an SAP system with these fields:
`system_id`, `client`, `description`, `is_production`

Print each field with a label.

```python
sap_system = {
    # Your code here
}
for key, value in sap_system.items():
    print(f"{key}: {value}")
```

### ✏️ Exercise 5.2 — List of Dictionaries (like an internal table of structures!)
```python
users = [
    {"name": "Alice", "role": "Basis",     "active": True},
    {"name": "Bob",   "role": "ABAP Dev",  "active": False},
    {"name": "Carol", "role": "Functional","active": True},
]

# Print only active users
for user in users:
    if user["active"]:
        print(f"{user['name']} - {user['role']}")
```
**Task:** Add two more users, then count how many are active.

---

## Module 6: Functions (Like FORMs / Methods)
### ABAP Reminder:
```abap
FORM calculate_tax USING iv_salary TYPE p
                   CHANGING cv_tax TYPE p.
  cv_tax = iv_salary * 0.20.
ENDFORM.
```

### Python Equivalent:
```python
def calculate_tax(salary):
    tax = salary * 0.20
    return tax

result = calculate_tax(50000)
print(f"Tax: {result}")
```

### ✏️ Exercise 6.1
Write a function `greet_user(name, role)` that returns a greeting string like:
`"Welcome, Sandeep! Your role is ABAP Developer."`

```python
def greet_user(name, role):
    # Your code here

print(greet_user("Sandeep", "ABAP Developer"))
```

### ✏️ Exercise 6.2
Write a function `find_max(numbers)` that:
- Takes a list of numbers
- Returns the largest one
- **Without using the built-in `max()` function**

```python
def find_max(numbers):
    largest = numbers[0]
    for n in numbers:
        # Your code here
    return largest

print(find_max([3, 15, 8, 22, 4]))   # Should print 22
```

### ✏️ Exercise 6.3 — Default parameters (no ABAP equivalent!)
```python
def create_transport(description, type="Workbench", target="PRD"):
    print(f"Transport: {description}")
    print(f"Type: {type}, Target: {target}")

create_transport("My change")                          # uses defaults
create_transport("Config change", type="Customizing") # overrides one
create_transport("Dev", type="Workbench", target="QAS") # overrides all
```
**Task:** Add a `priority` parameter with default value `"Normal"`.

---

## Module 7: Putting It All Together — Mini Project

### 🏆 Build a Simple ABAP Transaction Catalogue

Write a Python script that:
1. Stores a list of SAP transactions (each with `tcode`, `description`, `module`)
2. Has a function to search by module
3. Has a function to add a new transaction
4. Prints all transactions neatly

```python
# Starter code — complete the missing parts

transactions = [
    {"tcode": "SE38", "description": "ABAP Editor",         "module": "BASIS"},
    {"tcode": "SE24", "description": "Class Builder",        "module": "BASIS"},
    {"tcode": "ME21N","description": "Create Purchase Order","module": "MM"},
    {"tcode": "VA01", "description": "Create Sales Order",   "module": "SD"},
    {"tcode": "FB50", "description": "G/L Account Posting",  "module": "FI"},
]

def search_by_module(module):
    """Return all transactions for a given module."""
    results = []
    for t in transactions:
        if t["module"] == module:
            results.append(t)
    return results

def add_transaction(tcode, description, module):
    """Add a new transaction to the list."""
    # Your code here — create a dict and append to transactions
    pass

def print_all():
    """Print all transactions in a neat table format."""
    print(f"{'TCode':<8} {'Module':<8} {'Description'}")
    print("-" * 45)
    for t in transactions:
        # Your code here
        pass

# Test it
print_all()
print("\n--- BASIS Transactions ---")
for t in search_by_module("BASIS"):
    print(t["tcode"], "-", t["description"])

# Add a new one and verify
add_transaction("MM60", "Market Price Info", "MM")
print("\n--- After adding MM60 ---")
print_all()
```

---

## Answer Key Hints

| Exercise | Key Concept |
|---|---|
| 1.1 | f-strings: `f"text {variable} text"` |
| 2.1 | `elif` (not `ELSEIF`) |
| 3.1 | `range(start, end)` — end is exclusive |
| 4.1 | `enumerate(list, start=1)` |
| 4.2 | `list.append(item)` to add to a list |
| 5.1 | `dict.items()` loops over key-value pairs |
| 6.2 | Compare each element, track the largest |
| 7 | Combine everything — functions + lists + dicts |

---

## What's Next After This Sheet?

Once you can comfortably do all exercises above, you're ready for:

1. **CS50P** (cs50.harvard.edu/python) — free, structured Python course
2. **NumPy** — like a mathematical internal table, used heavily in ML
3. **Pandas** — like ALV grids for data analysis in Python
4. **Andrew Ng's ML course** on Coursera — your gateway into AI

> **Remember:** Every AI model is built on loops, lists, and functions — exactly what you just practised. You're closer to building neural networks than you think!

---
*Created for ABAP developers transitioning to Python & AI/ML*
