from student import Student
import os
import pickle
file_name="student.pkl"
def  save_student(s):
    students = []
    if os.path.exists(file_name):
        with open(file_name,"rb") as f:
            students = pickle.load(f)
    students.append(s)
    with open(file_name,"wb") as f:
        pickle.dump(students, f)    
# s1= Student("Alice", 20)
# s2= Student("Bob", 22)
# save_student(s1)
# save_student(s2)
def load_students():
    if os.path.exists(file_name):
        with open(file_name, "rb") as f:
            data= pickle.load(f)
            return [student.display() for student in data]
    else:
        return []   
# print("Students in storage:")
# print(load_students())
