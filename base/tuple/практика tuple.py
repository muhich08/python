# #1
# s = ("muhammad", "sanjar", "argen", "asan", "uson")
# print(type(s))
# print(s)
#
# #2
# f = ("apple", "banana", "kiwi", "orange", "grape")
# print(f[0])
# print(f[-1])
# print(f[2])
#
# #3
# n = (10, 20, 30, 40, 50, 60, 70)
# print(len(n))
#
# # #4
# # c = ("red", "green", "blue", "yellow")
# # b = input("тус киргиз: ")
# # if b in c:
# #     print("found")
# # else:
# #     print("not found")
#
# #5
# n = (5,10,15,20,25)
# print(sum(n))
#
# #6
# n = (45,12,89,3,67,24)
# print(max(n))
# print(min(n))
#
# #7
# l = ("a", "b", "c", "d", "e", "f", "g")
# print(l[0])
# print(l[1])
# print(l[2])
# print(l[-1])
# print(l[-2])
# print(l[-3])
# print(l[2:4])

#8
n = (1,2,3,2,4,2,5,2)
count = n.count(2)
print(n)

#9
s = ("ali", "aibek", "amina")
print(list(s))
b_list = list(s)
b_list.append("muhich")
print(b_list)

#10
student = ("Ali", 18, "Bishkek", 85)

print("Студенттин маалыматтары:")
print("Аты:", student[0])
print("Жашы:", student[1])
print("Шаары:", student[2])
print("Балл:", student[3])

if student[1] >= 18:
    print("Жашы 18 же андан жогору")
else:
    print("Жашы 18ден кичине")

if student[3] > 50:
    print("Passed")
else:
    print("Failed")

#11
tuple_1 = (1,2,3)
tuple_2 = (4,5,6)
tuple_3 = tuple_1 + tuple_2
print(tuple_3)
print(tuple_3 [::-1])