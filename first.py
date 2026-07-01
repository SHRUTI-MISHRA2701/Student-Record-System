TotalStudents = int(input("Total Strength : "))
StudentsData=[]
for i in range(TotalStudents):
    print(f"Enter the data of Student{i+1}")
    Name = input("Name : ")
    roll_no = int(input("Roll no : "))
    marks = int(input("Marks : "))
    
    if marks>90:
        grades =  "A"
    elif marks>=75:
        grades = "B"
    elif marks>=60:
        grades = "C"
    elif marks>=33:
        grades = "D"
    else :
        grades = "F"    

    Students={
        "name":Name,
        "roll_no":roll_no,
        "marks":marks,
        "grade":grades
    }

    StudentsData.append(Students)

print("\n Students Record")

for s in StudentsData:
    print(f"{s["name"]} - Roll no {s["roll_no"]} - Marks{s["marks"]} - Grade{s["grade"]} ")


##Record of students who are failed

print("\n Record of failed students")

for s in StudentsData:
    if s["marks"]<33:
        print(f"{s["name"]} - Roll no{s[" roll_no"]}- Marks{s[" marks"]} - Grade{s[" grade"]}")
