# # тема: python тилинде функциялар менен иштоо
# #1
# def calculate(a, b,):
#     print(f"{a} + {b} = {a+b}")
# calculate(5, 7)
# calculate(8, 9)
#
# #2
# def kvadrat(a):
#     print(f"{a} = {a**2}")
# kvadrat(5)
# kvadrat(8)
#
# #3
# def salam(name):
#     print("салам,", name)
# salam("muhammad")
#
# #4
# def jup_je_tak(a):
#     if a % 2 == 0:
#         print(a, "- jup")
#     else:
#         print(a, "- tak")
# jup_je_tak(5)
# jup_je_tak(8)
#
# #5
# def chon_san(a, b):
#     if a > b:
#         print("a -> chon_san")
#     elif a < b:
#         print("b, -> chon_san")
#     else:
#         print("a,b -> ten_san_eken")
# chon_san(5, 6)
# chon_san(8, 6)
# chon_san(8, 8)
#
# #6
# def cub(a):
#     print(f"{a} ** {3} = {a**3}")
# cub(5)
# cub(8)
#
# #7
# def san(n):
#     for i in range(1, n + 1):
#         print(i)
# san(10)
#
# #8
# def san(a, b, c):
#     print(f"{a} + {b} + {c} = {a+b+c}")
# san(5, 6, 7)
#
# #9
# def anyktoo(a):
#     if a > 0:
#         print("on_san")
#     elif a < 0:
#         print("ters_san")
#     else:
#         print("nol")
# anyktoo(5)
# anyktoo(-1)
# anyktoo(0)
#
# #10
# def tik_tort_burchtuk(a, b):
#     s = a * b
#     print(f"{a} * {b} = {s}")
# tik_tort_burchtuk(5, 4)
# tik_tort_burchtuk(10, 6)

# #1
# def salam():
#    print("salam, python")
# salam()
# salam()
# salam()
# #2
# def calculate(a, b):
#     print(f"{a} + {b} = {a+b}")
# calculate(5, 3)
# #3
# def kvadrat(a):
#     print(f"{a} * {a} = {a*a}")
# kvadrat(4)
# #4
# def jeo_je_tak(a):
#     if a % 2 == 0:
#         print(f"{a} jup_san")
#     else:
#         print(f"{a} tak_san")
# jeo_je_tak(4)
# #5
# def chon_san(a, b):
#     if a > b:
#         print(f"{a} a->chon_san")
#     else:
#         print(f"{b} b->chon_san")
# chon_san(10, 5)
#




# рекурсия
def func_3(number: int) -> None:
    print(f'Down: number = {number}')
    print(f'Up: number = {number}')


def func_2(number: int) -> None:
    print(f'Down: number = {number}')
    func_3(number - 1)
    print(f'Up: number = {number}')



def func_1(number: int) -> None:
    print(f'Down: number = {number}')
    func_2(number - 1)
    print(f'Up: number = {number}')


func_1(3)