from datetime import datetime

class Person:
    """Represents a person."""
    def __init__(self, name: str, date_of_birth: datetime):
        """Initializes a new person object."""
        self.name = name
        self.date_of_birth = date_of_birth

    def __str__(self):
        """Returns a string representation of the person."""
        date_string = datetime.strftime(self.date_of_birth, "%d/%m/%Y")
        return f"{self.name}, {date_string}"

    def __repr__(self):
        return str(vars(self))

    def age(self):
        """Returns the age of the person."""
        return int((datetime.now() - self.date_of_birth).days / 365)

if __name__ == "__main__":
    p1 = Person("Jamie", datetime(2005, 2, 12))
    print(p1)
    print(p1.age())
