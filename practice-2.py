'''class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    @classmethod
    def year_day(cls,name,year):
        return cls(name,2025-year)
p = Person("bani",20)
p1 = Person.year_day("king",2000)
print(p.name,p.age)
print(p1.name,p1.age)'''

'''class person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    @classmethod
    def formal(cls,data):
        name,age = data.split(",")
        return cls(name,age)
p=person("bani",28)
p1=person.formal("king,29")
print(p.name,p.age)
print(p1.name,p1.age)'''

'''class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    @classmethod
    def read(cls,data) :
        return cls(data["name"],data["age"])
ps = Person.read({"name" : "ditendra","age" : 78})
print(ps.name,ps.age)'''

'''class Person:
    def __init__(self,name):
        self.name = name
    @classmethod
    def no_char(cls,name):
        if len(name) <5 :
            raise ValueError("name is too short, make it above 5 characters")
        return cls(name)
p = Person.no_char("ditendra")
p1 = Person.no_char("bani")
print(p.name)
print(p1.name)'''

'''class person:
    def talk(self):
        pass
    @classmethod
    def f(cls,words):
        if words == "yestday":
            return yestday()
        elif words == "today":
            return today()
class yestday(person):
    def talk(self):
        print("i will come to college tomarrow")
class today(person):
    def talk(self):
        print("i'm coming to college")
p=person.f("yestday")
p1=person.f("today")
p.talk()
p1.talk()'''

'''class animal:
    def __init__(self,name):
        self.name = name
    @classmethod
    def n(cls,name):
        return cls(name)
class dog(animal):
    pass
p=dog.n("lion")
print(type(p))
'''
'''class Person:
    def __init__(self,name):
        self.name = name
    @staticmethod
    def change(name):
        return len(name)>5
    @classmethod
    def vaild(cls,name):
        if not cls.change(name):
            raise ValueError("invaild name that below 5 characters.")
        return cls(name)
p=Person.vaild("ditendra")
p1=Person.vaild("bani")
print(p.name)
print(p1.name)'''

#@property method :

'''class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    @property
    def name(self):
        return self._name
    @name.setter
    def name(self,word):
        if len(word)<5:
            raise ValueError("invaild name, below the 5 characters")
        self._name = word
    @property
    def age(self):
        return self._age
    @age.setter
    def age(self,value):
        if value < 0:
            raise ValueError("negitive numbers are not allow, asking your age.")
        self._age = value
p = Person("ditgfh",9)'''

'''class Product:
    def __init__(self,price):
        self.price = price
    @property
    def price(self):
        return self._price
    @price.setter
    def price(self,value):
        if value < 0 :
            raise ValueError("invalid price, negitive numbers are not allowed.")
        self._price = value
p = Product(-50)'''

'''class Circle:
    def __init__(self,radius):
        self.radius = radius
    @property
    def area(self):
        return 3.14*self.radius*self.radius
p=Circle(10)
print(p.area)'''

'''class User:
    def __init__(self,username):
        self.username = username
    @property
    def username(self):
        return self._username
    @username.setter
    def username(self,value):
        if " " in value:
            raise ValueError("name can't contain the spaces.")
        elif len(value) < 6:
            raise ValueError("name contain atleast 6 characters.")
        self._username = value
p = User("sjudfdjff")
print(p.username)'''

'''class Employee:
    def __init__(self,salary,age):
        self.salary = salary
        self.age = age
    @property
    def salary(self):
        return self._salary
    @salary.setter
    def salary(self,value):
        if value <= 10000:
            raise ValueError("salary is lessthan 10000 is invalid salary.")
        self._salary = value
    @property
    def age(self):
        return self._age
    @age.setter
    def age(self,value1):
        if not (value1>=18 and value1 < 60) :
            raise ValueError("to get job, the age should be in between 18 and 60.")
        self._age = value1
p = Employee(100000,25)
print(p.salary,p.age)'''

#operator overloading :

'''class Addition :
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def __add__(self,other):
        return Addition(self.x + other.x, self.y + other.y)
p1 = Addition(1,1)
p2 = Addition(1,1)
p3 = p1 + p2
print(p3.x,p3.y)'''

'''class Subst :
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def __sub__(self,other):
        return Subst(self.x - other.x, self.y - other.y)
p1 = Subst(2,2)
p2 = Subst(2,2)
p3 = p1-p2
print(p3.x,p3.y)'''

'''class mult:
    def __init__(self,x,y):
        self.x = x
        
    def __mul__(self,other):
        return self.x*other.x
p1 = mult(2)
p2 = mult(2)
print(p1*p2)'''

'''class Div:
    def __init__(self,value):
        self.value = value
    def __truediv__(self,other):
        return Div(self.value/other.value)
p1 = Div(4)
p2 = Div(2)
p3 = p1/p2
print(p3.value)'''

'''class compair:
    def __init__(self,value):
        self.value = value
    def __eq__(self,other):
        return self.value == other.value
p1 = compair(10)
p2 = compair(10)
print(p1 == p2)'''

'''class length:
    def __init__(self,value):
        self.value = value
    def __len__(self):
        return len(self.value)
print(len("python"))'''

class Word:
    def __init__(self,value):
        self.value = value
    def __str__(self):
        return f"Word:{self.value}"
print(Word(12))