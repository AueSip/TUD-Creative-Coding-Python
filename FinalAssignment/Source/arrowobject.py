import py5;
import imageresize;

class RythmArrow:
    def __init__(self, img,scale, positionX, positionY, speed):
        self.img = img
        self.scale = scale
        self.positionX = positionX
        self.positionY = positionY
        self.speed = speed
        self.imageFinal = imageresize.ResizeAndReturnImage(img,self.scale,self.scale,self.positionX,self.positionY)


    def update(self):
        self.positionY -= self.speed
        #print(self.positionY)
        #print(self.positionX)

    def display(self):
        py5.push_matrix()
        py5.translate(self.positionX, self.positionY)

        py5.pop_matrix()
        self.imageFinal = imageresize.ResizeAndReturnImage(self.img,self.scale,self.scale,self.positionX,self.positionY)

    def checkpos(self):
        return self.positionY < -60
    
    def ReturnXPos(self):
        return self.positionX
    
    def ReturnYPos(self):
        return self.positionY
    