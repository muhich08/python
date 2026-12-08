msg = ["Я изучаю python", "Кодить весело", "python это круто", "учу циклы"]
for index, value in enumerate(msg):
    print(f"{index}. {value} {"КЛЮЧЕВЫЕ СЛОВЫ" if "python"  in value else ""}")

name = "python"
for index, value in enumerate(name):
    print(index, value)