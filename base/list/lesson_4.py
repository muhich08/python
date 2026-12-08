# append()
names = ['John', 'Michael', 'David']
#names = names + ["arnas"]
names.append('Jackson')
names.append('Jackson')
print(names)

# insert()
names = ['John', 'Michael', 'David']
names.insert(2, 'Jackson')
print(names)

# remove()
names = ['John', 'Michael', 'David']
names.remove('John')
print(names)

names = ['John', 'Michael', 'David', 'vooh']
a = names.pop()
print(a)
print(names)
# pop()

# clear()
names = ['John', 'Michael', 'David']
names.clear()
print(names)

# count()
names = ['John', 'Michael', 'David', "Michael"]
print(names.count('Michael'))

# reverse
names = ['John', 'Michael', 'David']
names.reverse()
print(names)

# sort
names = ['John', 'Michael', 'David']
names.sort()
print(names)
# основные методы списков python деп изде интернеттен