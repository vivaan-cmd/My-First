students=[]

def grade_student(marks):
    if marks>=90:
        return "A"
    elif marks>=80:
        return "A-"
    elif marks>=70:
        return "C"
    elif marks>=60:
        return"c"
    else:
        return"D"
    
def student_details():
    name=input("enter student name")
    roll_no=input("enter student roll no")
    marks=int(input("enter student marks"))
    students.append([name,roll_no,marks,grade_student(marks)])

def view_student():
    if not students:
        print("no record of data")
        return 
    for i in range (len(students)):
        students[i][2]=str(students[i][2])
    for row in students:
        print("name\troll_no\tmarks\tgrade")
        print("\t".join(row))
    print()


def search_student():
    rollno_=input("enter roll no ")
    for student in students:
        if student[1]==rollno_:
            print(" found = ",student)
            return
        else:
            print("not found")

def marks_update():
    roll_no=input("enter the roll no of the student you want to change")
    for student in students:
        if student[1]==roll_no:
             marks=int(input("enter the updated marks of the student "))
             student[2]=marks
             student[3]=grade_student(marks)
             view_student()
             print("the marks have been updated")
        else:
            print("not found")

def delete_student():
    roll_no=input("enter the roll no of the student you want to delete")
    for i in range(len(students)):
        if students[i][1]==roll_no:
            students.pop(i)
        

            

def menu():
    while True:
        choice_=input("enter \n 1 to add students details \n 2 to search students \n 3 to view list \n 4 to update the marks \n 5 to delete a student \n 6 to exist the program")
        if choice_=="1":
            student_details()
        elif choice_=="2":
            search_student()
        elif choice_=="3":
            view_student()
        elif choice_=="4":
            marks_update()
        elif choice_==5:
            delete_student()
            print("enter a vaild input")
        elif choice_=="6":
            break
        else: 
            print("enter a valid input")
            continue 

menu()
   
    