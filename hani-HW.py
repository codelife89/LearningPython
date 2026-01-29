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
print("Minimum Marks: ", marks_list)
avg= 60
print(input("enter your marks"))
def marks_list():
    
    if avg >= marks_list:
        print(" result: pass")
    else:
        
        print("result:fail")
marks_list()

""" 
def result_gen(marks):
    total = 0
    for mark in marks:
        total += mark

    avg = total / len(marks)

    print ("Marks: ", marks) 
    print("Average: ", avg)

    if avg >= 60:
        print ("result : Pass ")

    else: 
        print("Result : Fail")


student_marks = [70, 65, 60, 55]
result_gen(student_marks)

 """