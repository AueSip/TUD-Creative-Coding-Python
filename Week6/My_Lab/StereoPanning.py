import py5
import math
import py5_tools
from processing.sound import SoundFile

#Sound panning changes based on mouse pos
def setup():
    global soundfile
    py5.size(400,400)

    soundfile = SoundFile(py5.get_current_sketch(),"pew-pew-81279.mp3")
    soundfile.loop()
    
def draw():
   

    pan = py5.remap(py5.mouse_x, 0, py5.width, -1.0, 1.0)
    soundfile.pan(pan)

    py5.background(220)
    py5.text(f"pan: {pan:.2f}", 50, 150)
    py5.circle(pan * 50, 200, 50)

py5.run_sketch()

