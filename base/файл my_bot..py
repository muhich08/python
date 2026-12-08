import turtle
# import pygame
# from random import randint
#
# pygame. init ()
# screen = pygame. display. set_mode ((400, 600))
# clock = pygame. time. Clock()
#
# X = 180
# rocks = [[randint(0, 360), 150 * i] for i in range (4)]
# while True:
#     for e in pygame. event.get():
#        if e.type == pygame. QUIT:
#         raise SystemExit
#     keys = pygame.key.get_pressed ( )
#     X += (keys [pygame.K_RIGHT] - keys [pygame.K_LEFT]) * 8
#     screen. fill((30, 30, 30))
#     pygame. draw. rect(screen, "orange", (X, 500, 40, 80))
#     for rock in rocks:
#         rock [1] = (rock[1] + 6) % 600
#     pygame. draw. rect(screen, "gray", (*rock, 40, 40))
#     pygame. display. flip()
#     clock. tick (60)



import turtle

screen = turtle.Screen()
screen. bgcolor ("black")

tree = turtle. Turtle()
tree. speed (0)
tree.color ("#937cbb")
tree. left (90)
tree. penup()
tree. goto(0, -250)
tree. pendown ()

def draw_tree(branch):
       if branch < 5:
         return
       tree. forward (branch)
       tree.right (25)
       draw_tree(branch * 0.75)
       tree. left (50)
       draw_tree(branch * 0.75)
       tree.right (25)
       tree.backward(branch)
draw_tree(100)
turtle.done()


