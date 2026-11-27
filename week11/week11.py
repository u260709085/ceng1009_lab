# def fizz_buzz(n):
#     for i in range(1, n+1):
#         if i % 3 == 0 and i % 5 == 0:
#             print("FizzBuzz")
#         elif i % 3 == 0:
#             print("Fizz")
#         elif i % 5 == 0:
#             print("Buzz")
#         else:
#             print(i)
# print(fizz_buzz(16))

# def digit_sum(n):
#     total = 0
#     while n > 0:
#         total = total + n % 10
#         n = n // 10
#     return total
# print(digit_sum(7469))

# def alternate_cases(s):
#     result = ""
#     for i in range(len(s)):
#         if i % 2 == 0:
#             result = result + s[i].upper()
#         else:
#             result = result + s[i].lower()
#     return result
# print(alternate_cases("hello world!"))
# import turtle
# wn = turtle.Screen()
# t = turtle.Turtle()
# t.pensize(3)
# for i in range(3):
#         t.forward(60)
#         t.left(120)
#         t.color("red")
# t.penup()
# t.goto(200,0)
# t.pendown()
# t.color("yellow")
# for i in range(4):
#         t.forward(60)
#         t.left(90)
# t.penup()
# t.goto(300,0)
# t.pendown()
# t.color("blue")
# for i in range(6):
#         t.forward(60)
#         t.left(60)
# wn.exitonclick()

# import turtle
# wn = turtle.Screen()
# t=turtle.Turtle()
# def filled_square(t, size, color):
#     t.fillcolor(color)
#     t.begin_fill()
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#     t.end_fill()
# wn.bgcolor("lightgreen")
#
# for i in range(5):
#     t.penup()
#     t.goto(-165 + i * 70, -25)
#     t.pendown()
#     if i % 2 == 0:
#         filled_square(t, 50, "red")
#     else:
#         filled_square(t, 50, "blue")
# wn.exitonclick()

# import turtle
# wn = turtle.Screen()
# t = turtle.Turtle()
# t.speed(20)
# t.pensize(2)
# def square(t, length):
#     for i in range(4):
#         t.forward(length)
#         t.left(90)
# for i in range(12):
#     square(t, length)
#     t.left(30)
# wn.exitonclick()

# import turtle
# t = turtle.Turtle()
# wn = turtle.Screen()
# t.speed(20)
# def drawSquare(t, size, filled):
#     if filled:
#         t.begin_fill()
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#     if filled:
#         t.end_fill()
#
# wn.bgcolor("lightgreen")
# size = 40
# for row in range(6):
#     for col in range(6):
#         t.penup()
#         t.goto(-120 + col * size, -120 + row * size)
#         t.pendown()
#         drawSquare(t, size, (row + col) % 2 == 0)
#
# wn.exitonclick()


