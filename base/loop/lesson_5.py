# # a, b, -> 5, 7-> 1,2,3,4,5
# from basic.lesson_6 import result
#
# a = int(input("биринчи сан: "))
# b = int(input("экинчи сан: "))
#
# summ = 0
# summ_jup = 0
# summ_tak = 0
# for i in range(a, b + 1):
#     summ += i
#     if i % 2 == 0:
#         summ_jup += i
#     else:
#         summ_tak += i
#
# print(f"S = {summ}")
# print(f"S = {summ_jup}")
# print(f"S = {summ_tak}")
#
# #1, 5 -> 1,2,3,4,5 -> 1, 4, 9, 16, 25.
# result = []
# for i in range(a, b + 1):
#     result.append(i ** 2)
# print(result)
#
#
# #список генератор
#
# a = int(input("a: ")) # 4
# b = int(input("b: ")) # 5
#
# #result = [ i ** 2 for i in range(a, b + 1)]
# print([ i ** 2 for i in range(a, b + 1)])
#
# people = ["asan", "uson", "astra", "nazira", "ali"]
nums = [123, 43, 545, 666, 776, 6, 7, 7, 7]
#
# result = [person for person in people if len(person) >= 5]
# numbers = [num for num in nums if num % 2 != 0]

res_1 = [num ** 2 if num % 2 == 0 else num for num in nums]

# print(result)
# print(numbers)
print(res_1)