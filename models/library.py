from models.book import Book
from models.member import Member


class Library:

    def __init__(self):
        self.books = []
        self.members = []

    # --------------------------
    # Add Book
    # --------------------------

    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully.")

    # --------------------------
    # Add Member
    # --------------------------

    def add_member(self, member):
        self.members.append(member)
        print("Member added successfully.")

    # --------------------------
    # Show Books
    # --------------------------

    def show_books(self):
        if not self.books:
            print("No books available.")
            return

        for book in self.books:
            print(book)

    # --------------------------
    # Issue Book
    # --------------------------

    def issue_book(self, book_id, member_id):

        book = next((b for b in self.books if b.book_id == book_id), None)
        member = next((m for m in self.members if m.member_id == member_id), None)

        if book is None:
            print("Book not found.")
            return

        if member is None:
            print("Member not found.")
            return

        if not book.available:
            print("Book already issued.")
            return

        book.available = False
        member.borrow_book(book)

        print("Book issued successfully.")

    # --------------------------
    # Return Book
    # --------------------------

    def return_book(self, book_id, member_id):

        book = next((b for b in self.books if b.book_id == book_id), None)
        member = next((m for m in self.members if m.member_id == member_id), None)

        if book is None or member is None:
            print("Invalid ID.")
            return

        if book in member.borrowed_books:

            book.available = True
            member.return_book(book)

            print("Book returned successfully.")

        else:
            print("This member doesn't have this book.")