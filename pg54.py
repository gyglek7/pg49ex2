def findAverage(x, y ,z):
    total = x + y + z
    avg = total / 3
    return avg

def printHeading():
    print("""This program uses a function to find the average of three numbers\n""")

def userInput():
    n1 = float(input("Enter first number: "))
    n2 = float(input("Enter second number: "))
    n3 = float(input("Enter third number: "))
    return n1, n2, n3

def printResult(answer):
    print("Average is ", answer)

#main program

printHeading()
num1, num2, num3 = userInput()
average = findAverage(num1, num2, num3)
printResult(average)
