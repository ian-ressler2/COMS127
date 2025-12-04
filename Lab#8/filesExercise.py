# Ian Ressler 11/5/2025
# This takes some student data and makes it a file


def readStudents():
    students = {}
    file = open("students.txt")

    head = file.readline()

    for line in file:
        line = line.strip()
        if line != "":
            comma_index = 0
            while line[comma_index] != ",":
                comma_index += 1
            studentID = line[:comma_index]
            name = line[comma_index + 1:]
            students[studentID] = name

    file.close()

    return students

def readScores():
    scores = {}
    file = open("scores.txt", "r")

    head = file.readline()
    for line in file:
        line = line.strip()
        if line != "":
            first_comma = 0
            while line[first_comma] != ",":
                first_comma += 1
            second_comma = first_comma + 1
            while line[second_comma] != ",":
                second_comma += 1
            studentID = line[:first_comma]
            score = float(line[second_comma + 1:])
            if studentID not in scores:
                scores[studentID] = []
            scores[studentID].append(score)
    file.close()
    return scores

def makeGrades(students, scores):
    grades = []
    grades.append(["Student ID", "Name", "Total Scores", "Sum of Scores", "Score Average"])

    for studentID in students:
        name = students[studentID]
        if studentID in scores:
            totalScores = len(scores[studentID])
            sumScores = 0
            for i in scores[studentID]:
                sumScores = sumScores + i
            avg = sumScores / totalScores
        else:
            totalScores = 0
            sumScores = 0
            avg = 0

        grades.append([studentID, name, str(totalScores), str(int(sumScores)), str(round(avg, 1))])

    return grades


def saveGrades(grades):
    file = open("grades.txt", "w")

    for i in range(len(grades)):
        row = grades[i]
        line = row[0] + "," + row[1] + "," + row[2] + "," + row[3] + "," + row[4]
        if i != len(grades) - 1:
            file.write(line + "\n")
        else:
            file.write(line)
    file.close()



def main():
    students = readStudents()
    scores = readScores()
    grades = makeGrades(students, scores)
    saveGrades(grades)



if __name__ == "__main__":
    main()