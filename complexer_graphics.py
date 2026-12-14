import turtle
turtle.showturtle()

radius = 10
while (radius <= 100):
    turtle.circle(radius)
    turtle.penup()
    turtle.forward(10)
    radius += 10
    turtle.pendown()

turtle.done()
