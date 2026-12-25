import turtle

# إعداد الشاشة
screen = turtle.Screen()
screen.title("علم مصر - Egypt Flag")
screen.bgcolor("skyblue")  # لون خلفية خفيف عشان اللون الأبيض في العلم يبان

pen = turtle.Turtle()
pen.speed(3)

# دالة لرسم مستطيل بلون محدد
def draw_rectangle(color, x, y, width, height):
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    pen.color(color)
    pen.begin_fill()
    for _ in range(2):
        pen.forward(width)
        pen.right(90)
        pen.forward(height)
        pen.right(90)
    pen.end_fill()

# أبعاد العلم
flag_width = 450
stripe_height = 100
start_x = -225
start_y = 150

# 1. اللون الأحمر (فوق)
draw_rectangle("#FF0000", start_x, start_y, flag_width, stripe_height)

# 2. اللون الأبيض (في النص)
draw_rectangle("#FFFFFF", start_x, start_y - stripe_height, flag_width, stripe_height)

# 3. اللون الأسود (تحت)
draw_rectangle("#000000", start_x, start_y - (2 * stripe_height), flag_width, stripe_height)

# 4. رسم نسر صلاح الدين باللون الذهبي في المنتصف
pen.penup()
pen.goto(0, -35)
pen.color("#C09300")
pen.pendown()

# جسم النسر وأجنحته (شكل مبسط وأنيق)
pen.begin_fill()
pen.goto(-25, 25)
pen.goto(-10, 20)
pen.goto(0, 35)   # رأس النسر
pen.goto(10, 20)
pen.goto(25, 25)
pen.goto(15, -25)
pen.goto(0, -35)
pen.goto(-15, -25)
pen.goto(-25, 25)
pen.end_fill()

# إخفاء السهم في النهاية
pen.hideturtle()
turtle.done()
