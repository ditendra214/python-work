import random
number = random.randint(1,100)
print("guess the number between 1 to 100 ")

count = 0
t=False
while t == False :
    un = int(input("enter the number : "))
    if number == un :
        print(f"random number is {number}\n your guess number is {un}\n you win the match.\n your score is {count}")
        t=True
    elif un <number :
        print(f"your guess is less then random number.")
        count+=1
        t=False
    elif un >number :
        print("your guess is bigger then random number.")
        count+=1
        t=False