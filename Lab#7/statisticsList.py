# Ian Ressler 10/29/25
# This finds the mean and median of a list of numbers

import random

def generateInput():
    length = random.randint(200, 500)
    numbers = []
    for i in range(length):
        numbers.append(random.randint(1, 2000))
    return numbers

def findMean(x):
    total = 0
    amount = 0
    for num in x:
        total = total + num
        amount = amount + 1
    mean = total / amount
    return mean

def findMedian(x):
    x.sort()
    y = len(x)
    if y % 2 == 1:
        median = x[y // 2]
    else:
        mida = x[y // 2 -1]
        midb = x[y // 2]
        median = (mida + midb) / 2
    return median

def main():
    numbers = generateInput()
    mean = findMean(numbers)
    median = findMedian(numbers)
    print(f"Mean: {mean}", f"Median: {median}")

if __name__ == "__main__":
    main()
