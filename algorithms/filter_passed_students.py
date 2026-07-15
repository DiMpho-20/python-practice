def passed(students):
    passed_students=[]
    for student in students:
        if student["mark"]>=50:
            passed_students.append(student)

        
    passed_students.sort(key=lambda s: s["mark"],reverse=True)
    return passed_students

students = [
    {"name": "Dineo", "mark": 82},
    {"name": "Thabo", "mark": 45},
    {"name": "Naledi", "mark": 91},
    {"name": "Lebo", "mark": 38},
    {"name": "Kagiso", "mark": 67}
]

print(passed(students))    