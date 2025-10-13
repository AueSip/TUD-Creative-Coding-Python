import py5

size = [600, 600]
scale = 5
def setup():
    py5.size(size[0],size[1])
    py5.rect_mode(py5.CENTER)

    random_script("Circle", scale)
    random_script("Rectangle", scale + 25)
    random_script("Triangle", scale + 50)
    
    
    
def mouse_pressed():
    py5.rect(py5.mouse_x,py5.mouse_y,10,10)

def random_script(newshape:str, scaleoffset:int):
    i = 0
    y = 0
    for i in range(size[0]):
        if i % scaleoffset == 0:
            for y in  range(size[1]):
                if y % scaleoffset == 0:
                    py5.fill(py5.random_int(255),py5.random_int(255), py5.random_int(255))
                    chosenShape(newshape, i, y)


                    
                    print(i,y)

def chosenShape(shape:str, i:int, y:int):
    match shape:
        case "Circle": 
            py5.circle(i, y, 20)
        case "Rectangle": 
            py5.rect(i, y, i+scale, y+scale)
        case "Triangle": 
            py5.triangle(i, y, i - scale, y - scale, i + scale, y - scale)
    
py5.run_sketch()
