class Student:
    def __init__(self, name: str, marks: int):
        self.name = name
        self.marks = marks

    def passed(self) -> bool:
        return self.marks >= 40

s = Student("Neha", 76)
print(s.name, "passed?:", s.passed())
