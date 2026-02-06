student = {
    "name" : "harry",
    "age" : 27,
    "college" : "parul university"
}
'''
for i in student:
    print(i)'''
#print(student.items())
for key, value in student.items():
    print(f"{key} = {value}")
print(student)
person = {
    "name": "Alice",
    "age": 25,
    "skills": ["Python", "Java"],
    "address": {
        "city": "New York",
        "zip": 10001
    }
}

print(person["skills"])
print(person["address"]["city"])
