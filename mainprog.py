from inh import PrintedBook, EBook

# Main Program
def main():
    PrintedBook1 = PrintedBook("He's Into Her", "M. Del Valle", "200080", 320)
    EBook1 = EBook("I Love You Since 1892", "Binibining Mia", "200081", 5)
    
    # Polymorphism 
    books = [PrintedBook1, EBook1]
    
    for book in books:
        book.display_info()
        
    # Encapsulation using setter
    PrintedBook1.set_isbn("200082")
    print("\nUpdated ISBN:")
    PrintedBook1.display_info()
    
    
if __name__ == "__main__":
    main()