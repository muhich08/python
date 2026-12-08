# форматирование строки: метод format() и   f-строки

name = "muhich"
age = 18
# метод format()
print("менин атым {} жана менин жашым {}".format("muhich", 18))
print("менин атым {1} жана менин жашым {0}".format("muhich", 18))
print("{aty}, {aty}, {aty}, менин атым {aty} жана менин жашым {jashy}".format(aty = "muhich", jashy = 17))

# f - строки
print(f"атым {name} жана жашым {age + 5}")
a = 5
b = 4
print(f"{a} + {b} = {a + b}")