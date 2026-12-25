
import turtle

# Create screen
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Colorful Flower")

# Create turtle
flower = turtle.Turtle()
flower.speed(10)
flower.pensize(2)

# Colors for petals
colors = ["red", "orange", "yellow",
          "pink", "purple", "blue"]

# Draw flower petals
for i in range(36):
    flower.color(colors[i % len(colors)])
    flower.circle(80)
    flower.left(10)

# Draw flower center
flower.penup()
flower.goto(0, -10)
flower.pendown()
flower.color("yellow")
flower.begin_fill()
flower.circle(15)
flower.end_fill()

# Draw stem
flower.penup()
flower.goto(0, -10)
flower.setheading(-90)
flower.pendown()
flower.color("green")
flower.pensize(6)
flower.forward(150)

# Finish
flower.hideturtle()
turtle.done()
