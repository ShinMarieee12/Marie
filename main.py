from book import Book
from filehandler import load_books, save_books

books = load_books()


def pause():
    input("\nPress Enter to continue...")
    
    
def add_book():
    
    print("\n" + "=" * 50)
    print("                Add New Book")
    print("=" * 50)
    
    book_id = int(input("Book ID      : "))
    title = input("Book Title        : ")
    author = input("Author       : ")
    year = input("Year Published   : ")
    
    for book in books:
        if book.book_id == book_id:
            print("\nBook ID already exists!")
            pause()
            return
        
    books.append(Book(book_id, title, author, year))
    
    print("\nBook added successfully!")
    pause()
    
    
def display_books():
    
    if not books:
        print("\nNo books available")
        pause()
        return
    
    print("\n" + "=" * 80)
    print("                         LIBRARY BOOK INVENTORY")
    print("=" * 80)
    
    print(f"{'Book ID':<10} {'Title':<30} {'Author':<30} {'Year'}")
    print("-" * 80)
    
    for book in books:
        print(f"{book.book_id:<10} {book.title:<30} {book.author:<30} {book.year}")
        
    print("-" * 80)
    
    pause()
    
    
def binary_search(sorted_books, target):
    
    low = 0
    high = len(sorted_books) - 1
    
    while low <= high:
        
        mid = (low + high) // 2
        
        if sorted_books[mid].book_id == target:
            return mid
        
        elif sorted_books[mid].book_id < target:
            low = mid + 1
            
        else:
            high = mid - 1
            
    return -1


def search_book():
    
    if not books:
        print("\nNo books available")
        pause()
        return
    
    print("\n" + "=" * 50)
    print("                SEARCH BOOK")
    print("=" * 50)
    
    target = int(input("Enter Book ID: "))
    
    sorted_books = sorted(books, key=lambda book: book.book_id)
    
    index = binary_search(sorted_books, target)
    
    if index != -1:
        
        
        book = sorted_books[index]
        print("\nBook Found:")
        print(f"Book ID      : {book.book_id}")
        print(f"Title   : {book.title}")
        print(f"Author      : {book.author}")
        print(f"Year Published   : {book.year}")
        print("-" * 50)
        
    else:
        print("\nBook not found!")
        
    pause()
  
    

def menu():
    
    while True:
        
        print("\n" + "=" * 50)
        print("                LIBRARY BOOK INVENTORY SYSTEM")
        print("=" * 50)
        print("[1] Add Book")
        print("[2] Display Books")
        print("[3] Search Book")
        print("[4] Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
            add_book()
            
        elif choice == '2':
            display_books()
            
        elif choice == '3':
            search_book()
            
        elif choice == '4':
            save_books(books)
            
            
            print("\nSaving records...")
            print("Books saved successfully!")
            print("Thank you for using the Library Book Inventory System.")
            
            break
            
        else:
            print("\nInvalid choice! Please try again.")
            pause()
            
            
menu()