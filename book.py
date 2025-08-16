import random
from datetime import datetime, timedelta
class Book:
    __isbn_list = set()
    def __init__(self, title, author):
        if len(title) == 0:
            raise ValueError("provide valid title")
        if len(author) == 0:
            raise ValueError("provide valid author name")
        self.title = title
        self.author = author
        self.available_status = True
        self.isbn = Book.generate_isbn()
        self.borrowed_date = None
        self.due_date = None

    @classmethod
    def generate_isbn(cls):
        while True:
            isbn = random.randint(1000,9999)
            if isbn in Book.__isbn_list:
                continue
            Book.__isbn_list.add(isbn)
            return isbn
      
    def borrow_book(self, due_days):
        if self.available_status:
            self.available_status = False
            self.borrowed_date = datetime.now()
            self.due_date = self.borrowed_date + timedelta(days=due_days)
            return True
        else:
            raise ValueError(f"{self.title} book is not available")
        
    def return_book(self):
        if self.available_status:
            raise ValueError(f"{self.title} book is not borrowed")
        else:
            self.available_status = True
            self.borrowed_date = None
            self.due_date = None
            return True
        
    def is_overdue(self):
        if self.available_status or not self.due_date:
            return False
        return datetime.now() > self.due_date
    
    def __str__(self):
        status = "available" if self.available_status else "borrowed"
        return f"Book: title - {self.title}, author - {self.author}, status - {status}"
    
    def __eq__(self, other):
        if not isinstance(other, Book):
            return False
        return self.isbn == other.isbn
    
                
            
