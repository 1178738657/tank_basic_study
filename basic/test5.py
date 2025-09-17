a = [x * 2 for x in range(10)]
b = [x ** 2 for x in range(10)]
c = [x for x in a if x > 5]
print(a)
print(b)
print(c)
d = [x * 2 for x in range(20) if x % 3 == 0]
print(d)
print(list(range(10))*10)
