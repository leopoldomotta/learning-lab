class Library():
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def show_books(self):
        for c in self.books:
            print(f"Title: {c.title}\nAuthor: {c.author} ")

class Book(Library):
    def __init__(self, title, author):
        self.title = title
        self.author = author

# Categories
Philosophy = Library()
Horror = Library()

# Books
b01 = Book("The_Republic", "Plato")
b02 = Book("Nicomachean Ethics", "Aristotle")
b03 = Book ("The_Shining", "Stephen King")

# Organizing
Philosophy.add_book(b01)
Philosophy.add_book(b02)
Horror.add_book(b03)

# Showcase
Philosophy.show_books()
Horror.show_books()