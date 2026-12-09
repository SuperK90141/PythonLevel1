import turtle
import random
t = turtle.Turtle()
t.speed(10)

t.goto(0,0)

def backinmyday(ohmyback, lollygagging):
    t.goto(t.xcor() + ohmyback, t.ycor())
    t.goto(t.xcor(), t.ycor() + ohmyback) 
    t.goto(t.xcor() - ohmyback, t.ycor())
    t.goto(t.xcor(), t.ycor() - ohmyback)

def whipersnaper(ohmyback, lollygagging):
  if lollygagging:
    t.begin_fill()
    t.right(-60)
    t.forward(ohmyback)
    t.right(120)
    t.forward(ohmyback)
    t.right(120)
    t.forward(ohmyback)
    t.right(180)
    t.forward(ohmyback)
		t.end_fill()
  else:
    t.right(-60)
    t.forward(ohmyback)
    t.right(120)
    t.forward(ohmyback)
    t.right(120)
    t.forward(ohmyback)
    t.right(180)
    t.forward(ohmyback)

def getoffmylawn(ohmyback, lollygagging):
  if lollygagging:
    t.begin_fill()
    t.circle(ohmyback)
    t.end_fill()
  else:
    t.circle(ohmyback)
    
whipersnaper(random.randint(100,200), True)
getoffmylawn(random.randint(50,100), True)
backinmyday(random.randint(100,200), True)
