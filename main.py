from library import Library
from book import Book
def main():

    library = Library("central library", "koramangala")

    book1 = Book("book-1", "author-1")
    book2 = Book("book-2", "author-2")
    book3 = Book("book-3", "author-3")
    book4 = Book("book-4", "author-4")
    book5 = Book("book-5", "author-5")
    book6 = Book("book-6", "author-6")

    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)
    library.add_book(book4)
    library.add_book(book5)
    library.add_book(book6)

    library.add_user("regular", "user-1", "email-1@gamil.com")
    library.add_user("premium", "user-2", "email-2@gamil.com")
    library.add_user("premium", "user-3", "email-3@gamil.com")
    library.add_user("student", "user-4", "email-4@gamil.com", student_id = "123")

    library.display_all_books()
    library.display_all_users()

    library.borrow_book("user-1", "book-4")
    library.borrow_book("user-2", "book-4")
    library.borrow_book("user-3", "book-1")
    library.borrow_book("user-3", "book-5")

    library.display_all_books()
    library.display_all_users()

    library.return_book("user-4", "book-6")
    library.return_book("user-2", "book-4")
    library.return_book("user-3", "book-1")

if __name__ == "__main__":
    main()