from inh import PrintedBook, EBook

# Main Program
def main():
    library = []
    title = input("Enter the title of the book: ")
    author = input("Enter the author of the book: ")
    isbn = input("Enter the ISBN of the book: ")
    pages = int(input("Enter the number of pages for the printed book: "))
    
    PrintedBook1 = PrintedBook(title, author, isbn, pages)
    library.append(PrintedBook1)
    
    library = []
    title = input("Enter the title of the e-book: ")
    author = input("Enter the author of the e-book: ")
    isbn = input("Enter the ISBN of the e-book: ")
    page_size = int(input("Enter the file size (in MB) for the e-book: "))
    
    EBook1 = EBook(title, author, isbn, page_size)
    library.append(EBook1)
    
    
    # Polymorphism 
    books = [PrintedBook1, EBook1]
    
    for book in books:
        book.display_info()
        
    # Encapsulation using setter
    print("\nUpdating ISBN for Printed Book..._\n")
    PrintedBook1.set_isbn("200082")
    print("\nUpdated ISBN:")
    PrintedBook1.display_info()
    
    print("\nUpdating ISBN for E-Book..._\n")
    EBook1.set_isbn("200083")
    print("\nUpdated ISBN:")
    EBook1.display_info()

    
if __name__ == "__main__":
    main()