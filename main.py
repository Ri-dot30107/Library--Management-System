import mysql.connector
from config import DB_CONFIG

conn = mysql.connector.connect(**DB_CONFIG)

cursor = conn.cursor()

# Add Book
def add_book():
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    quantity = int(input("Enter Quantity: "))

    query = """
    INSERT INTO books (title, author, quantity)
    VALUES (%s, %s, %s)
    """

    cursor.execute(query, (title, author, quantity))
    conn.commit()

    print("Book Added Successfully!")


# View Books
def view_books():
    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()

    print("\n--- Available Books ---")

    for book in books:
        print(book)


# Search Book
def search_book():
    title = input("Enter Book Title to Search: ")

    query = "SELECT * FROM books WHERE title LIKE %s"
    cursor.execute(query, ("%" + title + "%",))

    books = cursor.fetchall()

    if books:
        print("\n--- Search Results ---")
        for book in books:
            print(book)
    else:
        print("Book Not Found!")


# Add Student
def add_student():
    name = input("Enter Student Name: ")
    email = input("Enter Student Email: ")

    query = """
    INSERT INTO students (name, email)
    VALUES (%s, %s)
    """

    cursor.execute(query, (name, email))
    conn.commit()

    print("Student Added Successfully!")

# Issue Book
def issue_book():
    student_id = int(input("Enter Student ID: "))
    book_id = int(input("Enter Book ID: "))

    cursor.execute(
        "SELECT quantity FROM books WHERE book_id = %s",
        (book_id,)
    )

    book = cursor.fetchone()

    if book is None:
        print("Book Not Found!")

    elif book[0] <= 0:
        print("Book Not Available!")

    else:
        query = """
        INSERT INTO issued_books
        (book_id, student_id, issue_date, status)
        VALUES (%s, %s, CURDATE(), 'Issued')
        """

        cursor.execute(query, (book_id, student_id))

        cursor.execute(
            "UPDATE books SET quantity = quantity - 1 WHERE book_id = %s",
            (book_id,)
        )

        conn.commit()
        print("Book Issued Successfully!")

# Return Book
def return_book():
    issue_id = int(input("Enter Issue ID: "))

    cursor.execute(
        "SELECT book_id FROM issued_books WHERE issue_id = %s AND status = 'Issued'",
        (issue_id,)
    )

    record = cursor.fetchone()

    if record is None:
        print("Invalid Issue ID or Book Already Returned!")

    else:
        book_id = record[0]

        cursor.execute(
            "UPDATE issued_books SET status = 'Returned', return_date = CURDATE() WHERE issue_id = %s",
            (issue_id,)
        )

        cursor.execute(
            "UPDATE books SET quantity = quantity + 1 WHERE book_id = %s",
            (book_id,)
        )

        conn.commit()
        print("Book Returned Successfully!")

# Main Menu
while True:
    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Add Student")
    print("5. Issue Book")
    print("6.Return Book")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        add_student()

    elif choice == "5":
        issue_book()
    elif choice == "6":
        return_book()
    elif choice == "7":
        break

    else:
        print("Invalid Choice!")

cursor.close()
conn.close()