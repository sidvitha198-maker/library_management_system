from models.book import Book
from models.member import Member


class LibraryService:
    def __init__(self):
        self.books = []
        self.members = []

    # Add a new book
    def add_book(self, book_id, title, author):
        for book in self.books:
            if book.book_id == book_id:
                print("Book ID already exists.")
                return

        book = Book(book_id, title, author)
        self.books.append(book)
        print("Book added successfully.")

    # Add a new member
    def add_member(self, member_id, name):
        for member in self.members:
            if member.member_id == member_id:
                print("Member ID already exists.")
                return

        member = Member(member_id, name)
        self.members.append(member)
        print("Member added successfully.")

    # Display all books
    def show_books(self):
        if not self.books:
            print("No books available.")
            return

        print("\n----- Book List -----")
        for book in self.books:
            print(book)

    # Display all members
    def show_members(self):
        if not self.members:
            print("No members available.")
            return

        print("\n----- Member List -----")
        for member in self.members:
            print(member)

    # Issue a book
    def issue_book(self, book_id, member_id):
        book = None
        member = None

        for b in self.books:
            if b.book_id == book_id:
                book = b
                break

        for m in self.members:
            if m.member_id == member_id:
                member = m
                break

        if book is None:
            print("Book not found.")
            return

        if member is None:
            print("Member not found.")
            return

        if not book.available:
            print("Book is already issued.")
            return

        book.available = False
        member.borrow_book(book)

        print(f"'{book.title}' issued to {member.name}.")

    # Return a book
    def return_book(self, book_id, member_id):
        book = None
        member = None

        for b in self.books:
            if b.book_id == book_id:
                book = b
                break

        for m in self.members:
            if m.member_id == member_id:
                member = m
                break

        if book is None:
            print("Book not found.")
            return

        if member is None:
            print("Member not found.")
            return

        if book not in member.borrowed_books:
            print("This member has not borrowed this book.")
            return

        member.return_book(book)
        book.available = True

        print(f"'{book.title}' returned successfully.")