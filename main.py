# файлдардын ичиндеги данныйларды окуу

#file = open(file="data.txt", encoding="utf-8")
# print(file.read())
# print(file.readlines())
# print(file.readlines())

#print(file.read())


# with open(file="files/data.txt", mode="r", encoding="utf-8") as file:
#     print(file.read())
#
# print(file.close())

#try, except, finally.
# try деген бул if ке окшогон ичинде код эазылат

#

#try:
#     file = open(file="files/data.txt", mode="r" , encoding="utf-8")
#     print(file.read())
# except FileNotFoundError:
#     print("невозможно открывть файл! ")
# finally:
#     print("finished")


# try:
#     number = int(input("number: "))
#     print(number)
# except TypeError:
#     print("вудите число")
# except ValueError:
#     print("вудите число")

#
#
# try:
#     with open(file="files/ata.txt", mode="a", encoding="utf-8") as f:
#         f.write("ruby")
#         # f.write("moooh\n")
#         # f.writelines(["mooh\n ty\n geniy"])
# except FileNotFoundError:
#     print("такой файл или такая папкане существует! ")

# numbers = (i for i in range(10))
#
# nums = (i ** 2 for i in range(10))
# print(list(nums))
# # for num in nums:
# #     print(num)


# жаны функция map()

# nums = map(int, ["1", "2", "3"])
# print(nums)
# print(next(nums))
# print(next(nums))
# print(next(nums))


# a, b, c = map(lambda x: int(x) ** 2, input("a, b, c: ").split())
# print(a, b, c)

# a, b
#a, b = map(int, input().split())
# nums = [int(x) for x in input().split()]
# a = [0]
# b = [0


# nums = [4, 1, 3, 5, 2, 6, 8, 1]
# people_ = ["arsen", "baha", "sultan", "aidar"]
# print(people_)
# people_.sort(reverse=True)
# print(people_)



# people_ = ("arsen", "baha", "sultan", "aidar")
# print(people_)
# res = sorted(people_)
# print(people_)
# print(res)

# адский код догу тамгалардын саны текшеруу
# user_1 = "arsen"
# user_2 = "aidar"
#
# print(ord("A"))
# print(ord("i"))
# print(ord("r"))
#
# print("user_1:" if user_1 > user_2 else "user_2:")


# nums = [432, 3, 46, 545, 6, 345, 43, 532, 4]
# people = ["muras","alia","arnas"]
# sorted_nums = sorted(people, key=lambda x: x[3])
# print(sorted_nums)

# def func(x: int) -> int:
#     return x % 100 // 10
#
# sorted_nums = sorted(nums, key= func)
# print(sorted_nums)
#
# nums.sort(key=lambda x: x % 10)
# print(nums)

# all(), any()

# data = ["", [], {}, (), 1]
# #        1   0   0   0   1
# res = any(data)
# print(res)

# data = [5, 31, 12, -1]
#
# if all(i > 0 for i in data):
#     print("все число положительные")
#
# if any(i % 2 == 0 for i in data):
#     print("есть хотя бы одно четное число")

