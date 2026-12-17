import turtle
import random
t = turtle.Turtle()
t.speed(0)

def cattywampus(gfdoiu):
  t.circle(10, steps=gfdoiu)

gfdoiu = input("why, why, why, are you asking me?")
  
for i in range(1000):
  cattywampus(gfdoiu)
  t.forward(10+i)
  t.right(32)
