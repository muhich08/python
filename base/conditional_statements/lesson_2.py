x = int (input ("x: "))#5
if x % 2 == 0:
    if 0 <= x <= 9:
         print(f"{x} - жуп цифра")
    else:
         print (f"{x} - жуп сан")
else:
    if 0 <= x <= 9:
         print (f"{x} - так цифра")
    else:
         print(f"{x} - так сан")


a = int(input("a: ")) # 4
b = int(input("b: ")) # 9
c = int(input("c: ")) # 10

if a > b:
    if a > c:
        print(f"{a} эн чон сан")
    else:
        print(f"{c} эн чон сан ")
else:
    if b > c:
        print(f"{b} эн чон сан")
    else:
        print(f"{c} эн чон сан")

#оператор elif

print("1) Курс по Python")
print("2) Курс по Go")
print("3) Курс по java")
print("4) Курс по javaScript")

n = int(input("Выберите один пункт "))

if n == 1:
    print("Выбран курс по Python")
elif n == 2:
    print("Выбран курс по Go")
elif n == 3:
    print("Выбран курс по java")
elif n == 4:
    print("Выбран курс по javaScript")
else:
    print("неверный пункт")

x = int(input("x = "))

if x < 0:
    print("x должно быть положительным")
elif 0 <= x <= 9:
    print("x - цифра")
elif 10 <= x <= 99:
    print("x - двузначное число")
elif 100 <= x <= 1000:
    print("x - трехзначное число")
