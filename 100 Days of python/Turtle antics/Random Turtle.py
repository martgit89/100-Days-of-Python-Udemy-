import turtle as t
import random

tim = t.Turtle()
tim.shape("turtle")
colours = ["Blue", "Red", "Green", "Pink", "Yellow", "Purple", "Orange", "Gray"]
directions = [0, 90, 180, 270]
tim.pensize(12)
tim.speed("fastest")

for _ in range(300):
    tim.color(random.choice(colours))
    tim.forward(30)
    tim.setheading(random.choice(directions))