# # анонимные функции, lambda функция
#
# # lambda par1, par2,    parn: команда
#
# plus = lambda x, y: x + y
#
# a = [1,2, lambda: print("lambda"), 4, 5]
#
# check_even = lambda x: "Even" if x % 2 == 0 else "Odd"
# print(check_even(4))


#GLOBAL, NONLOCAL, GLOBALS(), LOCALS()

from pprint import pprint
#pprint(globals())

# print(__file__)
# print(__name__)


# SECRET_KEY = "1,2,3,4,5"
# # локальный(locals) деген функциянын ичиндеги переменныйларды корот сырттагы глобальныйларды корбойт.
# # Ал эми глобальный(globals) деген сырттагы переменныларды корот локальныйларды корбойт
# def name(x: int):
#     y = x + 5
#     pprint(locals())
#     return y
#
# #name(4)
#
# if len(SECRET_KEY) > 3:
#     a = 7
#     pprint(locals())
#
# #pprint(globals())

SECRET_KEY = "123456"  # globals

def func():
    global SECRET_KEY
    SECRET_KEY = "hello world"  # locals
    pprint(SECRET_KEY)
# func()
# pprint(SECRET_KEY)

def outer():
    x = 5
    print(x)
    def inner():
        nonlocal x
        x = 10
        print(x)
    inner()
    print(x)

outer()