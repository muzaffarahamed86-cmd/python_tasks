#book = input("Enter book name: ")
#author = input("Enter author name: ")

#books = {book: author}
#print(books)

"""
books = {}

n = int(input("How many books do you want to add? "))

for i in range(n):
    book = input(f"Enter name of book {i+1}: ")
    author = input(f"Enter author of book {i+1}: ")
    books[book] = author   # Add key-value pair

print("\nBooks and Authors:")
print(books) 

"""

library = {}

# --- Function definitions first ---
def add_book():
    title = input("Enter book title: ").strip()
    author = input("Enter author name: ").strip()
    library[title] = author
    print(f"Book '{title}' added successfully!")

def view_books():
    if not library:
        print("Library is empty.")
    else:
        for title, author in library.items():
            print(f"{title} — {author}")

def search_book():
    title = input("Enter book title to search: ").strip()
    if title in library:
        print(f"'{title}' found! Author: {library[title]}")
    else:
        print(f"'{title}' not found in library.")

# --- Main menu after functions ---
while True:
    print("\n===== LIBRARY MENU =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Exit")

    choice = input("Enter choice (1-4): ").strip()

    if choice == '1':
        add_book()
    elif choice == '2':
        view_books()
    elif choice == '3':
        search_book()  # <-- This must match the function name exactly
    elif choice == '4':
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")