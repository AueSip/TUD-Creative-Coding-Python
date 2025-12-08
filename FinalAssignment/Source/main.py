import py5;
import imageresize;
import arrowobject;
import bpmcalculator;
import time;
import soundplayer;
import random;
import sys
import os

def resource_path(relative_path):
   
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)



def settings():
    py5.size(1280,720)


def setup():
    global sizeX
    global sizeY
    global bpm
    global arrowLeftPos
    global arrowRightPos
    global arrowDownPos
    global arrowUpPos
    global bpmCalculator
    global musicFile
    global wrongFile
    global correctFile
    global songArrows 
    musicFile = resource_path("Music/DwarVeinOG.mp3")
    correctFile = resource_path("Music/Correct.mp3")
    wrongFile = resource_path("Music/Wrong.mp3")
    random.seed(1234)
    global difficulty
    difficulty = 2
    lst = [random.randint(0, 3) for _ in range(229 * difficulty)]


    songArrows = lst

    soundplayer.playSound(musicFile, py5.get_current_sketch())
    global last_time
    global delta_time
    delta_time = 0.0
    last_time = 0.0


    bpm = 74.0 * difficulty
    bpmCalculator =  bpmcalculator.BPMCalculator(bpm) 
    arrowLeftPos = 100
    arrowRightPos = 1070
    arrowDownPos = 420
    arrowUpPos = 740


    sizeX = 1280
    sizeY = 720
    py5.background(0)
    background_path = resource_path("Images/DwarVeinChrimmers.png")
    arrowEPathLeft = resource_path("Images/ArrowELeft.png")
    arrowEPathDown = resource_path("Images/ArrowEDown.png")
    arrowEPathUp = resource_path("Images/ArrowEUp.png")
    arrowEPathRight = resource_path("Images/ArrowERight.png")

    arrowPathLeft = resource_path("Images/ArrowLeft.png")
    arrowPathDown = resource_path("Images/ArrowDown.png")
    arrowPathUp = resource_path("Images/ArrowUp.png")
    arrowPathRight = resource_path("Images/ArrowRight.png")

    global background
    background = py5.load_image(background_path)
    
    
    #empty arrow images
    global emptyArrows

    emptyArrows = [
        py5.load_image(arrowEPathLeft),
        py5.load_image(arrowEPathDown),
        py5.load_image(arrowEPathUp),
        py5.load_image(arrowEPathRight)
    ]
    #full arrow images
    global fullArrows
    fullArrows = [
        py5.load_image(arrowPathLeft),
        py5.load_image(arrowPathDown),
        py5.load_image(arrowPathUp),
        py5.load_image(arrowPathRight)
    ]
    
    

    InitialImageSetup()
   
    
    global spawnedArrows
    spawnedArrows = [

    ]


def InitialImageSetup():
    imageresize.ResizeAndReturnImage(background, 4,4,0,0)
    imageresize.ResizeAndReturnImage(emptyArrows[0],12,12,arrowLeftPos, 25)
    imageresize.ResizeAndReturnImage(emptyArrows[1],12,12,arrowDownPos, 25)
    imageresize.ResizeAndReturnImage(emptyArrows[2],12,12,arrowUpPos, 25)
    imageresize.ResizeAndReturnImage(emptyArrows[3],12,12, arrowRightPos, 25)

def deltaCalculationForNextBPMArrow():
    global last_time
    global delta_time
    current_time = time.time()
    delta_time = current_time - last_time
    last_time = current_time
    val = bpmCalculator.GetArrowCurrentWait()
    val += delta_time
    
    bpmCalculator.SetArrowCurrentWait(val) 
    if bpmCalculator.GetArrowCurrentWait() > bpmCalculator.CalculateBPMInSeconds(bpm):
        bpmCalculator.SetArrowCurrentWait(0)

        #spawns arrow in array based on index value 
        if (len(songArrows) - 1 >= bpmCalculator.GetNextArrow()):
            AddArrowToArray(spawnAnArrow(songArrows[bpmCalculator.GetNextArrow()]))
            bpmCalculator.AddAnotherArrow()



#spawns arrow at specified position based on index
def spawnAnArrow(arrIndex):
    targetIndex = arrIndex
    arrowPosition = 0
    arrowType = "left"
    match arrIndex:
        case 0:
            arrowPosition = arrowLeftPos
        case 1:
            arrowPosition = arrowDownPos
        case 2:
            arrowPosition = arrowUpPos
        case 3:
            arrowPosition = arrowRightPos
        
    spawnedArrow =  arrowobject.RythmArrow(fullArrows[targetIndex], 12,arrowPosition,600,5)
    return spawnedArrow

def AddArrowToArray(arrowToAdd):
    spawnedArrows.append(arrowToAdd)

def draw():
    InitialImageSetup()
    deltaCalculationForNextBPMArrow()
    for x in spawnedArrows:
        x.update()
        x.display()
        if (x.checkpos()):
            spawnedArrows.remove(x)
            soundplayer.playSound(wrongFile, py5.get_current_sketch())

##handle inputs
def key_pressed(key):
    print(key.get_key())
    CheckArrowPositions(key.get_key())


##checks the positions, plays and awards based on it being correct
def CheckArrowPositions(keyName):
    targetLocX = 0
    match keyName:
        case "d":
            targetLocX = arrowUpPos
            print("upFound")
        case "f":
            targetLocX = arrowDownPos
            print("downFound")
        case "j":
            targetLocX = arrowLeftPos
            print("leftFound")
        case "k":
             targetLocX = arrowRightPos
             print("rightFound")

        

    designatedArrow = None
    for x in spawnedArrows:
        if (x.ReturnXPos() == targetLocX):
            designatedArrow = x
            print("found arrow")
            break
    
    if (designatedArrow != None):
        if (designatedArrow.ReturnYPos() <= 60):
            soundplayer.playSound(correctFile, py5.get_current_sketch())
        else:
            soundplayer.playSound(wrongFile, py5.get_current_sketch())
        spawnedArrows.remove(designatedArrow)

py5.run_sketch()