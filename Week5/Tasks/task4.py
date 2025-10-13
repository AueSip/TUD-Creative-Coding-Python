inv = ["sword", "potion", "shield", "key", "map"]


#adds item into the inventory
def addItem(name):
    inv.append(name.lower())
    print(f"Added {name}")
    sizeInventory()

#removes an item if it is in the inventory
def removeItem(name):
    if checkItem(name):
        inv.remove(name.lower())
        print(f"Removed {name}!")
        sizeInventory()
    else:
        print("Not in the inventory")

#checks if item exists, without capitalisation
def checkItem(name):
    return (name.lower()) in inv

#checks inv size
def sizeInventory():
    sizeInv = len(inv)
    print(f"This inventory contains {sizeInv} items")
    return 

addItem("Bob")
removeItem("Sword")

