class Book:
    def __init__(self, book_id, title, author, year):
        self.book_id = int(book_id)
        self.title = title
        self.author = author
        self.year = year
        
    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "year": self.year
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            data["book_id"],
            data["title"], 
            data["author"], 
            data["year"]
        )

