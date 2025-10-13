player = {
    "name": "Hero",
    "health": 100,
    "mana": 50,
    "level": 1
}

print(player["health"])

def applyDamage(integer):
    setHealth(player["health"] - integer)

def setHealth(value):
    player["health"] = value
    print(f"Health is now {value}")

applyDamage(5)