# Assignment 1: Custom Class with Inheritance
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def read(self):
        print(f"Reading '{self.title}' by {self.author}.")

    def summary(self):
        print(f"'{self.title}' is a book with {self.pages} pages.")

# Inheritance Example
class EBook(Book):
    def __init__(self, title, author, pages, file_size):
        super().__init__(title, author, pages)
        self.file_size = file_size  # in MB

    def download(self):
        print(f"Downloading '{self.title}' ({self.file_size}MB).")

# Activity 2: Polymorphism Challenge
class Vehicle:
    def move(self):
        print("Vehicle is moving.")

class Car(Vehicle):
    def move(self):
        print("Driving.")

class Plane(Vehicle):
    def move(self):
        print("Flying.")

# Example usage:
if __name__ == "__main__":
    # Assignment 1
    my_book = Book("1984", "George Orwell", 328)
    my_book.read()
    my_book.summary()

    my_ebook = EBook("Python 101", "Michael Driscoll", 250, 5)
    my_ebook.read()
    my_ebook.download()

    # Activity 2
    vehicles = [Car(), Plane()]
    for v in vehicles:
        v.move()