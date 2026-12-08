# анататция типов
# def info(name: str, age: int):
#     print(name)
#     print(age)
#
# # info("mooh", 23)
#
# # return кайтаруу
#
# def func():
#     print("muhich")
#     return "08"
#
# # msg = (func())
# # print(msg)
#
# def calculate(
#         first_numbar: int,
#         second_numbar: int,
#         operation: str = "+"
# ):
#     if operation == "+":
#         return f'{first_numbar} + {second_numbar} = {first_numbar + second_numbar}'
#     elif operation == "-":
#         return f"{first_numbar} -{second_numbar} = {first_numbar - second_numbar}"
#     else:
#         return f"{operation} мындай оператор жок"
#
# # result = calculate(first_numbar = 1, second_numbar = 3, operation= "-")
# # print(result)
#
# def info(name: str, age: int) -> str:
#     return f"name: {name}, age: {age}"
#
# #print(info("moooh", 23))
#
# def quart(number: int) -> int
#     return number ** 2
#
# # res = quart(number=2)
# # print(res)



def plus(num_1: int, num_2: int) -> int:
    return num_1 + num_2

def minus(num_1: int, num_2: int) -> int:
    return num_1 - num_2

def multiplycation(num_1: int, num_2: int) -> int:
    return num_1 * num_2

def dividecation(num_1: int, num_2: int) -> int:
    return num_1 // num_2

def calculate(num_1: int, num_2: int, operator: str,) -> int | str:
    if operator == '+':
        return plus(num_1, num_2)
    elif operator == '-':
        return minus(num_1, num_2)
    elif operator == '*':
        return multiplycation(num_1, num_2)
    elif operator == '/':
        return dividecation(num_1, num_2)
    else:
        return f"{operator}"

res = calculate(10, 2, operator='-')
print(res)
