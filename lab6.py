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
# The while loop will draw a line forward, turn it 90 degrees, 
# draw again while incrementing by 2, and draw another line forward with new increment
while counter < 20:
    turtle.forward(side)
    side += 2
    turtle.left(90)
   # side += 2
   # turtle.forward(side)

    counter += 1

turtle.done()