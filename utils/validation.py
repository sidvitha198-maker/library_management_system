def validate_book_id(book_id):

    if book_id <= 0:
        raise ValueError("Book ID must be positive.")


def validate_member_id(member_id):

    if member_id <= 0:
        raise ValueError("Member ID must be positive.")