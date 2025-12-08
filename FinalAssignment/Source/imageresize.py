import py5;

def ResizeAndReturnImage(img, scaleX, scaleY, posX, posY):
    img_copy = img.copy()
    
    img_copy.resize(img.width *scaleX, img.height * scaleY, py5.NEAREST_NEIGHBOR)
    return py5.image(img_copy, posX, posY)