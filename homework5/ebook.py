from book import Book

class EBook(Book):
    def __init__(self, title, author, year, size_mb):
        super().__init__(title, author, year)
        if size_mb <= 0:
            raise ValueError("size_mb must be positive")
        self.size_mb = size_mb

    def describe(self):
        return f"{super().describe()} [{self.size_mb} MB]"


if __name__ == "__main__":
    ebook = EBook("Snow Crash", "Neal Stephenson", 1992, 1.8)
    print(ebook)
    print(isinstance(ebook, Book))
