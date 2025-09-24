import turtle

# Initialize the turtle screen
wn = turtle.Screen()
wn.bgcolor("lightgray")  # Set background color
wn.setup(width=800, height=800)
wn.tracer(0)  # Turn off screen updates for smoother drawing

# Create a turtle object
pen = turtle.Turtle()
pen.speed(0)  # Set drawing speed to fastest
pen.penup()
pen.goto(0, -150)  # Move to the starting position for the outer circle
pen.pendown()

# Draw the outer black circle
pen.color("black")
pen.begin_fill()
pen.circle(150)
pen.end_fill()

# Draw the inner white circle (part of the logo's structure)
pen.penup()
pen.goto(0, -135)
pen.pendown()
pen.color("white")
pen.begin_fill()
pen.circle(135)
pen.end_fill()

# Draw the four quadrants (blue and white)
pen.penup()
pen.goto(0, 0)
pen.pendown()
pen.setheading(90)  # Point upwards

# Quadrant 1 (Blue)
pen.color("#0070B8")  # BMW blue
pen.begin_fill()
pen.circle(135, 90)  # Draw a quarter circle
pen.goto(0, 0)
pen.end_fill()

# Quadrant 2 (White)
pen.color("white")
pen.begin_fill()
pen.circle(135, 90)
pen.goto(0, 0)
pen.end_fill()

# Quadrant 3 (Blue)
pen.color("#0070B8")
pen.begin_fill()
pen.circle(135, 90)
pen.goto(0, 0)
pen.end_fill()

# Quadrant 4 (White)
pen.color("white")
pen.begin_fill()
pen.circle(135, 90)
pen.goto(0, 0)
pen.end_fill()

# Draw the BMW text
pen.penup()
pen.goto(0, 160)
pen.pendown()
pen.color("white")
pen.write("BMW", align="center", font=("Arial", 40, "bold"))

# Hide the turtle and update the screen
pen.hideturtle()
wn.update()
turtle.done()
