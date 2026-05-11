from database import books

def borrow_book(book_id):
    if book_id not in books:
        return "Error: Book not found."

        if books[book_id]["available"]:
            books[book_id]["available"] = False
            return f"Success: You have borrowed '{books[book_id]['title']}' "
            
        else:
            return f"Sorry, '{books[book_id]['title']}' is currently not available."
    else:
        return "Error: Book Is already borrowed."