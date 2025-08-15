import os

# File to store book data
BOOKS_FILE = "books_data.txt"

# Load books from file
def load_books():
    if not os.path.exists(BOOKS_FILE):
        return []
    with open(BOOKS_FILE, "r") as file:
        books = [line.strip().split("|") for line in file]
    return books

# Save books to file
def save_books(books):
    with open(BOOKS_FILE, "w") as file:
        for book in books:
            file.write("|".join(book) + "\n")

# Display all books
def view_books():
    books = load_books()
    if not books:
        print("📚 No books in the library!")
        return
    print("\n--- Library Books ---")
    for idx, (title, author, status) in enumerate(books, start=1):
        print(f"{idx}. {title} by {author} - {status}")
    print()

# Add a new book
def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    books = load_books()
    books.append([title, author, "Available"])
    save_books(books)
    print("✅ Book added successfully!")

# Borrow a book
def borrow_book():
    books = load_books()
    view_books()
    choice = int(input("Enter book number to borrow: ")) - 1
    if 0 <= choice < len(books):
        if books[choice][2] == "Available":
            books[choice][2] = "Borrowed"
            save_books(books)
            print(f"📕 You borrowed '{books[choice][0]}'")
        else:
            print("❌ Book already borrowed!")
    else:
        print("Invalid choice!")

# Return a book
def return_book():
    books = load_books()
    view_books()
    choice = int(input("Enter book number to return: ")) - 1
    if 0 <= choice < len(books):
        if books[choice][2] == "Borrowed":
            books[choice][2] = "Available"
            save_books(books)
            print(f"📗 You returned '{books[choice][0]}'")
        else:
            print("❌ That book wasn't borrowed!")
    else:
        print("Invalid choice!")

# Main menu
def main():
    while True:
        print("\n=== Library Management System ===")
        print("1. View all books")
        print("2. Add a book")
        print("3. Borrow a book")
        print("4. Return a book")
        print("5. Exit")
        
        choice = input("Enter choice: ")

        if choice == "1":
            view_books()
        elif choice == "2":
            add_book()
        elif choice == "3":
            borrow_book()
        elif choice == "4":
            return_book()
        elif choice == "5":
            print("Goodbye! 📚")
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()