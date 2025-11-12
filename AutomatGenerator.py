import json
class Node:
    def __init__(self, id:int, name:str, isStart:bool):
        self.id = str(id)
        self.name = name
        self.posx:int = 0
        self.posy:int = 0
        self.isStart = isStart
        self.isFinal:bool = False
        self.type:str = "NodeRect"
        self.width:int = 80
        self.height:int = 80

class SingleTransition:
    def __init__(self,char:str,output:str):
        self.char:str = char
        self.output:str = output

class Transition:
    def __init__(self, id:int, fromNodeId:str, toNodeId:str, singleTransitions:list[SingleTransition]=[]):
        self.id = str(id)
        self.type:str = "TransitionMealy"
        self.fromNodeId:str = fromNodeId
        self.toNodeId:str = toNodeId
        self.controlPointOffset:int = 0
        self.rotation:int = 0
        self.singleTransitions:list[SingleTransition] = singleTransitions

    def addSingleTransition(self,char:str,output:str):
        self.singleTransitions.append(SingleTransition(char,output))

class Machine:
    def __init__(self):
        self.type:str = "Mealy"
        self.nodes:list[Node] = []
        self.transitions = []
        self.transitions:list[Transition]
        self.nextStateID:int = 0
        self.nextTransitionID:int = 0

    def addNode(self, name:str,isStart:bool):
        newNode:Node = Node(self.nextStateID,name,isStart)
        self.nodes.append(newNode)
        self.nextStateID += 1
    
    def addTransition(self, fromNodeId:str, toNodeId:str,singleTransitions:list[SingleTransition]=[]):
        newTransition = Transition(self.nextTransitionID,fromNodeId,toNodeId,singleTransitions)
        self.transitions.append(newTransition)
        self.nextTransitionID += 1

class DiagrammSystem:
    def __init__(self):
        self.type:str = "SaveObjectMealy"
        self.machine:Machine = Machine()
        self.mealyModelType:str = "DoorSystem"
    def toJSON(self) ->str:
        return json.dumps(
            self,
            default=lambda o: o.__dict__, 
            sort_keys=True,
            indent=4
        )

def createTikTakToe(col:int,row:int,depth:int, system:DiagrammSystem,currentField:list[list[int]]):
    for i in range (depth):
        for j in range(depth):
            pass

def checkWinCondition(currentField:list[list[int]]) -> bool:
    for r in currentField:
        hasWonInRow:bool = true
        for c in r:
            if not c:
                hasWonInRow = False
        if hasWonInRow:
            return True
    return False

testSystem:DiagrammSystem = DiagrammSystem()
testSystem.machine.addNode("test",True)
testSystem.machine.addNode("Door 1 open",False)
testSingleTransition:list[SingleTransition] = [SingleTransition("1","OXX")]
testSystemJson:str = testSystem.toJSON()
with open("out.json", "w") as output:
    output.write(testSystemJson)