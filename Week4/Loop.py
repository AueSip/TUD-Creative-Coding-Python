import py5
import math


def setup():
    py5.size(500, 500)
    global angle, hei, adj, sizex, sizey
    sizex =500
    sizey =500
   
    xdir = 1
    ydir = 1
    
    hei = math.sin(math.radians(angle)) * 65
    adj = math.cos(math.radians(angle)) * 65
    print(hei)

str_len = 65
angle = 70
hei = 0
adj = 0

def draw():
    draw_loop(1000)
#draw the specified flower
def draw_loop(count):
  x = sizex/2
  y = sizey/2
  for i in range(count):
     if i % 2 == 0:
        py5.fill(py5.random(0,255),py5.random(0,255),py5.random(0,255))
        py5.ellipse(x,y,100,50)
        x +=  ranret(x) * check_dir(x,sizex)
        y +=  ranret(y) * check_dir(y,sizey)
        print(x,y)
       
       

def check_dir(valx,size):
   if valx >= size:
      print("FLIPPED")
      return -1
     
   else:
      return 1

def ranret(val):
    val = py5.random(1,10)
    return val





py5.run_sketch()

