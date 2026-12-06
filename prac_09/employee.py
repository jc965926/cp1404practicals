from person import Person
from datetime import datetime

class Employee(Person):
    def __init__(self, salary=0, **kwargs):
        super().__init__(**kwargs)
        self.salary = salary

    def __str__(self):
        return f"{super().__str__()} ${self.salary:.2f}"

    def __repr__(self):
        return str(vars(self))

if __name__ == "__main__":
    e1 = Employee(name="Jamie", date_of_birth=datetime(2005, 2, 12),
                  salary=125)
    print(e1)
    print(e1.age())