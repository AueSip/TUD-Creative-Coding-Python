cheatcode = "POWERUP_HEALTH_MAX"

def splitCheatCode(word):
    #Array of Text
    textArr = (word.split("_"))
    finalMessage = ""
    for var in textArr:
        finalMessage += var
    print(finalMessage)

def findWordByIndex(word,index):
    #Array of Text
    textArr = (word.split("_"))
    print(textArr[index])

def replaceCheatCode(word):
    #Array of Text
    finalMessage = (word.replace("_", " "))
    print(finalMessage)
    
splitCheatCode(cheatcode)
replaceCheatCode(cheatcode)
findWordByIndex(cheatcode, 0)
findWordByIndex(cheatcode, 1)
findWordByIndex(cheatcode, 2)