from abc import ABC, abstractmethod
import random

class User(ABC):
    __user_id_list = set()
    def __init__(self, name, email, **kwargs):
        if len(name) == 0:
            raise ValueError("provide valid name")
        if not User.valid_email(email):
            raise ValueError("provide valid email")
        self.name = name
        self.email = email
        self.user_id = User.generate_user_id()
        self.borrowed_books = []
        
    @staticmethod
    def valid_email(email):
        if '@' in email and '.' in email:
            return True
        else:
            return False
        
    @classmethod
    def generate_user_id(cls):
        while True:
            user_id = random.randint(1000,9999)
            if user_id in User.__user_id_list:
                continue
            cls.__user_id_list.add(user_id)
            return user_id
    
    @abstractmethod
    def get_borrowing_limit(self):
        pass

    @abstractmethod
    def get_borrowing_period(self):
        pass

    def borrow_book(self, book):
        if len(self.borrowed_books) >= self.get_borrowing_limit():
            raise ValueError(f"you have already borrowed max books")
        elif book in self.borrowed_books:
            raise ValueError(f"book with title - {book.title} is already borrowed by you")
        else:
            self.borrowed_books.append(book)
            return True
        
    def return_book(self, book):
        if book not in self.borrowed_books:
            raise ValueError(f"{book.title} book is not borrowede to return")
        self.borrowed_books.remove(book)
      
    def __str__(self):
        return f"user-details: name - {self.name}, email - {self.email}, borrowed books - {len(self.borrowed_books)}"
    

class RegularUser(User):

    def get_borrowing_limit(self):
        return 10
    
    def get_borrowing_period(self):
        return 14  
        
class PremiumUser(User):
    
    def get_borrowing_limit(self):
        return 20
    
    def get_borrowing_period(self):
        return 30
    
class StudentUser(User):

    def __init__(self, name, email, **kwargs):
        super().__init__(name, email)
        self.student_id = kwargs.get("student_id", None)

    def get_borrowing_limit(self):
        return 15
    
    def get_borrowing_period(self):
        return 21
    

class UserFactory:

    @classmethod
    def create_user(cls, user_type, name, email, **kwargs):

        if user_type == "regular":
            return RegularUser(name, email, **kwargs)
        elif user_type == "premium":
            return PremiumUser(name, email, **kwargs)
        elif user_type == "student":
            return StudentUser(name, email, **kwargs)
        else:
            raise ValueError("invalid user type")
        

    # user_types = {
    #         "regular" : RegularUser,
    #         "premium" : PremiumUser,
    #         "student" : StudentUser
    #     }
    
    # @classmethod
    # def get_user_class(cls, user_type):
    #     if user_type not in cls.user_types:
    #         raise ValueError(f"invalid user type: {user_type} \navailable user types - {cls.user_types.keys()}")     
    #     return cls.user_types[user_type]
        
        
