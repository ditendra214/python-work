'''with open("king.txt","r") as file:
    i = file.readline()
    while i :
        print(i,end="")
        i = file.readline()

###

with open("king.txt","r") as file:
    for i in file.read():
        print(i,end="")
###

with open("king.txt","r") as file:
    i = file.readlines()
    for i in i :
        print(i,end="")
        i=file.readlines()

###

l=0
c=0
w=0
with open("king.txt","r") as file :
    for i in file:
        l+=1
        c+=len(i)
        w+=len(i.split())
print(f"no.of lines = {l}\nno.of characters = {c}\nno.of words = {w}")

###

with open("king.txt","r") as file:
    with open("pp.txt",'a') as file_1:
        for i in file:
            file_1.write(i)
## or ##
with open("king.txt","r") as file:
    data = file.read()

with open("pp.txt","w") as file:
    file.write(data)
####
user = input("enter the word : ")
result = False
with open("king.txt","r") as file :
    for i in file:
        if user in i:
            result = True
if result == True:
    print("word is found.")
else :
     print("word is not found.")
'''

# csv file handling : #
import pandas
df = pandas.read_csv("Book1.csv")
print(df)