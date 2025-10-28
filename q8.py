class Book:
    def __init__(self, title, author, isbn, copies):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.copies = copies

    def __str__(self):
        return f"{self.title} by {self.author} (ISBN: {self.isbn}) -- Copies: {self.copies}"

    def borrow(self):
        if self.copies > 0:
            self.copies -= 1
            return True
        else:
            raise Exception("Book not available for borrowing.")

    def return_book(self):
        self.copies += 1
        return True


class EBook(Book):
    def __init__(self, title, author, isbn, file_size):

        super().__init__(title, author, isbn, copies=None)
        self.file_size = file_size  

    def __str__(self):
        return f"{self.title} by {self.author} (ISBN: {self.isbn}) -- EBook size: {self.file_size} MB"

    def borrow(self):

        return True

    def return_book(self):
        return True 


class Library:
    def __init__(self):
        self.__books = []

    def add_book(self, b):
        self.__books.append(b)

    def find_books_by_author(self, author):
        return [book for book in self.__books if book.author == author]

    def __len__(self):
        return len(self.__books)

    def __getitem__(self, idx):
        return self.__books[idx]



