scores = [1500, 2300, 1800, 3200, 2100]

def findMaxScore(scoreval):
    print(f"Max Score is {max(scoreval)}")

def findMinScore(scoreval):
    print(f"Min Score is {min(scoreval)}")

def sortScore(scoreval):
    print(f"Scores in order are {sorted(scoreval)}")
    srt = sorted(scoreval)
    return srt

def sliceSortedScore(scoreval):
    print(f"The top three scores are: {scoreval[0:3]}")

def calculateAVGScore(scoreval):
    tot = 0
    for score in scoreval:
        tot += score
    print(f"Average Score is {tot/len(scoreval)}")

findMaxScore(scores)
findMinScore(scores)
srted = sortScore(scores)
sliceSortedScore(srted)
calculateAVGScore(scores)
