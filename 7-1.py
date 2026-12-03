import turtle
t = turtle.Turtle()
t.speed()

def backinmyday():
    t.goto(t.xcor() + 100, t.ycor())
    t.goto(t.xcor(), t.ycor() + 100) 
    t.goto(t.xcor() - 100, t.ycor())
    t.goto(t.xcor(), t.ycor() - 100)

def whipersnaper():
    t.goto(t.xcor() + 100, t.ycor())
    t.goto(t.xcor(), t.ycor() + 100) 
    t.goto(t.xcor() - 100, t.ycor())
    t.goto(t.xcor(), t.ycor() - 100)
    t.goto(t.xcor(), t.ycor() + 100)
    t.right(-60)
    t.forward(100)
    t.right(120)
    t.forward(100)
    t.right(-60)

def getoffmylawn():
    t.circle(100)

backinmyday()
whipersnaper()
getoffmylawn()
