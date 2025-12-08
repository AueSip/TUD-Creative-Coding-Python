import py5
import py5_tools
from processing.sound import SoundFile

soundfile = None


def playSound(soundName,sktch):
    global soundfile
    soundfile = SoundFile(sktch, soundName)
    soundfile.play()

