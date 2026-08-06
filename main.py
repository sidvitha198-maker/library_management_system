from models.book import Book
from models.member import Member
from models.library import Library

library = Library()

while True:
    print("\n===== Library Menu =====")
    print("1. Add Book")
    print("2. Add Member")
    print("3. Show Books")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book_id = int(input("Enter Book ID: "))
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        library.add_book(Book(book_id, title, author))

    elif choice == "2":
        member_id = int(input("Enter Member ID: "))
        name = input("Enter Member Name: ")

        library.add_member(Member(member_id, name))

    elif choice == "3":
        library.show_books()

    elif choice == "4":
        book_id = int(input("Enter Book ID: "))
        member_id = int(input("Enter Member ID: "))

        library.issue_book(book_id, member_id)

    elif choice == "5":
        book_id = int(input("Enter Book ID: "))
        member_id = int(input("Enter Member ID: "))

        library.return_book(book_id, member_id)

    elif choice == "6":
        print("Thank you for using Library Management System.")
        break

    else:
        print("Invalid choice. Please try again.")
        