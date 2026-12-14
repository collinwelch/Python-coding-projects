# Name: Collin Welch
# Course: CS160
# Date: 11/6/26
# Description: This programs draws a hypnotic pattern with turtle graphics

import turtle
turtle.showturtle() 

# side refers to the length of each side
# counter refers to how many times the while loop will run
side = 2
counter = 0
# The while loop will draw a line forward, turn it 90 degrees, and increment by 2 for each new line
while counter < 20:
    turtle.forward(side)
    side += 5
    turtle.left(90)
    counter += 1

turtle.done()

