#1
n = [x for x in range(1, 21)]
print(n)

#2
n = [x  for x in  range(1, 51) if x % 2 == 0]
print(n)

#3
n = [x for x in range(1, 51) if x % 2 != 0]
print(n)

#4
n = [x ** 2 for x in range(1, 51)]
print(n)

#5
w = ["python", "apple", "banana"]
l = [len(w) for w in w]
print(l)

#6
n = [-5, 10, -3, 7, 0, 15, -8]
p = [x for x in n if x > 0]
print(p)

#7
n = [x for x in range(1, 101) if x % 3 == 0]
print(n)

#8
n = [1, 2, 3, 4, 5]
r = [x * 5 for x in n]
print(r)

#9
n = [-5, 10, -3, 7, 0, 15, -8]
b = [x for x in n if x < 0]
print(n)

#10
s = [x ** 2 for x in range(1, 51) if x % 2 == 0]
print(s)