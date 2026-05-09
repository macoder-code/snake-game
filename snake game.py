import turtle

import time,random

life =3

#score
score = 0
delay = 0.1

#window
window = turtle.Screen()
window.title("snake game")
window.bgcolor("dodger blue")
window.setup(width=1200,height=600)
window.tracer(0)


#generating a snake
head = turtle.Turtle()
head.shape("square")
head.color("violet")
head.penup()
head.goto(0,0)
head.direction = "up"


#movement of snake
def go_up():
    if head.direction != "down":
        head.direction = "up"
def go_right():
    if head.direction != "left":
        head.direction = "right"
def go_down():
    if head.direction != "up":
         head.direction = "down"
def go_left():
    if head.direction != "right":
        head.direction = "left"
def move():
    if head.direction == "up":
        head.sety(head.ycor() + 20)
    if head.direction == "right":
        head.setx(head.xcor() + 20)
    if head.direction == "down":
        head.sety(head.ycor() - 20)
    if head.direction == "left":
        head.setx(head.xcor() - 20)
window.listen()
window.onkeypress(go_up,  "Up")
window.onkeypress(go_down,  "Down")
window.onkeypress(go_right,  "Right")
window.onkeypress(go_left, "Left")

speed =0.1
#generateting food

food = turtle.Turtle()
food.shape("circle")
food.color("red")
food.penup()
food.direction = "stop"
food.goto(0,100)
tail=[]

food2 = turtle.Turtle()
food2.shape("circle")
food2.color("yellow")
food2.penup()
food2.direction = "stop"
food2.goto(0,100)

food1 = turtle.Turtle()
food1.shape("circle")
food1.color("purple")
food1.penup()
food1.direction = "stop"
food1.goto(0,100)


while True:
    if head.distance(food) < 20:
        food.goto(random.randint(-280, 280), random.randint(-280, 280))
        new_segment = turtle.Turtle()
        new_segment.shape("square")
        new_segment.color("red")
        new_segment.penup()
        tail.append(new_segment)
        score+=1
        speed /=1.5

    if head.distance(food2) < 20:
        food2.goto(random.randint(-280, 280), random.randint(-280, 280))
        new_segment = turtle.Turtle()
        new_segment.shape("square")
        new_segment.color("red")
        new_segment.penup()
        tail.append(new_segment)
        score += 1
        speed /=2
    if head.distance(food1) < 20:
        food1.goto(random.randint(-280, 280), random.randint(-280, 280))
        new_segment = turtle.Turtle()
        new_segment.shape("square")
        new_segment.color("red")
        new_segment.penup()
        tail.append(new_segment)
        score += 1
        speed +=0.05
        #move the segments

    for i in range(len(tail) -1,  0,  -1):
        tail[i].goto (tail[i - 1].xcor(),tail[i - 1].ycor())

    if len(tail) > 0:
        tail[0].goto(head.xcor(),head.ycor())
        #boarder colision

    if head.xcor() > 600 or head.xcor() < -600 or head.ycor() > 600 or head.ycor() < -300 or head.ycor() > 300:
        head.goto(0,0)
        head.direction = "up"
        for segment in tail:
            segment.goto(1000000000000,1000000000000000)
        tail.clear()
        life-=1
#tail colision
    for iin in range(1,len(tail)):
        if head.distance(tail[iin]) < 20:
            head.goto(0, 0)
            life-=1
            head.direction = "up"
            for segment in tail:
                segment.goto(1000000000000, 1000000000000000)
            tail.clear()


    if score>10:
        print("victory")
        break
    if life==0:
        print("haha you lose loser see you sucker")
        break
    move()


    window.update()
    time.sleep(speed)








