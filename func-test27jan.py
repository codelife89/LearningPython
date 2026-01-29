""" 
QUESTION 1️⃣ – Students Grading System (FOUNDATION)
🔹 Problem

Students enter:

name , age , course ,marks
Authority checks:    age ≥ 18     marks ≥ 40

If both true →
✔ Allocate Hostel Room
❌ Else → Reject

✏️ LOGIC TO DRAW
Student Data (DS)
        |
      Condition
   age >= 18 ?
        |
   marks >= 40 ?
      /     \
  Hostel   Reject

🧠 Coding Requirements

Best DS → Dictionary

Input using input()

Conditions using if-else

Function required
"""
""" 
# Zeel Coded goood
student_data = []
age = int(input("enter your age: "))
marks = int(input("enter your marks: "))

def allocate_hostel():
    if age >=18 and marks >= 40 :
        print("allocate hostel")
    else:
        print("reject")


allocate_hostel()
 """
#=========================================================



""" 
QUESTION 2️⃣ – Course Eligibility Checker
🔹 Problem

Student enters:

name

course (python / js )

experience (years)

Rules:

Python → exp ≥ 1

JS → exp ≥ 2

Others → reject
 """

#hani code
""" 
course_eligibility = []
name = input("Enter your name: ")
course = input("Enter your course: ").lower()
exp = int(input("Enter your experience: "))

def course_eligibility():
    if course == "python":
        if exp >= 1:
            print("Allowed PY")
        else:
            print("Not Allowed PY")    
    elif course == "js":
        if exp >= 2:
            print("Allowed JS")
        else:
            print("Not Allowed JS")    
    
    else:
        print("Bhag")
course_eligibility() """



# Misbah Ki bari:

""" 
QUESTION 3️⃣ – Attendance System
🔹 Problem

Students attendance stored.

Rules:

attendance ≥ 75 → Exam Allowed

else → Not Allowed

 """
attendance_data = {
    "Misbah": 80,
    "Vikram": 90,
    "Neha": 70
}

""" def std_attendance(data):
    for student, percent in data.items():
        if percent >= 75:
            print(f"{student} Exam Allowed")
        else:
            print(f"{student} Exams are not allowed")

std_attendance(attendance_data)


def check_attendence():
    for student, percent in attendance_data.items():
        if percent >= 75:
            print(f"{student} Exam Allowed")
        else:
            print(f"{student} Exams are not allowed")

check_attendence()   """    


# Zeel ki bari:

""" 
QUESTION 4️⃣ – Fee Payment System
🔹 Problem
Student enters: - input, remaining fee - pay karna hai aisa dikhe
name
total_fee
paid_fee
Rules:
If paid_fee == total_fee → Allow ID Card
Else → Block Access
 """
""" std_data={
    "misbah":2000,
    "hani": 1000,
    "zeel":500,
}
total_fee=2000
def std_payment():
    
    for student, paid_fee in std_data.items():
        if paid_fee== total_fee:
            print(f"{student } allow id card ")
        else:
            print(f"{student} block access")   
std_payment()  
 """

""" feeData= {
    "misbah":2000,
    "hani": 2000,
    "zeel":2000,
}
def check_fee(student_name, paid_fee):
    if student_name not in feeData:
        print("Student not found in our Records")
        return

    total_fee = feeData[student_name]
    remaining = total_fee - paid_fee

    print("\n Fee Status")
    print("Student:", student_name)
    print("Total Fee: ", total_fee)
    print("Paid fee: ", paid_fee)

    if remaining == 0:
        print("Fee Paid in Full")
        print("Allowed to appear for Exam")

    elif remaining > 0:
        print("Fee Pending")
        print("Remaining Amount: ", remaining)
        print ("Exam not allowed")

    else:
        print("Extra Pay Detected") 
        print("Extra Amount: ", abs(remaining) )


student_name = input("Enter your name: ")
paid_fee = int(input("Enter fee paid"))

check_fee(student_name, paid_fee)

 """


""" 
QUESTION 5️⃣ – Scholarship Checker
🔹 Problem

Student data:

marks

family_income

Rules:

marks ≥ 85 AND income < 200000 → Scholarship

 """

""" def scholar_check():
    name = input(f"Enter your name: ")
    marks = int(input(f"Enterr your marks: "))
    family_income = int(input(f"Enter your family income: "))

    if marks >= 85 and family_income < 200000:
        print(f"{name} you are grab to get the scholarship")

    else:
        print(f"{name} you can't able to  get the scholarship")

scholar_check() """


""" 
QUESTION 6️⃣ – Hostel Room Allocation (Multiple Students)
🔹 Problem

Store multiple students.

Rules:

age ≥ 18

course != "online"

Allocate room if valid.



QUESTION 7️⃣ – Result Generator
🔹 Problem

Student marks list.

Rules:

avg ≥ 60 → Pass

avg < 60 → Fail

 """


student_data = []
age = int(input("enter your age: "))
course=(input("enter your course:"))

def allocation_hostel():
    if age >=18 and course !="online":
        print("allocate room valid")
    
    
    else:
        print("reject")
    allocation_hostel()



marks_list = [65, 55, 70, 80]
print(input("enter your marks"))
def marks_list():
    avg=sum(marks_list)/len(marks_list)
    print("average:avg")
    if avg > 60:
        print(" result: pass")
    else:
        avg < 60
        print("result:fail")
marks_list()