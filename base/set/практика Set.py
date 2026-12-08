# #1
# a = set()
# a.add(5)
# a.add(10)
# a.add(15)
# a.add(20)
# print(a)
#
# #2
# b = {1,2,3}
# b.update([4,5,6])
# print(b)
#
# #3
# c = {"алма", "банан", "алмурут", "орук"}
# c.remove("алма")
# print(c)
#
# #4
# n = {10,20,30,40,50}
# n.discard(30)
# print(n)
# n.discard(100)
# print(n)
#
# #5
# m = {"python", "java", "C++", "javascript"}
# m.pop()
# print(m)
#
# #6
# a = {1,2,3,4}
# b = {3,4,5,6}
# union = a.union(b)
# print(union)
#
# #7
# a = {10,20,30,40}
# b = {30,40,50,60}
# intersection = a.intersection(b)
# print(intersection)
#
# #8
# a = {1,2,3,4,5}
# b = {3,4,5,6,7}
# difference = a.difference(b)
# print(difference)
# print(a.difference(b))
#
# #9
# a = {"кызыл", "кок", "жашыл"}
# b = {"жашыл", "сары", "кара"}
# print(a.symmetric_difference(b))
#
# #10
# a = {2,4,6,8,10}
# print(a)
# a.clear()
# print(a)

#1
a = set()
a.add(5)
print(a)
#2
a = {5,6,4,7,8,9}
a.update({23,45,65})
print(a)
#3
a = {"mooh", "muuuh", "miiih"}
a.remove("mooh")
print(a)
#4
b = {25,26,89,67}
b.discard(89)
print(b)
b.discard(167)
print(b)
#5
m = {"ronaldo", "messi"}
m.pop()
print(m)
#