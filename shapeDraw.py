#Github - 22ishaq

import turtle

# Screen set-up
screen = turtle.Screen()
screen.title("Shape Selector")
screen.bgcolor("black")

# Create the turtle
t = turtle.Turtle()
t.shape("turtle")
t.speed(10)

# Ask user for mood
mood = screen.textinput("Hello", "How are you feeling today?")

# Decide mood color and pattern
mood = mood.lower() if mood else ""

if any(word in mood for word in ["happy", "joy", "excited", "great", "good", "awesome"]):
    color = "yellow"
    shape = "star"
elif any(word in mood for word in ["sad", "down", "blue", "tired", "upset"]):
    color = "blue"
    shape = "circle"
elif any(word in mood for word in ["angry", "mad", "furious", "frustrated"]):
    color = "red"
    shape = "spiral"
elif any(word in mood for word in ["calm", "relaxed", "peaceful", "chill"]):
    color = "green"
    shape = "flower"
else:
    color = "purple"
    shape = "random"

# Draw pattern based on mood
t.color(color)

def draw_star(size):
    for _ in range(5):
        t.forward(size)
        t.right(144)

def draw_circle_pattern():
    for i in range(36):
        t.circle(50)
        t.right(10)

def draw_spiral():
    for i in range(100):
        t.forward(i * 2)
        t.right(91)

def draw_flower():
    for i in range(36):
        t.circle(60)
        t.right(10)

# Draw the selected shape
if shape == "star":
    draw_star(150)
elif shape == "circle":
    draw_circle_pattern()
elif shape == "spiral":
    draw_spiral()
elif shape == "flower":
    draw_flower()
else:
    # random pattern
    for i in range(50):
        t.forward(i * 5)
        t.right(123)

# Finish
t.hideturtle()
turtle.done()