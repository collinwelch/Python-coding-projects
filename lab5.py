# Name: Collin Welch 
# Course: CS160 
# Date: 10/26/26 
# Description: This program asks for user input to draw and color a circle with turtle graphics

# Importing the turtle module and showing it on screen
import turtle 
turtle.showturtle()

# Getting input for shapes, including circle radius
shape = turtle.textinput('Input', 'Enter your shape (circle/square/triangle): ')
if shape == 'circle': 
    radius = turtle.numinput('Input', 'Enter the radius of the circle: ')

# Getting input for a shape's color
color = turtle.textinput('Input', 'Enter your color (red/blue/yellow): ')
turtle.pencolor(color)

# Displaying the shape
if shape == 'circle':
    turtle.circle(radius)

if shape == 'square': 
    turtle.forward(50) 
    turtle.setheading(90)
    turtle.forward(50)
    turtle.setheading(180)
    turtle.forward(50)
    turtle.setheading(270)
    turtle.forward(50)

if shape == 'triangle': 
    turtle.forward(50)
    turtle.left(120)
    turtle.forward(50)
    turtle.left(120)
    turtle.forward(50)

# This is to keep the window open after the code has been run
turtle.done()