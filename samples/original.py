# Find the average of marks and the highest mark
def analyse(marks):
    total = 0
    highest = marks[0]
    for m in marks:
        total = total + m
        if m > highest:
            highest = m
    average = total / len(marks)
    return average, highest


print(analyse([70, 85 , 90, 60]))