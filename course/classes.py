class Book:
    def __init__(self, title, author):
        # сохраните title и author в объекте
        self.title = title
        self.author = author

    def describe(self):
        return f"{self.title} — {self.author}"



book = Book("Python", "Guido van Rossum")
print(book.title)
print(book.describe())