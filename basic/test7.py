a = {'name': 'Alice', 'age': 30, 'city': 'New York'}
print(a['name'])
print(a.get('age'))
print(a.get('country', 'Not Found'))
print(a.items())
for k,v in a.items():
    print(repr(k),'==>',v)