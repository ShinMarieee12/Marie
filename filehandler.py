import json
import os
from book import Book


FILENAME = "books.json"


def load_books():
    books = []
    
    if not os.path.exists(FILENAME):
        return books
    
    try:
        with open(FILENAME, 'r') as file:
            data = json.load(file)
            
            for item in data:
                books.append(Book.from_dict(item))
                
    except:
        books = []
        
    return books


def save_books(books):
    data = []
    
    for book in books:
        data.append(book.to_dict())
        
    with open(FILENAME, 'w') as file:
        json.dump(data, file, indent=4)