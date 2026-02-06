n=5
for i in range(n,0,-1):
    print("*"*i)


n=5
for i in range(1,n+1):
    print(" "*(n-i)+"*"*(2*i-1))


n=5
for i in range(n,0,-1):
    print(" "*(n-i)+"*"*(2*i-1))

n=5
for i in range(1,n+1):
    print(" "*(n-i)+"*"*(2*i-1))
for i in range(n-1,0,-1):
    print(" "*(n-i)+"*"*(2*i-1))


n=5
for i in range(1,n+1):
    print("*"*n)


n=int(input("enter the number : "))
for i in range(10,0,-1):
    print(f"{n} X {i} = {n*i}")
