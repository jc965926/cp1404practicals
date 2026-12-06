from person import Person
from datetime import datetime

class Musician(Person):
    def __init__(self, style="", **kwargs):
        super().__init__(**kwargs)
        self.style = style

    def __repr__(self):
        return str(vars(self))

    def __str__(self):
        return f"{super().__str__()}, {self.style} musician"

    def play(self, duration=0):
        """Plays music in musician's style for duration number of lines."""
        for i in range(duration):
            print(f"*plays {self.style} music*")

if __name__ == "__main__":
    e1 = Musician(name="Jamie", date_of_birth=datetime(2005, 2, 12),
                  style="jazz")
    print(e1)
    print(e1.age())
    e1.play(5)