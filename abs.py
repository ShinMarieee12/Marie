from abc import ABC, abstractmethod

# Abstract Class (Abstraction)
class Book(ABC):
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn        # Encapsulation (private attribute)
        
     # Getter Method
    def get_isbn(self):
        return self.isbn
    
    #Setter Method
    def set_isbn(self, new_isbn):
        self.__isbn = new_isbn

    @abstractmethod
    def display_info(self):
        pass