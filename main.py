from pyscript import document


class Classmate:
    def __init__(self, name, section, subject):
        self.name = name
        self.section = section
        self.subject = subject

    def introduce(self):
        return f"Hello! My name is {self.name} from {self.section}. My favorite subject is {self.subject}."


classmates = [
    Classmate("Varka", "10 Mondstadt", "Math"),
    Classmate("Wriothesley", "10 Fontaine", "PE"),
    Classmate("Nicole", "10 Nod Krai", "Math"),
    Classmate("Clorinde", "10 Fontaine", "VE"),
    Classmate("Furina", "10 Fontaine", "Music"),
    Classmate("Emilie", "10 Fontaine", "CAT"),
    Classmate("Kinich", "10 Natlan", "English"),
    Classmate("Navia", "10 Fontaine", "Robotics"),
    Classmate("Flins", "10 Nod Krai", "History")
]


def display():
    output = ""
    for c in classmates:
        output += f"<p>{c.introduce()}</p>"
    
    document.getElementById("output").innerHTML = output


def add_classmate(*args):
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    subject = document.getElementById("subject").value

    classmates.append(Classmate(name, section, subject))
    display()


display()