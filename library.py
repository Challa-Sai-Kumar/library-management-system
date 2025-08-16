from user import RegularUser, PremiumUser, StudentUser

class Library:

    def __init__(self, name, location):
        self.name = name
        self.location = location
        self.book_data = {}
        self.user_data = {}

    def add_book(self,book):
        if book in self.book_data.values():
            print(f"{book.title} book already exsists in library")
            return False
        
        self.book_data[book.title] = book
        print(f"{book.title} has been added successfully to library")
        return True
        
    def remove_book(self,book):
        if book not in self.book_data.values():
            print(f"{book.title} doesn't exsist in library")
            return False
        if not book.available_status:
            raise ValueError(f"borrowed book can't be removed")

        del self.book_data[book.title]
        print(f"{book.title} has been removed successfully from library")
        return True
    
    def add_user(self, user_type, name, email, **kwargs):
        if name in self.user_data.values():
            raise ValueError(f"{name} already presents in library")
        
        user_types = {
            "regular" : RegularUser,
            "premium" : PremiumUser,
            "student" : StudentUser
        }

        if user_type not in user_types:
            print(f"invalid user type: {user_type}")
            print(f"available user types - {user_types.keys()}")

        try:
            user_class = user_types[user_type]
            user  = user_class(name, email, **kwargs)
            self.user_data[user.name] = user
            print(f"{user.name} has been added successfully")
        except ValueError as e:
            print(f"Error adding user : {e}")
    
    def remove_user(self, user_name):
        if user_name not in self.user_data.values():
            print(f"{user_name} doesn't exsist")
        
        user = self.user_data[user_name]
        if len(user.borrowed_books) > 0:
            raise ValueError(f"Can't remove user {user.name} - has borrowed books")
        del self.user_data[user.name]
        print(f"{user.name} has been removed successfully")
    
    def borrow_book(self, user_name, book_title):
        if user_name not in self.user_data:
            print(f"user - {user_name} not present")

        if book_title not in self.book_data:
            print(f"{book_title} book doesn't exist")

        user = self.user_data[user_name]
        book = self.book_data[book_title]
        
        try:
            due_days = user.get_borrowing_period()
            book.borrow_book(due_days)
            user.borrow_book(book_title)
            print(f"{book_title} book is borrowed successfully")
        except Exception as e:
            print(f"failed to borrow book - {e}")

    def return_book(self, user_name, book_title):
        if user_name not in self.user_data:
            print(f"user - {user_name} not present")

        if book_title not in self.book_data:
            print(f"{book_title} book doesn't exist")

        user = self.user_data[user_name]
        book = self.book_data[book_title]

        # if book.available_status:
        #     print(f"{book_title} book is not borrowed")

        try:
            was_overdue = book.is_overdue()
            book.return_book()
            user.return_book(book_title)
            if was_overdue:
                print(f"{book_title} book has been returned successfully but it was overdue")
            else:
                print(f"{book_title} book has been returned successfully on time")
        except Exception as e:
            print(f"returning book failed - {e}")

    def get_available_books(self):
        return [book.title for book in self.book_data.values() if book.available_status]
    
    def display_all_books(self):
        if not self.book_data:
            print("No books found in the Library")
        
        print(f"All books in library, count - {len(self.book_data)}")
        for book in self.book_data.values():
            print(book)

    def display_all_users(self):
        if not self.user_data:
            print("No user found in library")
        
        print(f"All users in Library, count - {len(self.user_data)}")
        for user in self.user_data.values():
            print(user)


        
