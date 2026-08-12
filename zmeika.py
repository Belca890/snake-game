import turtle
import time
import random

#создаем окно
win = turtle.Screen()
win.title("Игра: Змейка")
win.bgcolor("lightgreen")
win.setup(width=600, height=600)
win.tracer(0)

#змейка(голова)
head = turtle.Turtle()
head.shape("square")
head.color("blue")
head.penup()
head.goto(0, 0)
head.direction = "stop" 

#Еда
food = turtle.Turtle()
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

#Счет
score = 0
high_score = 0

#текст для вывода счета
pen = turtle.Turtle()
pen.speed(0)
pen.color("black")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Счет: 0. Рекорд: 0", align= "center", font=("Arial", 18, "bold"))


def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)

    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)

    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)

    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)

#управление с клавиатурой
win.listen()
win.onkeypress(go_up, "Up")
win.onkeypress(go_down, "Down")
win.onkeypress(go_left, "Left")
win.onkeypress(go_right, "Right")

# Хвост змейки(будет расти)
segments = []

#Скорость игры (чем меньше тем быстрее)
delay = 0.15

#Основной цикл игры
while True:
    win.update()

    #Проверяем столкновение со стеной
    if head.xcor() > 290 or head.xcor() < -290 or head.ycor() > 290 or head.ycor() < -290:
        time.sleep(1)
        head.goto(0, 0)
        head.direction = "Stop"

        #Скрываем хвост
        for segment in segments:
            segment.goto(1000, 1000)
        segments.clear()
        
        #Сброс счета
        score = 0
        delay = 0.15
        pen.clear()
        pen.write(f"Счёт: {score} Рекрод: {high_score}", align="center", font=("Arial", 18, "bold"))

    #Проверяем съела ли змея еду
    if head.distance(food) < 20:
        # Перемещаем еду в случайное место
        x = random.randint(-200, 200)
        y = random.randint(-200, 200)
        food.goto(x, y)

        #Добавляем сегмент хвоста
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("blue")
        new_segment.penup()
        segments.append(new_segment)

        #Увеличиваем счет
        score += 10
        if score > high_score:
            high_score = score

        pen.clear()
        pen.write(f"Счёт: {score} Рекрод: {high_score}", align="center", font=("Arial", 18, "bold"))

        # Немного ускоряем игру
        delay *= 0.95

    #Перемещаняем хвост (каждый сегмент за предыдущим)
    for i in range(len(segments) - 1, 0, -1):
        x = segments[i - 1].xcor()
        y = segments[i - 1].ycor()
        segments[i].goto(x, y)

    #Первый сегмент идет в голове
    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x, y)

    move()

    #Проверяем столкновение с хвостом
    for segment in segments:
        if segment.distance(head) < 20:
            time.sleep(1)
            head.goto(0, 0)
            head.direction = "stop"

            #Прячем хвост
            for segment in segments:
                segment.goto(1000, 1000)
            segments.clear()

            #Сброс счета
            score = 0
            delay = 0.15
            pen.clear()
            pen.write(f"Счёт: {score} Рекрод: {high_score}", align="center", font=("Arial", 18, "bold"))

    time.sleep(delay)

#это окно не закрывается автоматически
win.mainloop()
