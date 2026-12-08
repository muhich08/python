# #функциянын оргументи   оргументтин да эки туру бар бул порядковый и именонный
# def info(name, surname, salary):
#     print(f"name: {name.title()}")
#     print(f"surname: {surname.title()}")
#     print(f"salary: {salary}")
#
#
# info("arsen", "kenjegulov", 100_000)
# info(surname="kenjegulov", name="arsen", salary=100_000)
# info("arsen", surname="kenjegulov", salary=100_000)

def full_name(first_name, last_name, middle_name = ""):
    print(
        f"{last_name} {first_name}"
        if len(middle_name) == 0
        else f"{last_name} {first_name} {middle_name}"
    )

full_name("arsen", last_name = "kenjegulov")
full_name(middle_name="kenjegulovich", last_name="kenjegulov", first_name="arsen")