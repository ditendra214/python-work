#Performance:
name = "Alice"
print(f"Hello {name}")  # Faster than "Hello {}".format(name)

#Supports Expressions (not just variables):
a = 5
b = 10
print(f"Sum: {a + b}, Square: {a ** 2}, Upper: {'hello'.upper()}")

#Readable and Concise:
price = 5.6789
print(f"Total: ₹{price:.2f}")

#examples:
name = "Alice"
age = 25
print("Name: %s, Age: %d" % (name, age))
print("Name: {}, Age: {}".format(name, age))
print(f"Name: {name}, Age: {age}")


#examples2:
user = "Ravi"
score = 89
message = "User " + user + " scored " + str(score) + " marks."
print(message)
message = f"User {user} scored {score} marks."
print(message)

#Debugging with =
number=8
print(f"{number=}")
print(f"{number:}")

#Multiline f-strings
name = "Alice"
score = 93
print(f"""
Name: {name}
Score: {score}
""")

#example function in f-strings:
def expensive():
    print("Running expensive")
    return 42

# Even if not printed, function runs:
f = f"{expensive()}"

#Use Ternary/Conditional Expressions
x = 7
print(f"{'Even' if x % 2 == 0 else 'Odd'}")  # Output: Odd


# Format with Commas / Currency / Percent
n = 1000000
print(f"{n:,}")       # 1,000,000
print(f"{n:.2%}")     # 100000000.00%

#Pro-Level Stuff You Can Do
#Access Dictionary or List Values
data = {"user": "bro", "score": 98}
print(f"{data['user']} scored {data['score']}")

# Use Indexing or Slicing
name = "Pythonista"
print(f"First 4 letters: {name[:4]}")  # Pyth

#Format Dates and Times
import datetime
now = datetime.datetime.now()
print(f"Current Time: {now:%H:%M:%S}")  # 24-hour format


#Tip: You Can Use format spec Inside {}
number = 255
print(f"Hex: {number:#x}")   # Hex: 0xff
print(f"Binary: {number:b}") # Binary: 11111111

a= input("enter the number:")