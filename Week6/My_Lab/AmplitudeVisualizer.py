import py5
import math
import py5_tools
from processing.sound import SoundFile
from processing.sound import Amplitude


#Reads visual amplitude of sound file and displays it as a circle
def setup():
    py5.size(400,400)
    global width
    width = 400
    global height 
    height = 400
    global soundfile
    

    soundfile = SoundFile(py5.get_current_sketch(),"pew-pew-81279.mp3")
    soundfile.loop()

    global amplitude 
    amplitude = Amplitude(py5.get_current_sketch())
    amplitude.input(soundfile)
    
def draw():

    amp = amplitude.analyze()
    circle_size = py5.remap(amp, 0, 0.5, 50, 400)

    py5.background(220)
    py5.circle(width/2,height/2, circle_size)
   

py5.run_sketch()

