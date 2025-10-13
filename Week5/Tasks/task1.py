
names = ["Scott_99", "ROBSLAYER_99"]

def extractNames(name):
    num = name.find("_")
    finalName = name[:num].lower()
    print(f"Welcome, {finalName}!")

for element in names:
    extractNames(element)