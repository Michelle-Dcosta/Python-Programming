"""
Day 3 - Lists of Dictionaries (Nested Data)
---------------------------------------------
Real-world data is often a list of records, where each record is a
dictionary. This mirrors how data from a database or an API commonly
looks. These examples loop over such nested structures.
"""

# --- A list of user dictionaries, each with a nested list ---
data = [
    {"name": "tia", "email": "tia@gmail.com", "password": "Tia@123", "qualification": ["BE", "MTECH", "PHD"]},
    {"name": "leena", "email": "leena@gmail.com", "password": "Leena@123", "qualification": ["BE", "MTECH"]},
    {"name": "mia", "email": "mia@gmail.com", "password": "Mia@123", "qualification": ["BE"]}
]
for d in data:
    print(d['name'], ":", end="")
    for q in d['qualification']:
        print(q, " ", end="")
    print()
print()

# --- A dictionary containing a nested list of product dictionaries ---
data = {
    "name": "e commerce",
    "products": [
        {"prodn": "iphone", "cat": "smart phone", "pr": "93000", "qty": "15"},
        {"prodn": "Galaxy phone", "cat": "smart phone", "pr": "73000", "qty": "10"},
        {"prodn": "Nothing", "cat": "smart phone", "pr": "23000", "qty": "40"},
        {"prodn": "Macbook", "cat": "Laptop", "pr": "86000", "qty": "20"},
        {"prodn": "Pavilion G6", "cat": "Laptop", "pr": "56000", "qty": "25"}
    ]
}

# --- Total quantity of all products in stock ---
stock = 0
for i in data['products']:
    stock += int(i['qty'])
print("total qty:", stock)
print()

# --- Total value (price * qty) of only the "smart phone" category ---
stock = 0
for i in data['products']:
    if i['cat'] == "smart phone":
        stock += (int(i['qty']) * int(i['pr']))
print("total value:", stock)
print()
