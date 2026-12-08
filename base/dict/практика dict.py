from dict.lesson_1 import student

# #1
# student = {
#     "name": "ali",
#     "age": 21,
#     "city": "bishkek"
# }
# print(student.keys())
# #2
# phone = {
#     "brand": "samsung",
#     "mobile": "s24",
#     "price": 800
# }
# print(phone.values())
# #3
# car = {
#     "brand": "BMW",
#     "year": 2022,
#     "color": "black"
# }
# print(car.items())
# #4
# languages = {
#     "python": 1991,
#     "java": 1995,
#     "C++": 1985
# }
# for key in languages.keys():
#     print(key)
# #5
# prices = {
#     "bread": 30,
#     "milk": 70,
#     "water": 25,
#     "juice": 90
# }
# s = 0
# for value in prices.values():
#     print(value)
#     s += value
# print(s)
# #6
# person = {
#     "name": "aibek",
#     "age": 20,
#     "country": "Kyrgyzstan"
# }
# for key, value in person.items():
#     print(key, "->", value)
# #7
# products = {
#     "lapton": 50000,
#     "mouse": 1000,
#     "keyboard": 2500,
#     "monitor": 15000,
#     "headphones": 3000,
# }
# s = 0
# for values in products.values():
#     print(values)
#     s += values
# print(s)
# #8
# products = {
#     "laptop": 50000,
#     "mouse": 1000,
#     "keyboard": 2500,
#     "monitor": 15000
# }
# for key, value in products.items():
#     if value > 5000:
#        print(value)
# #9
# prices = {
#     "apple": 80,
#     "banana": 120,
#     "orange": 150,
#     "grape": 200,
# }
# s = 0
# for value in prices.values():
#     if value > s:
#         s = value
# print(s)
# #10
# students = {
#     "ali": 85,
#     "aibek": 92,
#     "amina": 78,
#     "bek": 95,
#     "nurai": 88,
# }
# print(students.keys())
#
# print(students.values())
#
# for key, value in students.items():
#     print(key, value)
#
# s = 0
# c = 0
# for value in students.values():
#     s += value
#     c += 1
# a = s / c
# print(a)
#
# for key, value in students.items():
#     if value > 85:
#         print(key, value)
#
# s = 0
# for value in students.values():
#     s += value
#     print(s)

# #1
# a = {
#     "ali": 19,
#     "muhammad": 18,
#     "adil": 23
# }
# print(a)
# #2
# print(a.keys())
# #3
# print(a.values())
# #4
# a["jannat"] = 21
# print(a)
# #5
# a.pop("jannat")
# print(a)
# #6
# for key, value in a.items():
#     print(key, value)
# #7
# b = {
#     "ali": 96,
#     "muhammad": 78,
#     "adil": 23,
# }
# print(b.values())
# #8
# s = 0
# for value in b.values():
#     s += value
# print(s)
# #9
# for value in b.values():
#     if value in b < 100 or value > 80:
#         print(value)
# #10
# dict_1 = {
#     "ali": 96,
#     "muhammad": 78,
# }
# dict_2 = {
#     "alibaba": 65,
#     "muhh": 56,
# }
# dict_3 = {**dict_1, **dict_2}
# print(dict_3)

# students = {
#     "bakbol": [5,4,5,3],
#     "bekbol": [5,3,4,3],
#     "bektemir": [3,4,3,3],
#     "bek": [4,4,4,3]
# }
#
# top_student = ""
# top_avg = 0.0
#
# for name, grades in students.items():
#     avg = sum(grades) / len(grades)
#     if avg > top_avg:
#         top_avg = avg
#         top_student = name
# print(top_student)
# print(top_avg)

# morse_dict = {
#   "А": ".-",
#   "Б": "-...",
#   "В": ".--",
#   "Г": "--.",
#   "Д": "-..",
#   "Е": ".",
#   "Ё": ".",
#   "Ж": "...-",
#   "З": "--..",
#   "И": "..",
#   "Й": ".---",
#   "К": "-.-",
#   "Л": ".-..",
#   "М": "--",
#   "Н": "-.",
#   "О": "---",
#   "П": ".--.",
#   "Р": ".-.",
#   "С": "...",
#   "Т": "-",
#   "У": "..-",
#   "Ф": "..-.",
#   "Х": "....",
#   "Ц": "-.-.",
#   "Ч": "---.",
#   "Ш": "----",
#   "Щ": "--.-",
#   "Ъ": ".--.-",
#   "Ы": "-.--",
#   "Ь": "-..-",
#   "Э": "..-..",
#   "Ю": "..--",
#   "Я": ".-.-"
# }
# message = input("напишите послание: ").upper()
# message_from_morse = ""
#
# for symbol in message:
#     if symbol.isalpha() or symbol.isdigit():
#         message_from_morse += morse_dict.get(symbol)
#     else:
#         message_from_morse += symbol
#
# print(message_from_morse)


#1
s = {x: x ** 2 for x in range(1, 10)}
print(s)

#2
a = {x: x ** 3 for x in range(1, 6)}
print(a)

#3
words = ["Python", "Java", "HTML", "Programming"]
word_length = {word: len(word) for word in words}
print(word_length)

#4
c = {x: x * 2 for x in range(1, 10)}
print(c)

#5
names = ["ali", "aibek", "meerim", "nursultan"]
name = {name: 18 for name in names}
print(name)

#6
e = {x: x ** 2 for x in range(1, 21) if x % 2 == 0}
print(e)

#7
d = {x: x ** 3 for x in range(1, 16) if x % 2 != 0}
print(d)

#8
l = ["a", "b", "c", "d", "e"]
u = {l: l.upper() for l in l}
print(u)

#9
keys = ["name", "age", "city", "country"]
values = ["ali", 20, "bishkek", "Kyrgyxstan"]
keys_values = {keys[i]: values[i] for i in range(len(keys))}
print(keys_values)

#10
temperatures = [0, 10, 20, 30, 40]
fahrenheit = {c: c * 9/5 + 32 for c in temperatures}
print("Задание 10:", fahrenheit)

#11
products = {
    "Phone": 500,
    "Book": 20,
    "Laptop": 1200,
    "Pen": 5,
    "Tablet": 300
}
expensive_products = {
    name: price for name, price in products.items() if price > 100
}
print("Задание 11:", expensive_products)

#12
students = {
    "Ali": 85,
    "Aibek": 45,
    "Meerim": 90,
    "Nursultan": 55,
    "Amina": 75
}
passed_students = {
    name: grade for name, grade in students.items() if grade >= 60
}
print("Задание 12:", passed_students)

#13
words = ["apple", "banana", "python", "hello"]
reversed_words = {word: word[::-1] for word in words}
print("Задание 13:", reversed_words)

#14
divisible_by_three = {
    x: True for x in range(1, 31) if x % 3 == 0
}
print("Задание 14:", divisible_by_three)

#15
products = {
    "Phone": 1000,
    "Book": 150,
    "Laptop": 2500,
    "Mouse": 300,
    "Monitor": 800,
    "Keyboard": 450
}
discounted_products = {
    name: price * 0.9
    for name, price in products.items()
    if price > 500
}
print("Задание 15:", discounted_products)