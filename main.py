# import colorgram
import turtle
from turtle import Turtle, Screen
import random

# rgb_colors = []
# colors = colorgram.extract('image.jpg', 16)
# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     new_color = (r, g, b)
#     rgb_colors.append(new_color)
# print(rgb_colors)
color_list = [(203, 34, 66), (71, 116, 151), (228, 161, 193), (150, 184, 70), (151, 160, 164),
              (242, 235, 46), (37, 161, 80), (35, 31, 32), (137, 205, 187), (240, 99, 54),
              (75, 65, 40), (33, 162, 165)]

turtle.colormode(255)
timmy = Turtle()
timmy.speed("fastest")
timmy.penup()
timmy.hideturtle()

timmy.setheading(225)
timmy.forward(350)
timmy.setheading(0)
number_of_dots = 100


for dot_count in range(1, number_of_dots + 1):
    timmy.dot(20, random.choice(color_list))
    timmy.forward(50)

    if dot_count % 10 == 0:
        timmy.setheading(90)
        timmy.forward(50)
        timmy.setheading(180)
        timmy.forward(500)
        timmy.setheading(0)









my_screen = Screen()
my_screen.exitonclick()
print(timmy)

