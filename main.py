"""Smart Library Management System - Unit 2 data structures project."""
import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("library_data.json")
library = []  # list of dictionaries; each dictionary represents one book


def load_library():
    """Load saved records and restore ISBN tuples."""
    global library
    if DATA_FILE.exists():
        try:
            records = json.loads(DATA_FILE.read_text(encoding="utf-8"))
            library = [dict(record, isbn=tuple(record.get("isbn", []))) for record in records]
        except (json.JSONDecodeError, TypeError):
            print("Saved data could not be read; starting with an empty catalogue.")
            library = []


def save_library():
    """Save records to JSON (tuples are represented as JSON lists)."""
    records = [dict(book, isbn=list(book["isbn"])) for book in library]
    DATA_FILE.write_text(json.dumps(records, indent=4), encoding="utf-8")


def get_book(book_id):
    return next((book for book in library if book["book_id"].lower() == book_id.lower()), None)


def add_book():
    book_id = input("Book ID: ").strip()
    if not book_id or get_book(book_id):
        print("Invalid or duplicate Book ID.")
        return
    title = input("Title: ").strip().title()
    author = input("Author: ").strip().title()
    publisher = input("Publisher: ").strip()
    category = input("Category: ").strip().title()
    isbn_text = input("ISBN (13 digits, hyphens allowed): ").strip().replace("-", "")
    if not isbn_text.isdigit() or len(isbn_text) != 13:
        print("ISBN must contain exactly 13 digits.")
        return
    price_text = input("Price: ").strip()
    try:
        price = float(price_text)
        if price < 0:
            raise ValueError
    except ValueError:
        print("Price must be a non-negative number.")
        return
    shelf = input("Shelf number: ").strip()
    library.append({"book_id": book_id, "title": title, "author": author,
                    "publisher": publisher, "category": category,
                    "isbn": (isbn_text[:3], isbn_text[3:]), "price": price,
                    "shelf_number": shelf, "available": True})
    save_library()
    print("Book added successfully.")


def display_books(books=None):
    books = library if books is None else books
    if not books:
        print("No books found.")
        return
    for book in books:
        status = "Available" if book["available"] else "Borrowed"
        print(f"\nID: {book['book_id']} | {book['title']} | {book['author']}\n"
              f"Category: {book['category']} | ISBN: {'-'.join(book['isbn'])}\n"
              f"Publisher: {book['publisher']} | Price: ₹{book['price']:.2f} | "
              f"Shelf: {book['shelf_number']} | {status}")


def search_title():
    term = input("Enter title to search: ").strip().lower()
    matches = [book for book in library if term in book["title"].lower()]
    display_books(matches)


def update_book():
    book = get_book(input("Book ID to update: ").strip())
    if not book:
        print("Book not found.")
        return
    fields = {"1": "title", "2": "author", "3": "publisher", "4": "category", "5": "shelf_number"}
    print("1.Title  2.Author  3.Publisher  4.Category  5.Shelf number")
    choice = input("Field: ").strip()
    if choice not in fields:
        print("Invalid choice.")
        return
    value = input("New value: ").strip()
    key = fields[choice]
    book[key] = value.title() if key in ("title", "author", "category") else value
    save_library()
    print("Book updated successfully.")


def remove_book():
    book = get_book(input("Book ID to remove: ").strip())
    if not book:
        print("Book not found.")
        return
    library.remove(book)
    save_library()
    print("Book removed.")


def borrow_or_return():
    book = get_book(input("Book ID: ").strip())
    if not book:
        print("Book not found.")
        return
    if book["available"]:
        book["available"] = False
        print("Book marked as borrowed.")
    else:
        book["available"] = True
        print("Book marked as returned.")
    save_library()


def find_author():
    author = input("Author name: ").strip().lower()
    display_books([book for book in library if book["author"].lower() == author])


def reports():
    print("\nUnique categories:", sorted({book["category"] for book in library}))
    print("Unique authors:", sorted({book["author"] for book in library}))
    print("Available books:", sum(book["available"] for book in library))
    print("Total books:", len(library))
    print("\nAlphabetical list:")
    display_books(sorted(library, key=lambda book: book["title"].lower()))


def main():
    load_library()
    actions = {"1": add_book, "2": display_books, "3": search_title,
               "4": update_book, "5": remove_book, "6": borrow_or_return,
               "7": find_author, "8": reports}
    while True:
        print("\n=== SMART LIBRARY MANAGEMENT SYSTEM ===")
        print("1 Add book | 2 Display all | 3 Search title | 4 Update | 5 Remove")
        print("6 Borrow/Return | 7 Find by author | 8 Reports | 0 Exit")
        choice = input("Choose: ").strip()
        if choice == "0":
            save_library()
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Please choose a valid option.")


if __name__ == "__main__":
    main()
