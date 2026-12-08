"""
one - 1
two - 2
three - 3
four - 4
five - 5

"""
# nums = [1,2,3,3,5,]
# print(nums[0])

# nambers = {
#     "one": 1,
#     "two": 2,
#     "three": 3,
#     "four": 4,
#     "five": 5,
# }
# print(nambers["one"])
# print(nambers.get("six"))

student = {
    "2004.01030": {
        "name": "asan",
        "surname": "emilbekov",
        "age": 25,
        "lessons": {"match": 3.5, "infor": 3.0, "history": 4}
    },
    "2004.01031": {
        "name": "uson",
        "surname": "emilbekov",
        "age": 25,
        "lessons": {"match": 3.7, "infor": 2.0, "history": 3.6}
    },
    "03": {
        "name": "sanzhar",
        "surname": "attokurov",
        "age": 24,
        "lessons": {"match": 2.5, "infor": 2.0, "history": 4}
    },
    "04": {
        "name": "arsen",
        "surname": "kenzhegulov",
        "age": 23,
        "lessons": {"match": 3.5, "infor": 4.0, "history": 4}
    }
}
# for person in student:
#     lessons = student.get(person).get("lessons")
#
#     gpa = 0.0
#     for lesson in lessons:
#         gpa += lessons.get(lesson)
#     gpa = gpa / len(lessons)
#     print(gpa)
#     print("#" * 50)
#     print()

# a = {
#     "apple": "алма",
#     "laptop": "ноутбку"
# }
# # a["laptop"] = "ноутбук"
# a["banana"] = "банан"
# a["banana"] = "ананас"
# print(a)
#
# print(a.keys())
# print(a.values())
# print("алма" in a.values())

# for key, value in a.items():
#     print(key, value)
#
# a.pop("apple")
# print(a)

b = {
    "name": "asan",
    "age": 25,
}
for key, value in b.items():
    print(key, value)
