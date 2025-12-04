# Ian Ressler 11/5/25
# This kids analyzes a book




def bookAnalysis(filename):

    count = {}

    with open(filename, "r", encoding = "utf-8") as f:
        for line in f:
            for word in line.split():

                word = word.replace('_', '').replace('"', '').replace(',', '').replace('.', '')
                word = word.replace('-', '').replace('?', '').replace('!', '').replace("'", "")
                word = word.replace('(', '').replace(')', '').replace(':', '').replace('[', '')
                word = word.replace(']', '').replace(';', '')

                word = word.lower()

                if word.isalpha():
                    if word in count:
                        count[word] = count[word] + 1
                    else:
                        count[word] = 1
    return count

def outputAnalysis(count, filename):

    if filename.lower().endswith(".txt"):
        title = filename[:-4]
    else:
        title = filename

    newFileName = title + "_analysis.txt"

    keys = list(count.keys())
    keys.sort()

    with open(newFileName, "w", encoding = "utf-8") as out:
        for word in keys:
            out.write(word + " " + str(count[word]))
            out.write("\n")

def main():
    filename = input("Please Enter the File Name: ")
    count = bookAnalysis(filename)
    outputAnalysis(count, filename)



if __name__ == "__main__":
    main()