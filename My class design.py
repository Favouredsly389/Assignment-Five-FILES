
# BOOK CLASS DESIGN EXAMPLE
# -------------------------------

# Base class
class Book:
    def __init__(self, title, author, year, genre):
        # Constructor initializes each book with unique values
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre

    # Method to describe the book
    def describe(self):
        print(f"📖 '{self.title}' is a {self.genre} book written by {self.author} in {self.year}.")

    # Method to open the book
    def open_book(self):
        print(f"Opening '{self.title}' by {self.author}... Enjoy reading!\n")


# Subclass inheriting from Book
class EBook(Book):
    def __init__(self, title, author, year, genre, file_size):
        # Call parent constructor
        super().__init__(title, author, year, genre)
        # Add new attribute
        self.file_size = file_size

    # New method specific to EBook
    def download(self):
        print(f"⬇️ Downloading '{self.title}' ({self.file_size} MB)... Done!\n")


# Example usage
if __name__ == "__main__":
    # Create objects
    book1 = Book("Things Fall Apart", "Chinua Achebe", 1958, "Historical Fiction")
    ebook1 = EBook("Python for Beginners", "Sylvia Achieng", 2024, "Educational", 5)

    # Call methods
    book1.describe()
    book1.open_book()

    ebook1.describe()
    ebook1.download()
    ebook1.open_book()
