#1. Clean a list of user inputs
#Remove empty strings, leading/trailing spaces, and invalid entries using a loop.
list = [""," rawan","ram ",None,"  "]
store = []
for i in list :
    if i == None:
        continue
    trime=i.strip()
    if trime == "":
        continue
    if trime.isnumeric() :
        continue
    store.append(trime)
print(store)


#2. Validate emails from a list
#Check each email for format name@domain.com.
list = ["ditendra@gmail.com","zoro.com","rawan@gmail.com","kiran@com","ram@gmail.com"]
store = []
for i in list :
    if "@" not in i :
        continue
    name, domain = i.split("@",1)
    if not name or not domain :
        continue
    if "." not in domain :
        continue
    domain_name, extension = domain.rsplit(".",1)
    if not domain_name or not extension :
        continue
    store.append(i)
print(store)

#or

import re
list = ["ditendra@gmail.com","zoro.com","rawan@gmail.com","kiran@com","ram@gmail.com"]
pattern = r"^[A-Za-z0-9/*-+]+@[A-Za-z.-]+\.[A-Za-z]{2,}$"
store = []
for i in list:
    if re.match(pattern, i) :
        store.append(i)
print(store)

#3. Convert CSV row data into typed Python objects
#Loop through rows → convert "12" to 12, "true" to True, etc.
def convert_value(value):
    value = value.strip()
    if value == "" :
        return None
    if value.lower() == "true" :
        return True
    if value.lower() == "false" :
        return False
    if value.isdigit() :
        return int(value)
    try :
        return float(value)
    except ValueError :
        pass
    return value.strip()
list = ["true","12","ram","false"," ","6.54"]
store = []
for i in list :
    store.append(convert_value(i))
print(store)

#4. Remove duplicate logs while preserving order
#Manual logic using a loop.
list = ["a","b","c","a","b","d"]
store = []
seen = []
for i in list :
    if i not in seen :
        store.append(i)
        seen.append(i)
print(store)

#5. Parse a list of timestamps and format them
#Loop through "2024-10-03 10:22:00" → convert to datetime objects.
from datetime import datetime
list =["2025-12-08 22:35:55",
       "2025-11-06 09:25:33",
       "2024-05-04 04:10:45",
       "2023-06-15 16:11:30"]
parse = []
for i in list :
    k=datetime.strptime(i,"%Y-%m-%d %H:%M:%S")
    parse.append(k)
for dt in parse:
    print(dt, type(dt))
formatted = [dt.strftime("%d %b %Y, %I:%M %p") for dt in parse]
print(formatted)

# 6. Check if passwords meet security rules
# Rules: uppercase, number, special char, length.
import re
def check_password(value) :
    if not len(value) < 8:
        return False, "password atleast contain 8 characters"
    if not re.search(r"[A-Z]",value) :
        return False,"password must contain atleast one captal character"
    if not re.search(r"[0-9]",value) :
        return False,"password must contain atleast on digit"
    if not re.search(r"[~@#$%^&*()_-+=<>/]",value) :
        return False,"password must contain atleast one special character"
    return True,"vaild password"
list = ["ditendra$186","bani765","sriram5478"]
for i in list :
    vaild, msg = check_password(i)
    print(f"{i} : {msg}")
#7. Detect sensitive words in text (moderation)
#Loop through flagged words → check if they appear in the input.
def detect_sensitive_word(text, flagged_words) :
    text_lower = text.lower()
    words = []
    for i in flagged_words :
        if i.lower() in text_lower:
            words.append(i)
    return words
list = ["madara","reality!","power","planned","suffering"]
text = "Wake up to reality! Nothing ever goes as planned in this accursed world... In this world, pain, suffering, and futility are all that truly exist"
madara = detect_sensitive_word(text,list)
print(madara)

# class-room :
a = "ditendra"
print(a[:])


print(len(a))
print(a.upper())
print(a.lower())
print(a.strip())
print(a.split("e",1))
print("-".join(["a","b","c"]))
print(a.find("di"))
print(a.index("di"))
print(a.isdigit())
print(a.isalpha())
print(a.isalnum())
print(a.swapcase())
print("hello, {}".format("python"))

k="ditendra"
print(k.replace(k[0],"jai"))