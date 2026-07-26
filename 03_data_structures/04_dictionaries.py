"""
Day 3 - Dictionaries
---------------------
A dictionary stores data as key-value pairs, e.g. {"key": "value"}.
Keys must be unique - if you repeat a key, the later value overwrites
the earlier one. Values are accessed with data['key'].
"""

# --- Basic dictionary usage ---
# Note: writing "Dob" twice below means the second value silently
# overwrites the first - the dictionary will only keep "Dob": "2008".
data = {"student": "Sachin", "branch": "EC", "Dob": "2005", "Dob": "2008"}
print(data)
print(f"Student:{data['student']},Branch:{data['branch']}")

data['usn'] = "4al23EC079"      # add a new key
print(data)
data['student'] = "Sachin Rahul"  # update an existing key
print(data)
print()

# --- A simple login check using a dictionary ---
data = {"name": "ABC", "email": "abc@gmail.com", "password": "Abc@123"}
user = {}
user['email'] = input("enter the email: ")
user['password'] = input("enter the password: ")
if data['email'] == user['email'] and data['password'] == user['password']:
    print("Welcome to Dashboard")
else:
    print("email / password is incorrect")
print()
