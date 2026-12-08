# # 1
# for i in range(1, 5):
#     for j in range(1,6):
#         print("*", end=" ")
#     print()
# # 2
# for i in range(1,4):
#     for j in range(3):
#         print(i, end=" ")
#     print()
# # 3
# for i in range(3):
#     for j in range(1,5):
#         print(j, end=" ")
#     print()
# # 4
# for i in range(1,6):
#     for j in range(i):
#         print("*", end=" ")
#     print()
# # 5
# for i in range(5, 0, -1):
#     for j in range(i):
#         print("*", end=" ")
#     print()
# # 6
# for i in range(1, 6):
#     for j in range(1, 4):
#         print(f"{i} x {j} = {i * j}")
# # 7
# for i in range(1, 6):
#     for j in range(i):
#         print(i, end=" ")
#     print()
# # 8
# for  i in range(4):
#     for j in range(1, 6):
#         print(j, end=" ")
#     print()
# # 9
# for i in range(1, 4):
#     for j in range(1, 4):
#         print(i, j)
#     print()
# # 10
# for i in range(1, 6):
#     for j in range(1, i + 1):
#         print(j, end=" ")
#     print()
# # 11
# for i in range(5):
#     for j in range(5):
#         if (i + j) % 2 == 0:
#             print("X", end=" ")
#         else:
#             print("O", end=" ")
#     print()
# # 12
# for i in range(1, 11):
#     for j in range(1, 11):
#         print(f"{i} x {j} = {i * j}")
#
#
# import turtle
# import math
# import random
# screen = turtle.Screen()
# screen.bgcolor ("black")
#
# t = turtle.Turtle()
# t. speed (0)
# t. hideturtle()
# t.pensize (1)
#
# colors = ["red", "blue", "lime","yellow",
#           "magenta", "orange", "pink"]
# for i in range(120):
#    t. penup()
#    t. goto(0,
#    0)
#    angle = i * (math.pi * 2) / 120
#    X = 16 * (math.sin(angle) ** 3) * 12
#    y = (13 * math.cos(angle)
#         - 5 * math.cos(2 * angle)- 2
#         * math.cos(3 * angle)
#         - math.cos(4 * angle)) * 12
#    c = random. choice(colors)
#    t. color (c)
#    t. pendown ()
#    t. goto(X, y)
#
#    for _ in range(8):
#        t. forward (6)
#        t. backward (6)
#        t.right (45)
# turtle.done()
#
# for row in range(6):
#     for col in range(7):
#         if ((row == 0 and col % 3 != 0) or
#             (row == 1 and col % 3 == 0) or
#             (row - col == 2) or
#             (row + col == 8)):
#             print("*", end= " ")
#         else:
#             print(" ", end= " ")
#     print()

 
