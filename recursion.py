def num(n):
    if n==0:
        return 
    num(n-1)
    print(n)
num(10)
#
print("\n")
#
def fact(n):
    if n<=1:
        return 1
    return n*fact(n-1)
print(fact(5))
#
print("\n")
#
def fib(n):
    if n<=1:
        return n
    return fib(n-1)+fib(n-2)
print(fib(4))
#
print("\n")
#
def s(n):
    if n==1:
        return 1
    return n+s(n-1)
print(s(100))
#
print("\n")
#
def digit(n):
    if n==0:
        return 0
    return n%10 + digit(n//10)
print(digit(1234))


p="python"
print(p[1:2])