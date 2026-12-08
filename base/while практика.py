# #
# i = 20
# while i > 1:
#     if i % 2 == 0:
#         print(i)
#     i = i - 1
# #
# summa = 0
# i = 0
# while i < 10:
#     summa = summa + i
#     i = i + 1
#     print(i)
# print(f"summa: {summa}")
# #
# while 0 < n:
#     print(n)
#     n = n-1

##1
#i = 0
# while i < 10:
#     print(i)
#     i = i + 1
# #2
# i = 0
# while i < 20:
#     print(i)
#     i = i + 1
# #3
# i = 10
# while i > 0:
#     print(i)
#     i = i - 1
# #4
# summa = 0
# i = 0
# while i < 10:
#     summa = summa + i
#     i = i + 1
#     print(i)
# print(summa)
#
# #5
# i = 0
# while i < 20:
#      if  i % 2 == 0:
#          print(i)
#      i = i + 1
# #6
# i = 0
# while i < 15:
#      if i % 2 != 0:
#          print(i)
#
# #7
# i = 1
# while i < 100:
#    if i % 10 == 0:
#        print(i)
#    i = i + 1
# #8
# i = 1
# while i < 50:
#     if i % 3 == 0:
#        print(i)
#     i = i + 1
# #9
# i = 1
# while i <= 10:
#     print(i, "квадраты =", i ** 2)
#     i = i + 1


# #цикл while
# #1
# i = 0
# while i < 10:
#     print(i)
#     i = i + 1
#
# #2
# i = 10
# while i > 0:
#     print(i)
#     i = i - 1
#
#
# 3
# i = 0
# while i < 30:
#     if i % 2 == 0:
#         print(i)
#     i = i + 1
#
# #4
# i = 0
# while i < 30:
#     if i % 2 != 0:
#        print(i)
#     i = i + 1
#
# #5
# i = 0
# while i < 50:
#     if i % 5 == 0:
#       print(i)
#     i = i + 1
#
# #6
# s = 0
# i = 0
# while i < 50:
#     s = s + i
#     i = i + 1
#     print(i)
# print(s)
#
# #7
# s = 0
# i = 0
# while i < 50:
#     if i % 2 == 0:
#        s = s + i
#        print(i)
#     i = i + 1
# print(s)
#
# #8
# i = 1
# while i <= 10:
#     print(i, "квадраты =", i * i)
#     i = i + 1
#
# #9,10
# s = 0
# n = int(input("n санын киргиз: "))
# i = 1
# while i <= n:
#     s = s + i
#     print(i)
#     i = i + 1
# print(s)
#
# #11
# i = 0
# while True:
#    if  i > 0:
#       print(i)
#    i = int(input("n: "))
#    if i == 0:
#        print("0 токтотту")
#        break
#
# #12
# n = int(input("n: "))
# while n >= 0:
#     print(n)
#     n = int(input("n: "))
# print("терс сан токтотту: ")
#
# #13
# p = input("Сырсөздү киргиз: ")
#
# while p!= "admin123":
#     print("Сырсөз туура эмес!")
#     p = input("Кайра киргиз: ")
#
# print("Кирүүгө уруксат!")
#
# #14
# n = int(input("1ден 10го чейинки сан киргиз: "))
#
# while n < 1 or n > 10:
#     n = int(input("Кайра киргиз: "))
#
# print("Туура сан киргизилди!")
#
# #15
# i = 1
# s = 0
#
# while i <= 5:
#     n = int(input("Сан киргиз: "))
#     s = s + n
#     i = i + 1
#
# print("Суммасы:", s)
#
# #16
# s = 0
# n = int(input("Сан киргиз: "))
#
# while n != 0:
#     s = s + n
#     n = int(input("Сан киргиз: "))
#
# print("Суммасы:", s)
#
# #17
# i = 0
# s = int(input("сан киргиз: "))
# while s != 0:
#     if s % 2 == 0:
#         i = i + 1
#     s = int(input("сан киргиз: "))
# print("жуп сандардын саны:", i)
#
# #18
# c = 0
# n = int(input("Сан киргиз: "))
#
# while n != 0:
#     if n > 0:
#         c += 1
#
#     n = int(input("Сан киргиз: "))
#
# print("Оң сандардын саны:", c)
#
# #19
# n = int(input("Сан киргиз: "))
# i = 1
#
# while i <= 10:
#     print(n, "x", i, "=", n * i)
#     i += 1
#
# #20
# n = int(input("Жашырылган санды тап: "))
#
# while n != 7:
#     print("Туура эмес! ")
#     n = int(input("Башка сан киргиз: "))
#
# print("Сан табылды!")