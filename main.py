import logic

def main():
    print("Welcome to the terminal library ")

    while True:
        print("1. View all books")
        print("2. Borrow a book")
        print("4. Exit")

        choice = input("Enter your choice(1-3): ")

        if choice == "2":
            b_id = input("Enter the book ID you want to borrow: ")
            result = logic.borrow_book(b_id)
            print(result)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Feature coming soon or Invalid choice")

if __name__ == "__main__":
    main()