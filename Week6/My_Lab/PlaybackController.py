import py5
import math
import py5_tools
from processing.sound import SoundFile

#Sound volume changes based on mouse pos
def setup():
    global soundfile
    py5.size(400,400)

    soundfile = SoundFile(py5.get_current_sketch(),"pew-pew-81279.mp3")
    soundfile.loop()
    
def draw():
   

    rate = py5.remap(py5.mouse_y, 0.0, py5.height, 0.5, 2.0)
    soundfile.rate(rate)

    py5.background(220)
    py5.text(f"Rate: {rate:.2f}", 50, 150)
    py5.rect(50, 150, 30 , rate * 300)

py5.run_sketch()

