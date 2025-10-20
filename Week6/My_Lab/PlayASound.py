import py5
import math
import py5_tools
from processing.sound import SoundFile

#Sound Plays once mouse clicked
def setup():
    global soundfile
    py5.size(400,400)

    soundfile = SoundFile(py5.get_current_sketch(),"pew-pew-81279.mp3")

    
def draw():
    py5.background(220)
    py5.text("Playing Sound!", 50, 150)

def mouse_pressed():
    soundfile.play()



py5.run_sketch()

