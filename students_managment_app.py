import tkinter as tk
from tkinter import messagebox, simpledialog
import pickle, os

file_name = "student.pkl"

# Student Class
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Save Student
def save_student(student):
    students = []
    if os.path.exists(file_name):
        with open(file_name, "rb") as f:
            students = pickle.load(f)
    students.append(student)
    with open(file_name, "wb") as f:
        pickle.dump(students, f)

# Load Students
def load_students():
    if os.path.exists(file_name):
        with open(file_name, "rb") as f:
            data = pickle.load(f)
            return data
    return []

# Delete Student by Name
def delete_student(name):
    students = load_students()
    updated_students = [s for s in students if s.name != name]
    with open(file_name, "wb") as f:
        pickle.dump(updated_students, f)
    return len(students) != len(updated_students)

# -------- Tkinter GUI --------

def add_student():
    name = simpledialog.askstring("Input", "Enter Student Name:")
    if not name:
        return
    try:
        age = int(simpledialog.askstring("Input", "Enter Student Age:"))
    except:
        messagebox.showerror("Error", "Invalid age!")
        return
    
    s = Student(name, age)
    save_student(s)
    messagebox.showinfo("Success", f"Student {name} added successfully!")

def delete_student_gui():
    students = load_students()
    if not students:
        messagebox.showinfo("Info", "No students to delete!")
        return
    
    names = [s.name for s in students]
    name = simpledialog.askstring("Delete", f"Enter student name to delete:\nAvailable: {', '.join(names)}")
    
    if name and delete_student(name):
        messagebox.showinfo("Deleted", f"Student {name} deleted successfully!")
    else:
        messagebox.showerror("Error", f"No student found with name {name}")

def show_students():
    students = load_students()
    if not students:
        messagebox.showinfo("Students", "No students found!")
        return
    
    details = "\n".join([f"Name: {s.name}, Age: {s.age}" for s in students])
    messagebox.showinfo("Students List", details)

def exit_app():
    root.destroy()

# Main Window
root = tk.Tk()
root.title("Student Management App")
root.geometry("400x300")

title = tk.Label(root, text="Student Management System", font=("Arial", 16, "bold"))
title.pack(pady=10)

btn1 = tk.Button(root, text="1. Add Student", width=30, command=add_student)
btn1.pack(pady=5)

btn2 = tk.Button(root, text="2. Delete Student", width=30, command=delete_student_gui)
btn2.pack(pady=5)

btn3 = tk.Button(root, text="3. Show Students", width=30, command=show_students)
btn3.pack(pady=5)

btn4 = tk.Button(root, text="4. Exit", width=30, command=exit_app)
btn4.pack(pady=5)

root.mainloop()
