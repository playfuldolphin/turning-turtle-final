# Turtle Angles - Noah Wilson
# Takes 5 angle inputs and draws lines with the turtle

import turtle

t = turtle.Turtle()

for i in range(5):
    angle = int(input("Enter a number: "))
    t.left(angle)
    t.forward(100)
