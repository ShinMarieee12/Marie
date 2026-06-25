######### Jollibee Ordering System #########

total_bill = 0

def Chickenjoy():
    global total_bill
    qty = int(input("Enter quantity of Chickenjoy: "))
    total_bill += qty * 150
    print(f"{qty} Chickenjoy added to the order. Total bill: {total_bill}")
    
def JollySpaghetti():
    global total_bill
    qty = int(input("Enter quantity of Jolly Spaghetti: "))
    total_bill += qty * 120
    print(f"{qty} Jolly Spaghetti added to the order. Total bill: {total_bill}")
    
def BurgerSteak():
    global total_bill
    qty = int(input("Enter quantity of Burger Steak: "))
    total_bill += qty * 130
    print(f"{qty} Burger Steak added to the order. Total bill: {total_bill}")
    
def YumBurger():
    global total_bill
    qty = int(input("Enter quantity of Yum Burger: "))
    total_bill += qty * 100
    print(f"{qty} Yum Burger added to the order. Total bill: {total_bill}")
    
def PeachMangoPie():
    global total_bill
    qty = int(input("Enter quantity of Peach Mango Pie: "))
    total_bill += qty * 50
    print(f"{qty} Peach Mango Pie added to the order. Total bill: {total_bill}")
    
def Palabok():
    global total_bill
    qty = int(input("Enter quantity of Palabok: "))
    total_bill += qty * 110
    print(f"{qty} Palabok added to the order. Total bill: {total_bill}")
    
while True:
    print("\nWelcome to Jollibee Ordering System")
    print("")
    print("Please select an option:")
    print("1. Order Chickenjoy - 150 PHP")
    print("2. Order Jolly Spaghetti - 120 PHP")
    print("3. Order Burger Steak - 130 PHP")
    print("4. Order Yum Burger - 100 PHP")
    print("5. Order Peach Mango Pie - 50 PHP")
    print("6. Order Palabok - 110 PHP")
    print("7. Exit")
    print("")
    print(f"Current Total Bill: {total_bill} PHP")
    print("")
    
    try:
        choice = int(input("Enter your choice (1-7): "))
        
        if choice == 1:
            Chickenjoy()
        elif choice == 2:
            JollySpaghetti()
        elif choice == 3:
            BurgerSteak()
        elif choice == 4:
            YumBurger()
        elif choice == 5:
            PeachMangoPie()
        elif choice == 6:
            Palabok()
        elif choice == 7:
            print(f"Thank you for your ordering! Your total bill is: {total_bill} PHP")
            break
        else:
            print("")
            print("Invalid choice. Please try again.")
            print("")
    except ValueError:
        print("Invalid input. Please enter a valid number.")