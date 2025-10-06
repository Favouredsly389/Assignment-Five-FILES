
class Book:
    def describe(self):
        print("This is a book with a story to tell.")

class Novel(Book):
    def describe(self):
        print("📚 This novel draws you into a world of imagination and emotion.")

class Textbook(Book):
    def describe(self):
        print("📘 This textbook is filled with facts and exercises for learning.")

class Comic(Book):
    def describe(self):
        print("💥 This comic uses colorful art and humor to tell its story.")

# Demonstrate polymorphism
if __name__ == "__main__":
    # Create multiple book types
    books = [Novel(), Textbook(), Comic()]

    # Each object uses the same method name 'describe'
    # But behaves differently depending on its class
    for b in books:
        b.describe()
