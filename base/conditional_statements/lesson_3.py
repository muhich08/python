# тернарный условный оператор

a = 10
b = 11

# if a > b:
#     ans = a
# else:
#     ans = b

# ans = f"{a} чон" if a > b else f"{b} чон"

print(f"{a} чон" if a > b else f"{b} чон")
print(a - b if a > b else b - a)

name = input("name: ")
print("короткое имя" if len(name) <= 5 else "длинное имя")