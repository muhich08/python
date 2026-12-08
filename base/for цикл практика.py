# # # python цикл for боюнча тапшырмалар
#
# #1
# for i in range(1, 10):
#     print(i)
#
# #2
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
# for i in numbers:
#     if i % 2 != 0:
#        print(i)
#
# #3
# for i in range(-10,0):
#     print(i)
#
# #4
# i = int(input("i: "))
# for a in range(i):
#     print(a)
# # 5
# i = ("салам", "салам", "салам", "салам", "салам")
# for n in i:
#     print(n)
#
# for i in range(5):
#     print("салам")
#
# #6
# s = 0
# for i in range(1, 10):
#     s = s + i
#
# print("Суммасы:", s)
#
# #7
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30]
# for i in numbers:
#     if i % 2 == 0:
#        print(i)
#
# #8
# n = int(input("n: "))
# for i in range(1,11):
#    print(n, "x", i, "=", n*i)
#
# #9
# i = 0
# while i < 50:
#      if  i % 5 == 0:
#          print(i)
#      i = i + 1
#
# #10
# numbers = [4, 7, 2, 9, 1, 6]
# for i in numbers:
#     print(i)

# #while true боюнча тапшырма
# #1
# s =  0
# while True:
#      n = int(input("сан киргиз: "))
#      if n == 0:
#          break
#      if n < 0:
#          continue
#      if n % 2 == 0:
#          print(n)
#          s = s + 1
# print("жуп сандардын саны:", s)
#
# #2
# p = "admin123"
# for i in range(5):
#     n = input("сыр созду киргиз: ")
#     if n == p:
#         print("кирууго уруксат! ")
#         break
# else:
#     print("аккаунт боготтолду: ")
#
#
# #3
# s = 0
# while True:
#     n = int(input("сан киргиз: "))
#     if n == 0:
#         break
#     if n < 0:
#         continue
#     if n % 3 == 0:
#         s = s + n
#
# print("суммасы:", s)











# num1 = int(input('Введите первое число: '))
# operator = input('Выберите оператора (+: -: *: /: ' )
# num2 = int(input('Введите второе число: '))
#
# if operator == '+':
#     summa = num1 + num2
#     print(f' {num1} + {num2} = {summa}')
#
# elif operator == '-':
#     summa = num1 - num2
#     print(f' Результат: {num1} - {num2} = {summa}')
#
# elif operator == '*':
#     summa = num1 * num2
#     print(f' рузультат: {num1} * {num2} = {summa}')
#
# elif operator == '/':
#     summa = num1 / num2
#     print(f" рузултат: {num1} / {num2} = {summa}")
#
# else:
#     print("мындай оператор жок! ")




# n = int(input("выберите один день: "))
#
# if n == 1:
#     print("выбран понидельник")
# elif n == 2:
#     print("выбран вторник")
# elif n == 3:
#     print("выбран среда")
# elif n == 4:
#     print("выбран четверг")
# elif n == 5:
#     print("выбран пятница")
# elif n == 6:
#     print("выбран суббота")
# elif n == 7:
#     print("выбран восскресенья")
# else:
#     print("неверный формат")



l = input("ведите логин: ")
p = input("ведите пароль: ")

if l == "admin" and p == "12345":
    print("правильно вы зашли в систему!")

elif l != "admin":
    print("неверный логин!")

elif p != "12345":
    print("неверный пароль!")

else:
    print("призошло ошибка!")