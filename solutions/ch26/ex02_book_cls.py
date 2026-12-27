class Book:
    def __init__(self, title: str, author: str = "Unknown"):
        self.title = title
        self.author = author

    def info(self) -> str:
        return f"{self.title} by {self.author}"

b = Book("Learn by Doing: Python", "Upkar Sharma")
print(b.info())
