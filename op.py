 print("enter marks Obtained in 5 subjects:")
markOne = int(input())
markTwo = int(input())
markThree = int(input())
markFour = int(input())
markFive = int(input())
totalMarks = markOne + markTwo + markThree + markFour + markFive
averageMarks = totalMarks / 5
validRange = range(0, 101)
if averageMarks not in validRange:
    print("Invalid Input")
elif averageMarks in range(90, 101):
    print("Grade: A")
elif averageMarks in range(80, 90):
    print("Grade: B")
elif averageMarks in range(70, 80):
    print("Grade: C")
elif averageMarks in range(60, 70):
    print("Grade: D")
elif averageMarks in range(50, 60):
    print("Grade: E")
else:
    print("Grade: F")