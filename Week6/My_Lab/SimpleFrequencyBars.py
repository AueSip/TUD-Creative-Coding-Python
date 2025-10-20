import py5
import math
import py5_tools
from processing.sound import SoundFile
from processing.sound import FFT


#Reads visual amplitude of sound file and displays it as a circle
def setup():
    py5.size(400,400)
    global width
    width = 400
    global height 
    height = 400
    global soundfile
    global fft

    soundfile = SoundFile(py5.get_current_sketch(),"pew-pew-81279.mp3")
    soundfile.loop()

    fft = FFT(py5.get_current_sketch(), 64)
    fft.input(soundfile)
    
def draw():
    py5.background(220)
    fft.analyze()
    for i in range(64):
        band_amplitude = fft.spectrum[i]
        bar_height = py5.remap(band_amplitude,0,0.5,0,py5.height)
        py5.rect(i* 2, py5.height - bar_height,12,bar_height*3)

  
   
   

py5.run_sketch()

