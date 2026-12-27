import json
students=[]
def load_data():
   global students
   try:
       with open("students.json","r")as file:
           
        students = json.load(file)

   except FileNotFoundError:

    students=[]

def show_menu():
  print("*" * 60)
  print("        Welcome To Students management system  ")
  print("*" * 60)
  print("1 - Add student ")
  print("2 - view students ")
  print("3 - search students ")
  print("4 - Update student ")
  print("5 - Delete student")
  print("6 - Exit ")


def add_student():
  name = input("Enter student name : ")

  while True :
     try:
      age =int(input("Enter student age : "))
      break
     except ValueError:
       print("Please enter a valid age ")
  while True:
     try:
       degree = float(input("Enter student degree : "))
       break
     except ValueError:
      print("Please enter valid degree")

  student_class = input("Enter student class : ")

  student = {
    "name" : name ,
    "age" : age ,
    "degree" : degree ,
    "class" : student_class 
        }

  students.append(student)
  save_data()
  print(" Student added successfully ")

def view_students():
  if not students :
    print("No student Yet. ")
  else:
   for student in students :
     print(f"student name : {student['name']}")
     print(f"student age : {student['age']}")
     print(f"student degree : {student ['degree']}")
     print(f"student class : {student  ['class']}")

def search_students():
  student_name=input("Enter student name : ")
  found=False
  for student in students :
    if student["name"] == student_name :
       print(student)
       found=True
       break
  if not found :
    print("student not found !")
 

def update_student():
  student_name=input("Enter student name :")
  found=False
  for student in students :
    if student["name"] == student_name :
      choice=input("choose you need to update : \n 1- name \n 2- age \n 3- degree \n 4- class  \n ")
      if choice == "1" :
       new_name=input("Enter new name : ")
       student.update({'name' : new_name})
      elif choice == "2" :
       while True:
         try:
          new_age=int(input("Enter new age : "))
          student.update({'age' : new_age})
          break
         except ValueError:
           print("Please enter valid age :")
      elif choice == "3" :
       while True:
         try:
          new_degree=float(input("Enter new degree : "))
          student.update({'degree' : new_degree})
          break
         except ValueError:
           print("Please enter valid degree :")
      elif choice == "4" :
       new_class=input("Enter new class : ")
       student.update({'class' : new_class})
      else:
       print("wrong choice")

      found=True
      if choice in ("1" , "2" , "3" ,"4"):
       save_data()
       print("Student updated successfully ")
      break
  if not found :
    print(" sorry student not found ")

def delete_student():
  student_name=input("Enter student name : ")
  found=False
  for student in students :
   if student['name'] == student_name :
    students.remove(student)
    save_data()
    print("student deletes successfully")

    found=True
    break
  if not found:
   print("student not found ")

def save_data():
  with open("students.json" , "w") as file :
    json.dump(students,file,indent=4)
  print("Data saved successfully !")

load_data()
while True :
  show_menu()
  choice = input("Enter you choice :")
  if choice == "1" :
    add_student()
  elif choice == "2" :
    view_students()
  elif choice == "3" :
    search_students()
  elif choice == "4" :
    update_student()
  elif choice == "5" :
    delete_student()
  elif choice == "6" :
    print(" Thanks for using student management system ! ")
    break
  else:
    print("invalid choice")




  






    

