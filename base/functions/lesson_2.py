
# def info():
#     print("name: muhammad")
#     print("surname: beishenkulov")
#     print("age: 18")
#     print("phone: 0557633345")
#     print("#" * 20)
#
# info()
# info()

# def calculate(a, b = 0, operator = "+"): # a, b operator -> параметры
# параметрлардын эки туру болот бул обезательный параемтр экинчиси бул необезательный параметр
#     if operator == "+":
#         print(f"{a} + {b} = {a+b}")
#     elif operator == "-":
#         print(f"{a} - {b} = {a-b}")
#     elif operator == "*":
#         print(f"{a} * {b} = {a*b}")
#     elif operator == "/":
#         print(f"{a} / {b} = {a/b}")
#     else:
#         print(f'{operator} мындай оператор жок!')


# calculate(5, 10, "+") # 5, 10, + -> оргументы
# calculate(5, 10, "-")
# calculate(5, 10, "*")
# calculate(5, 10, "/")
# calculate(5, 10, ".")
#
# calculate(5)

def check_password(user):
    password = user["password"].lower()
    name = user["first_name"].lower()
    surname = user["last_name"].lower()
    validate = True
    if len(password) < 8:
        print("пароль 8 символдон кичине болбош керек!")
        validate = False
    if name in password:
        print("сиздин паролунузда атыныз колдонулуп жатат")
        validate = False
    if surname in password:
        print("сиздин паролунузда фамилияныз колдонулуп жатат")
        validate = False

    if validate:
        print("сиздин паролунуз ийгиликтуу сакталды")


data = {
    "first name": "Muhammad",
    "last name": "Beishenkulov",
    "password": "muhammad123"
}

check_password(data)