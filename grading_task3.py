marks = int(input("Enter marks (0–100): "))

def Find_grade(marks):
    if marks>70:
        remark="excellent"
        Grade="A"
    elif 60<marks<70:
        remark="Very Good"
        Grade="B"
    elif 50 <marks<60:
        remark="Good"
        Grade="c"
    elif 40<marks<50:
        remark="Pass"
        Grade="D"
    else:
        remark="Fail"
        Grade="F"
    return remark,Grade

grade, remark = Find_grade(marks)


print("Marks:", marks)
print("Grade:", grade)
print("Remark:", remark)