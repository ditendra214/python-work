'''class Cars :
    name = "harry"
    age = 56
    center = "ap"
    def cars():
        #print(f"{self.name} car and this age is {self.age}")
        print("now method will it be work")
harry = Cars()
print(harry.cars)'''
'''print(harry.name)
print(harry.age)
print(harry.center)
bani = Cars()
print(bani.name)
bani.name = "beru"
print(bani.name)
harry.cars()
bani.cars()'''
'''class Cars :
    def __init__(self,brand,color):
        self.brand = brand
        self.color = color
car1 = Cars("BMW","black")
print(car1.brand)
print(car1.color)
car2 = Cars("GT R","black-red_lines")
print(car2.brand)'''
'''class BankBalance :
    def __init__(self,balance):
        self.balance = balance
    def deposit(self,amount):
        self.balance += amount
        return self.balance
money = BankBalance(6000)
print(money.deposit(2000))'''
'''class luffy :
    def power(self):
        print("nika sun god and gares and hoki")
class behavior(luffy):
    def action(self):
        print("funny person and kind heart person")
captain = behavior()
captain.power()
captain.action()'''
'''class Cat :
    def sound(self):
        print("meow")
class Dog:
    def sound(self):
        print("bark")
animals = [Cat(),Dog()]
for i in animals:
    i.sound()'''
'''import math
class Calculator :
    @staticmethod
    def greet():
        return "hello"
    def sum(self,a,b):
        return a+b
    def sub(self,a,b):
        return a-b
    def mul(self,a,b):
        return a*b
    def div(self,a,b):
        return a/b
    def square(self,a):
        return math.pow(a,2)
    def cube(self,a):
        return math.pow(a,3)
    def squarert(self,a):
        return math.sqrt(a)
calc = Calculator()
print(calc.sum(2,5))
print(calc.sub(3,2))
print(calc.mul(2,3))
print(calc.div(10,5))
print(calc.square(2))
print(calc.cube(2))
print(calc.squarert(4))'''
'''class train :
    def __init__(self):
        self.sets = 75
        self.fee = 175
    def book(self):
        self.sets-=1
    def states(self):
        print(self.sets)
    def amount(self):
        print(self.fee)
t = train()
t.book()
t.amount()
t.states()'''
'''a=10
def sub(a):
    a-=1
    return a
sub(a)
print(a)'''
class Parent:
    a=10
    def __init__(self):
        print("Parent")
class Child1(Parent):
    b=20
    def __init__(self):
        super().__init__()
        print("Child1")
class Child2(Child1):
    c=30
    def __init__(self):
        super().__init__()
        print("Child2")
p=Child2()
print(p.a)
print(p.b)
print(p.c)