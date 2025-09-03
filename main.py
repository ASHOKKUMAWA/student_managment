from student import Student
import os   
import pickle
from storage import save_student, load_students 
def menu():
    while True:
            print('''
    1. Press 1 for Data Entry 
    2.Press 2 for Display
    3.Press 3 for exit ''')
            choice=input("Enter your choice")
            if choice=="1":
                  name=input("Enter Name of Student")
                  age=input("Enter age of studdents")
                  s1=Student(name,age)
                  save_student(s1)
            elif choice=="2":
                  load_students()
            else:
                  break
menu()
    