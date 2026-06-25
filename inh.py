from abs import Book 

# Inheritance
class PrintedBook(Book):
    def __init__(self, title, author, isbn, pages):
        super().__init__(title, author, isbn)
        self.pages = pages
        
    def display_info(self):
        print(f"Printed Book: {self.title} by {self.author}, ISBN: {self.get_isbn()}, Pages: {self.pages}")
        print("_" * 50)
        
        
class EBook(Book):
    def __init__(self, title, author, isbn, file_size):
        super().__init__(title, author, isbn)
        self.file_size = file_size
        
    def display_info(self):
        print(f"E-Book: {self.title} by {self.author}, ISBN: {self.get_isbn()}, File Size: {self.file_size} MB")
        print("_" * 50)