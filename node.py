import random,math
class Node:
 def __init__(self,i,xm,ym,e):
  self.id=i; self.x=random.random()*xm; self.y=random.random()*ym
  self.energy=e; self.type='N'; self.was_CH=0
 def distance(self,x,y): return math.sqrt((self.x-x)**2+(self.y-y)**2)
