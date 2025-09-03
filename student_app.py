# student_app.py
import os, pickle
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView

file_name = "student.pkl"

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        return f"Name: {self.name}, Age: {self.age}"

def save_student(student):
    students = []
    if os.path.exists(file_name):
        with open(file_name, "rb") as f:
            students = pickle.load(f)

    students.append({"name":student.name,"age":student.age})
    with open(file_name, "wb") as f:
        pickle.dump(students, f)

def load_students():
    if os.path.exists(file_name):
        with open(file_name, "rb") as f:
            return pickle.load(f)
    return []

class StudentApp(App):
    def build(self):
        self.layout = BoxLayout(orientation="vertical", padding=10, spacing=10)

        # Input fields
        self.name_input = TextInput(hint_text="Enter Name", multiline=False)
        self.age_input = TextInput(hint_text="Enter Age", multiline=False, input_filter="int")

        self.layout.add_widget(self.name_input)
        self.layout.add_widget(self.age_input)

        # Add button
        add_btn = Button(text="Add Student", size_hint=(1, 0.2))
        add_btn.bind(on_press=self.add_student)
        self.layout.add_widget(add_btn)

        # Show button
        show_btn = Button(text="Show Students", size_hint=(1, 0.2))
        show_btn.bind(on_press=self.show_students)
        self.layout.add_widget(show_btn)

        # Output area
        self.output_label = Label(text="Students will appear here", size_hint_y=None,halign="left",valign="top")
        self.output_label.bind(texture_size=lambda instance, size: setattr(instance,"height",size[1]))
        scroll = ScrollView(size_hint=(1, 1))
        scroll.add_widget(self.output_label)
        self.layout.add_widget(scroll)

        return self.layout

    def add_student(self, instance):
        name = self.name_input.text.strip()
        age = self.age_input.text.strip()     
        if name and age:
            student = Student(name, age)
            save_student(student)
            self.output_label.text = f"✅ Added: {student.display()}"
            self.name_input.text = ""
            self.age_input.text = ""
        else:
            self.output_label.text = "⚠️ Please enter both Name and Age"

    def show_students(self, instance):
        students = load_students()
        if students:
            self.output_label.text = "\n".join([s.display() for s in students])
        else:
            self.output_label.text = "⚠️ No students found."

if __name__ == "__main__":
    StudentApp().run()
