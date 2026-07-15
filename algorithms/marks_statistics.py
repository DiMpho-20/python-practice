

def average(marks):
    num_of_students=len(marks)
    sum=0
    for i in range(num_of_students):
        sum+=marks[i]

    average=sum/num_of_students
    highest=max(marks)
    lowest =min(marks)
    return f'The average is {average}. The higheest is : {highest}. The lowest is {lowest}'
print(average([45, 82, 91, 34, 67]))