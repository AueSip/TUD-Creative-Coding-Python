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
   

    volume = py5.remap(py5.mouse_x, 0, py5.width, 0.0, 1.0)
    soundfile.amp(volume)

    py5.background(220)
    py5.text(f"Volume: {volume:.2f}", 50, 150)
    py5.rect(50, 150, volume * 300, 30)

py5.run_sketch()

