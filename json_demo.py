
import json

user = {"username": "anwesha","password": "hello123","age": 19}

with open("users.json", "w") as file:
    json.dump(user, file, indent=4)

print("Data saved successfully!")

with open("users.json", "r") as file:
    data = json.load(file)

print(data)
print(data["username"])
print(data["age"])