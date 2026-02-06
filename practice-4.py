'''try:
    #x = int(input("enter the number:"))
    print(10/0)
except:
    print("error occur")'''

'''try:
    x = int(input("enter the integer number :"))
except:
    print("only integer number are valid.")'''

'''try:
    list1 = [1,2,3]
    print(list1[9])
except IndexError:
    print("the index number is out the box.")'''

'''try:
    di = {"name" : "ditendra",
          "age" : 20}
    print(di["city"])
except KeyError:
    print("not found")'''

'''try:
    a = int(input("enter the number : "))
    b = int(input("entr the number : "))
    x = a/b
    print(f"result : {x}")
except ValueError:
    print("invaild value. ")
except ZeroDivisionError:
    print("can't be dividable by zero.")'''

'''try:
    with open("zoro.txt","r") as file:
        print(file.read())
except FileNotFoundError:
    print("file is not found so you enter invalid file name.")'''

'''try:
    a = int(input("enter the number : "))
    b = int(input("enter the number : "))
    x = a/b
    print(f"result : {x}")
except ZeroDivisionError:
    print("you can't be divided by zero.")
except ValueError:
    print("invalid datatype, so this a error")
else :
    print("it's runs")'''

'''try:
    with open("kin.txt","r") as file:
        print(file.read())
except FileNotFoundError:
    print("we haven't find the file.")
finally:
    if file:
        print("closing file.")'''

'''class Person:
    def __init__(self,name,age):
        if age <0:
            raise ValueError("you can't enter the negitive number.")
        self.age = age
        self.name = name
p=Person("ditendra",-10)'''

'''class BankAccount:
    def __init__(self,balance):
        if balance <500:
            raise ValueError("if you maintain like this, you have to pay fine.")
        self.balance = balance
    

    def withdraw(self,amount):
        self.balance = self.balance - amount
        if self.balance <=0:
            raise ValueError("your balance is not enough.")
        else :
            print(f"your amount is withdrawn \nyour remain balance is {self.balance}")  
ba = BankAccount(5000)
ba.withdraw(500)'''

'''try:
    num1 = int(input("enter the number : "))
    num2 = int(input("enetr the number : "))
    try:
        x = num1/num2
        print(f"result : {x}")
    except ZeroDivisionError:
        print("you can't divible by zero")
except ValueError:
    print("invalid value.")'''

'''class Div:
    def __init__(self,x):
        self.x=x
    def __truediv__(self,other):
        return self.x/other.x
d1 = Div(10)
d2 = Div(0)
try:
    d3 = d1/d2
    print(d3.x)
except ZeroDivisionError:
    print("we can't divible by zero.")'''

'''try:
    print(int("10.5"))
except ValueError:
    print("Error")
finally:
    print("Done")'''

''''''''

'''def greet():
    print("hello...")
if __name__ == "__main__" :
    greet()'''

'''def sum(x,y):
    return x+y
def sub(x,y):
    return x-y
if __name__ == "__main__" :
    x=10
    y=5
    print(f"additioon odf two umbers is {sum(x,y)}")
    print(f"sub of two numbers is {sub(x,y)}")'''

'''def main():
    print("programming is running.")
if __name__ == "__main__" :
    main()'''

'''def program():
    print("python is running.")
if __name__ == "__main__" :
    print("in code file ...")
    program()'''

'''x = 10

def show():
    print(x)

show()
'''
'''count = 0

def increment(count):
     
     return count + 1   # ERROR
print(count)
count = increment(count)
print(count)'''

#enumeraters:
'''item = ["pen","book","bag"]
for index,i in enumerate(item,start = 1):
    print(f"{index}. {i}")'''

'''word = "progarm"
for index,i in enumerate(word,start = 1):
    print(f"{index}. {i}")'''

'''word = "programming"
for index,i in enumerate(word):
    if i in "aeiou":
        print(index)'''

'''l1 = [10,20,30,40,50,60,70,80,90,100]
for index,i in enumerate(l1,start = 1):
    if index%2!=0:
        l1[index] = 0
print(l1)'''

'''l1 = [[1,2],[3,4]]
for i,row in enumerate(l1):
    for j,value in enumerate(row):
        print(i,j,value)'''

'''l1 = ["a","b","c","d"]
for index,i in enumerate(l1):
    if i == "c":
        print(index)
        break'''

#list comprehension:
'''square = [x*x for x in range(5)]
print(square)'''

'''numbers = [x for x in range(10) if x%2==0]
print(numbers)'''

'''numbers = ['even' if x%2==0 else 'odd' for x in range(10)]
print(numbers)'''

'''word = "python"
litter = [w for w in word]
print(litter)'''

'''l1 = [[1,2],[3,4]]
result = [num for i in l1 for num in i]
print(result)'''

'''l1 = ["pen","book","bag"]
result = [f"{index}. {i}" for index,i in enumerate(l1,start = 1)]
print(result)'''

'''result = [x if x % 2 == 0 else -x for x in range(5)]
print(result)'''

'''nums = (x * x for x in range(10_000_000))
print(nums)'''

'''t = True
do = "go"
while True:
    file_name = input("enter trh file name : ")
    try:
        with open(file_name,"r") as file:
            print(file.read())
    except FileNotFoundError:
        print("sorry, we can't find so can the file.")
    do = input("if you want to stop or go far :")
    if do == "stop":
        break'''

'''l1 = [1,2,3,4,5,6,7,8]
for index,i in enumerate(l1,start =1):
    if index in (3,5,7):
        print(f"{index}. {i}")'''

'''n = int(input("enter the number : "))
table = [f"{n} X {i} = {n*i}" for i in range(11)]
print(table)'''

'''try:
    a = int(input("enter the number : "))
    b = int(input("enter the number : "))
    result = a/b
    print(f"result is {result}")
except ZeroDivisionError:
    print("we can't divisible by 0.")'''