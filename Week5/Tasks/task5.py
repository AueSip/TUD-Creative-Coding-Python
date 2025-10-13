enemies = ["goblin", "orc", "troll"]


#adds item into the inventory
def addEnemy(name):
    enemies.append(name.lower())
    print(f"Added {name}")
    

#removes an item if it is in the inventory
def insertEnemy(name, index):
   enemies.insert(index,name)
   print(enemies)

def sliceSmallerEnemyList(index):
    print(enemies[0:index])

def reverseListOfEnemies():
    print(enemies[:-1])

def duplicateList(list):
    return list

spareEnemies = duplicateList(enemies)
print(spareEnemies)
addEnemy("Bob")
insertEnemy("John",1)
sliceSmallerEnemyList(2)
reverseListOfEnemies()
