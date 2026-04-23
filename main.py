from pyscript import document, display

# Class definition
class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject
    
    def introduce(self):# Create at least 5 classmates
        return f"Hi, I am {self.name} from {self.section} and my favorite subject is {self.favorite_subject}."

classmates = [
    Classmate("Jake", "Topaz", "Math"),
    Classmate("Fil", "Topaz", "Science"),
    Classmate("Giovanni", "Topaz", "Math"),
    Classmate("Alex", "Topaz", "Math"),
    Classmate("Riso", "Topaz", "Music")
]

def show_students(e):# Loop through all classmates and display their introductions
    
    list_msg = ""
    for i, classmate in enumerate(classmates, 1):
        list_msg += f"{i}) {classmate.introduce()}\n"
    
    display(list_msg, target='students_list')

def add_student(e):# Get form values

    name = document.getElementById('student_name').value
    section = document.getElementById('student_section').value
    subject = document.getElementById('student_subject').value
    
   
    new_classmate = Classmate(name, section, subject) # Create new Classmate object
    classmates.append(new_classmate)
    
    
    message = f" {new_classmate.introduce()}"
    display(message, target='result_msg')# Display confirmation