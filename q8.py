class book:
    def __init__(self, title, author, isbn, copies):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.copies = copies
    
    def __str__(self):
        return f"{self.title} - {self.author} - {self.isbn} - {self.copies}"

    def __borrow__(self):
        if self.copies > 0:
            self.copies -= 1
            return True
        else:
            raise Exception("Book not available")
    
    def __return_book__(self):
        self.copies += 1
        return True

        class EBook(book):
            def __init__(self, title, author, isbn, copies, file_size):
                super().__init__(title, author, isbn, copies)
                self.file_size = file_size

            def __str__(self):
                return f"{self.title} - {self.author} - {self.isbn} - {self.copies} - {self.file_size}MB"

            def __borrow__(self):
                return True
from abc import ABC, abstractmethod
class Library(ABC):
    @abstractmethod
    def add_book(self, b):
        pass

    @abstractmethod
    def find_books_by_author(self, author):
        pass

    @abstractmethod
    def __len__(self):
        pass

    @abstractmethod
    def __getitem__(self, idx):
        pass

        b1 = book("1984", "George Orwell", "9780451524935", 2)
        b2 = book("Zero to One", "Peter Thiel", "9780804139298", 0)
        b3 = book("Animal Farm", "George Orwell", "9780451526342", 3)

        library = Library()
        library.add_book(b1)
        library.add_book(b2)
        library.add_book(b3)

        found = library.find_books_by_author("George Orwell")
        for fb in found:
            print(fb)
        print(len(library))
        print(library[1])


    