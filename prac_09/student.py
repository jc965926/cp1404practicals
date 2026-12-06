from datetime import datetime
from person import Person

class Student(Person):
    def __init__(self, student_id: int, course: str, **kwargs):
        super().__init__(**kwargs)
        self.id = student_id
        self.course = course

    def __str__(self):
        return f"{super().__str__()} [{self.id}], doing course: {self.course}"

    def __repr__(self):
        return str(vars(self))

if __name__ == "__main__":
    s1 = Student(name="Jamie", date_of_birth=datetime(2005, 2, 12),
                 student_id=14424647, course="BEng")
    print(s1)
    print(s1.age())