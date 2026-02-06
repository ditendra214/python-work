a=[1,2,3,4,5]
a.append(6)
print(a)
a.insert(1,2)
print(a)
a.remove(2*2)
print(a)
print(a[0])


b={"name":"ram","age":34,"number":1238495}
b["moblie"]="vivo"
print(b)
b.pop("number")
print(b)
print(b["name"])


c={1,1,2,3,4,5}
d={8,2,9,0,4,1}
print(c)
c.add(6)
print(c)
print(c|d)
print(c&d)
print(c-d)
print(c^d)