'''num = [1,2,3,4]
it = iter(num)
print(next(it))
print(next(it))
print(next(it))
print(next(it))
print(next(it))'''

'''class CountUp:
    def __init__(self,max):
        self.max = max
        self.current = 1
    def __iter__(self):
        return self
    def __next__(self):
        if self.current > self.max:
            raise StopIteration
        value = self.current
        self.current += 1
        return value
for i in CountUp(5):
    print(i)'''

def count():
    for i in range(1_000_000):
        yield i
        
for i in count() :
    print(i)
    if i == 10:
        break
'''gen = count()
print(next(gen))
print(next(gen))
print(next(gen))'''