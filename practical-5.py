#lambda function :
'''square = lambda x:x*x
print(square(5))'''

'''add = lambda a,b,c:a+b+c
print(add(1,1,1))'''

'''numbers = [1,2,3,4,5]
square = list(map(lambda x:x*x,numbers))
print(square)'''

'''numbers = [1,2,3,4,5]
result = list(filter(lambda x:x%2==0,numbers))
print(result)'''

'''numbers = [(1,2),(7,9),(5,0)]
sp = list(sorted(numbers,key=lambda x : x[1]))
print(sp)'''

#bin method :
'''print(bin(10))'''
'''print(bin(10)[2:])'''
'''print(type(bin(10)))'''
'''l1 = [bin(x) for x in range(11)]
print(l1)'''

#format method :
'''print("i'm {1} and i'm {0}years of old.".format("ditendra",20))
print("{captain} is the captain, and {voice_captain} is the voice captain.".format(captain = "luffy",voice_captain = "zoro"))'''

'''pi=3.14
print("{:.2f}".format(pi))'''

'''print("{:5}".format(42))
print("{:<5}".format(42))
print("{:^5}".format(42))'''

'''print("{:04}".format(7))'''

'''num =15
print("binary : {:b}".format(num))
print("octal : {:o}".format(num))
print("hexdecimal : {:x}".format(num))'''

'''value = 0.85
print("percentage is {:.0%}".format(value))'''

'''data = {"name" : "ditendra" , "age" : 20}
print("my name is {name} and i am {age} years old.".format(**data))'''

'''print("we to print this {{}}".format())'''

# map :
'''numbers = [1,2,3,4,5,6]
square = list(map(lambda x: x*x,numbers))
print(square)'''

# filter :
'''numbers = [1,2,3,4,5,6]
even = list(filter(lambda x:x%2==0,numbers))
print(even)'''

# reduce :
'''from functools import reduce
l1 = [1,2,3,4,5]
print(reduce(lambda x,y:x+y,l1))'''

# practice :
'''while True:
    name = input("enter the name of the student : ")
    marks = int(input("enter the marks of the student : "))
    phone_number = int(input("enter the student phone number : "))
    print("student : \nhis name is : {}\nhe have earn {} marks\nhis phone number is {}".format(name,marks,phone_number))
    ans = input("if you want enter again : ")
    if ans == "no":
        break'''

'''n = int(input("enter the number : "))
l1 = [f"{n} X {i} = {n*i}" for i in range(1)]
for i in l1:
    for j in range(len(i)):
        if i[j] == " ":
            print("\n")
        else :
            print(i[j])'''
    
'''l1 = [1,2,3,4,5,6,7,8,9,10]
k=list(filter(lambda x : x%5==0,l1))
print(k)'''

'''from functools import reduce
def max(m,n):
    if m>n:
        return m
    return n
number = [1,4,8,6,9,4,8]
print(reduce(max,number))
'''

