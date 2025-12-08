import py5;


class BPMCalculator:
    def __init__(self, bpm):
        self.bpm = bpm
        self.arrowCurrentWait = 0
        self.currentArrow = 0

    def CalculateBPMInSeconds(self,bpmVal):
        return 60.0/bpmVal
    
    def SetArrowCurrentWait(self,int):
        self.arrowCurrentWait = int

    def GetArrowCurrentWait(self):
        return self.arrowCurrentWait
    
    def GetNextArrow(self):
        return self.currentArrow
    
    def AddAnotherArrow(self):
        self.currentArrow += 1