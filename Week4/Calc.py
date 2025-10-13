import py5
import math


def setup():
    global angle, hei, adj
    py5.size(500, 500)
    hei = math.sin(math.radians(angle)) * 65
    adj = math.cos(math.radians(angle)) * 65
    print(hei)

str_len = 65
angle = 70
hei = 0
adj = 0

def draw():
    cx = py5.width/2
    cy = py5.height/2
    draw_flowerEpilepsy(cx,cy, 50)
    
#draw the specified flower
def draw_flowerEpilepsy(cx,cy, petal_Count):
    count = petal_Count - 1
    theta_inc = py5.TAU / count
    ewidth = 50
    eheight = 100
    rad = 50
    px = cx
    py = cy
    #for the petal count loop through
    for i in range(petal_Count):
        theta = theta_inc * i
        x = cx + math.sin(theta) * rad
        y = cy - math.cos(theta) * rad
        #change rotation based on division
        if i % 2 == 0:
            ewidth = 50
            eheight = 100
        else:
            ewidth = 100
            eheight = 50
        py5.fill(py5.random(0,255),py5.random(0,255),py5.random(0,255))
        py5.ellipse(px,py,ewidth,eheight)
        px = x
        py = y
    py5.fill(35,40,122)
    py5.circle(cx,cy,50)
py5.run_sketch()
