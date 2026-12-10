import turtle
import random
t = turtle.Turtle()
t.speed(10)

t.goto(0,0)

def backinmyday(ohmyback, lollygagging, red, green, blue):
    t.color(red, green, blue)
    if lollygagging:
      t.begin_fill()
      t.goto(t.xcor() + ohmyback, t.ycor())
      t.goto(t.xcor(), t.ycor() + ohmyback) 
      t.goto(t.xcor() - ohmyback, t.ycor())
      t.goto(t.xcor(), t.ycor() - ohmyback)
      t.end_fill()
    else:
      t.goto(t.xcor() + ohmyback, t.ycor())
      t.goto(t.xcor(), t.ycor() + ohmyback) 
      t.goto(t.xcor() - ohmyback, t.ycor())
      t.goto(t.xcor(), t.ycor() - ohmyback)
def whipersnaper(ohmyback, lollygagging, red, green, blue):
  t.color(red, green, blue)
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

def getoffmylawn(ohmyback, lollygagging, red, green, blue):
  t.color(red, green, blue)
  if lollygagging:
    t.begin_fill()
    t.circle(ohmyback)
    t.end_fill()
  else:
    t.circle(ohmyback)
 
def sonnyjim():
  t.penup()
  t.goto(130,-200)
  t.pendown()
  getoffmylawn(random.randint(50,100), True, random.randint(0,255), random.randint(0,255), random.randint(0,255))
  t.penup()
  t.goto(-130,-200)
  t.pendown()
  whipersnaper(random.randint(100,200), True, random.randint(0,255), random.randint(0,255), random.randint(0,255))
  t.penup()
  t.goto(-50,40)
  t.pendown()
  backinmyday(random.randint(100,200), True, random.randint(0,255), random.randint(0,255), random.randint(0,255))
  
sonnyjim()
