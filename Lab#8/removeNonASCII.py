# Ian Ressler 10/29/25
# Removes non ASCII


def fileRead(filename):
    file = open(filename, "r", encoding = "utf-8")
    inside = file.read()
    file.close()
    return inside


def removeNonASCII(text):
    clean = ""
    for ch in text:
        if ord(ch) < 128:
            clean = clean + ch
    return clean

def writeCleanedFile(filename, text):
    newName = filename.replace(".txt", "_clean.txt")
    file = open(newName, "w")
    file.write(text)
    file.close()
    print("Here is the new cleaned file", newName)

def main():
    filename = input("Please Enter a file name: ")
    inside = fileRead(filename)
    erased = removeNonASCII(inside)
    writeCleanedFile(filename, erased)

if __name__ == "__main__":
    main()