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

        class Library:
            def __init__(self):
                self.__books = []

            def add_book(self, b):
                self.__books.append(b)

            def find_books_by_author(self, author):
                return [b for b in self.__books if b.author == author]

            def __len__(self):
                return len(self.__books)

            def __getitem__(self, idx):
                return self.__books[idx]

        b1 = book("1984", "George Orwell", "9780451524935", 2)
        b2 = EBook("Zero to One", "Peter Thiel", "9780804139298", 0, 2.8)
        b3 = book("Animal Farm", "George Orwell", "9780451526342", 3)

        library = Library()
        library.add_book(b1)
        library.add_book(b2)
        library.add_book(b3)

        b1.__borrow__()
        b1.__return_book__()
        b2.__borrow__()

        found = library.find_books_by_author("George Orwell")
        for fb in found:
            print(fb)
        print(len(library))
        print(library[1])

    