# dict генераторы
nums =[i for i in range(1, 10)]

"""
{1: 1, 2: 4, 3: 9
"""

people = ["ronaldo", "messi", "salah", "suares"]

a = {num: num ** 2 for num in range(1, 10)}
b = {person: f"lenght={len(person)}" for person in people if len(person) > 5}
print(b)

