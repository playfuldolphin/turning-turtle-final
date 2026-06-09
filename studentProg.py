# Turtle Angles - Noah Wilson
# Takes 5 angle inputs and draws lines with the turtle

import turtle

for i in range(5):
    angle = int(input("Enter a number: "))
    turtle.left(angle)
    turtle.forward(100)
