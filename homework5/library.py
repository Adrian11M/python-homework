from book import Book
from ebook import EBook


class Library:
    def __init__(self):
        self.books = []

    def add(self, book):
        if not isinstance(book, Book):
            raise TypeError("add() expects a Book")
        self.books.append(book)

    def find(self, text):
        text = text.casefold()
        return [b for b in self.books if text in b.title.casefold()]

    def remove(self, title):
        target = title.casefold()
        for i, book in enumerate(self.books):
            if book.title.casefold() == target:
                return self.books.pop(i)
        raise ValueError(f"Book not found: {title}")

    def __len__(self):
        return len(self.books)

    def __iter__(self):
        return iter(self.books)


if __name__ == "__main__":
    library = Library()
    library.add(Book("Dune", "Frank Herbert"))
    library.add(Book("Neuromancer", "William Gibson"))
    library.add(EBook("Snow Crash", "Neal Stephenson", 1992, 1.8))

    print(len(library))
    print(len(library.find("snow")))
    print(library.remove("dune").title)
    print(len(library))                   
