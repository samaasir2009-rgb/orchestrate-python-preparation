books = [
    {
        "title": "C++ Programming",
        "author": "Bjarne Stroustrup",
        "available": True
    },
    {
        "title": "Python Basics",
        "author": "John",
        "available": True
    },
    {
        "title": "C++ Programming",
        "author": "Bjarne Stroustrup",
        "available": True
    }
]


books.append({
    "title": "Java Programming",
    "author": "James Gosling",
    "available": True
})


def view_books():
    print("\n--- Library Books ---")

    for book in books:
        print("Title:", book["title"])
        print("Author:", book["author"])
        print("Available:", book["available"])
        print("-------------------")


def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")

    new_book = {
        "title": title,
        "author": author,
        "available": True
    }

    books.append(new_book)
    print("Book added successfully!")


def search_book():
    search_title = input("Enter book title to search: ")

    for book in books:
        if book["title"].lower() == search_title.lower():
            print("Book found!")
            print("Title:", book["title"])
            print("Author:", book["author"])
            print("Available:", book["available"])
            return

    print("Book not found!")


def issue_book():
    issue_title = input("Enter book title to issue: ")

    for book in books:
        if book["title"].lower() == issue_title.lower():
            if book["available"]:
                book["available"] = False
                print("Book issued successfully!")
            else:
                print("Book is not available!")
            return

    print("Book not found!")


def return_book():
    return_title = input("Enter book title to return: ")

    for book in books:
        if book["title"].lower() == return_title.lower():
            if not book["available"]:
                book["available"] = True
                print("Book returned successfully!")
            else:
                print("This book was not issued!")
            return

    print("Book not found!")


while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        issue_book()
    elif choice == "5":
        return_book()
    elif choice == "6":
        print("Thank you for using the Library System!")
        break
    else:
        print("Invalid choice!")