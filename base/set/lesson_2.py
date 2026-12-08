# set генераторы

# b = list(range(1, 30, 3))
# a = {i for i in b}
# print(a)

a = {i for i in [1, 2, 3, 4, 1 ,1] if i % 2 == 0}
print(a)