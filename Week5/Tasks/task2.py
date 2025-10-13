dialogue = "Greetings, traveler! I have a quest for you. Find the ancient sword in the dark forest."

#extracts sentence
def extractSentence(chat):
    finalMessage = ""
    indx = chat.find("!")
    finalMessage = chat[:indx + 1]
    print(finalMessage)

#extracts the last twenty characters
def extractLastTwenty(chat):
    finalMesssage = chat[-20:]
    print(finalMesssage)

#extracts every second character in a dialogue
def extractEverySecondCharacter(chat):
    indexSize = len(dialogue)
    finalMesssage = ""
    for i in range(indexSize):
        if i % 2 == 0:
            finalMesssage += chat[i:i+1]
    print(finalMesssage)

##extracts the word quest
def extractTheWordQuest(chat):
    finalMessage = ""
    index = chat.find("quest")
    wordlength = len("quest") + 1
    finalMessage = chat[index:index + wordlength]
    print(finalMessage)

extractSentence(dialogue)
extractLastTwenty(dialogue)
extractEverySecondCharacter(dialogue)
extractTheWordQuest(dialogue)