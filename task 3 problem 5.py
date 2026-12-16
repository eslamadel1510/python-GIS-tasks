#Task 3 - Problem 5
#write a program to calculate the total grade for 5 students.
#The grades are as following:
#result in % - Less than 50 : fail, 50 to 65 : pass, 65 to 75 : good, 75 to 85 : Very good, 85 to 100 : Excellent
#Each student has different number of subjects. Therefore, it is required to receive the number of subjects and the result of the student for each subject. (The user should enter the result of each subject as percentage %).
#Note: the total result of each student is the average of all the subjects.
#New: Find the number of students whose grade is more than average
#screenshot: task 3 problem 5.jpg

averages = []
for i in range (1,6):
    x = int(input('Enter no. of subjects = '))
    if x <= 0:
        print('no Subject')
        continue

    t = []
    for j in range (x):
        y = int(input('Enter result % of subject ' +str(j + 1)+ ' = '))
        t.append(y)

    avg = sum(t)/len(t)
    averages.append(avg)
    print('Total result of student' ,int(avg))
    if avg < 50:
        grade = 'fail'
    elif avg >= 50 and avg < 65:
        grade = 'pass'
    elif avg >=65 and avg < 75:
        grade = 'good'
    elif avg >=75 and avg <85:
        grade = 'very good'
    else:
        grade = 'Excellent'

    print(grade)

if len(averages) > 0:
    total_average = sum(averages)/len(averages)
    above = []
    for a in averages:
        if a > total_average:
            above.append(a)
    print(len(above))
else:
    print(0)
