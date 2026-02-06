n = int(input("enter the number : "))
if n == 0 or n == 1 :
    t=False
elif n>=2 :
    for i in range(2,n) :
        if n%i == 0:
            t=False
            break
        else :
            t=True
if t==True:
    print(f"{n} is prime number.")
else :
    print(f"{n} is non-prime number.")

#######
n = int(input("enter the number : "))
f=1
for i in range(1,n+1) :
    if n==1 or n==0 :
        f=1
        break
print(f"factorial : {f}")

