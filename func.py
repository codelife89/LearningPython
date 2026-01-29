""" def say_hello():
    print("Hello Students")

say_hello()  """


# syntax
""" def function_name(input_value):
    # use input_value
    pass """

""" def say_hello(name):
    print("Hello Students", name)

say_hello("Zeel") 
 """


# syntax with conditions

""" def func_name(value):
    if condition:
        do this
    elif 2nd condition
        do this 2nd condition    
    else:
        do that """



""" def check_age(age):
    if age >= 18:
        print("Allowed")
    else:
        print("Not Allowed")

check_age(10)
 """


# func with for loop

""" 
def func_naam(data):
    for item in data:
        process item

         """

""" def show_students(students):
    for name in students:
        print(name)

show_students(["Ali", "Neha", "John"]) 

show_students(["Misbah", "Zeel", "Hani"])  """


# func with while loop
""" 
def show_students(students):
    while condition:
        do this work
 """

""" 
def countdown():
    count = 3
    while count > 0:
        print(count)
        count -= 1

countdown()   """      

import webbrowser

# ek func dusre func ko call kaise karega

def duncCalc() :
    print("\n Calculator Started")

    # a aur b two input lenge user ka aur arthemetic symbol aur kar denge result
    a = int(input('Enter first number: '))

    # bich me operation arthemetic symbol bhi lete hai
    operation = input("Choose operation (+. -, *, /):")

    b = int(input('Enter second number: '))

    if operation == "+":
        print ("Result : ", a + b)

    elif operation == "-":
          print ("Result : ", a - b)  

    elif operation == "*":
        print ("Result : ", a * b)   

    elif operation == "/":
        if b != 0:
            print ("Result : ", a / b)
        else: 
            print ("cannot divide by zero - undefined")

    else:
        print("invalid Operation")            



def upenTube() :

    print("\nOpening Yourtube.com.....")
    webbrowser.open("https://www.youtube.com")

def funGhostStory():
    print("\n Opening Ghost Story Site")
    webbrowser.open("https://www.storyberries.com/category/ghost-stories-for-kids/")    

def funlist():  # kaam karna hai ke nahi check karo
    print("\nGhar-Kaam")

    work = input("Enter  Work: ").lower()

    if work == "pocha":
        print("kam ho jayega")
    elif work == ("bartan"):
        print ("Bartan Karo")   
    else: 
        print("kam nahi krungi")   


def mainFunc() :
    print("\nWhat do you want to use?")
    print("Options: calculator / youtube / ghost / work")

    choice = input("Enter your choice: ").lower()
    if choice == "calculator":
        duncCalc()

    elif choice == "youtube":
        upenTube() 

    elif choice == "ghost":
        funGhostStory()   

    elif choice == "work":
        funlist()       

    else:
        print("Invalid or Exit")


mainFunc()




