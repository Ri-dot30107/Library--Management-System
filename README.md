# Library Management System

A console-based Library Management System developed using Python and MySQL.

## Features
- Add new books
- View available books
- Search books by title
- Register students
- Issue books
- Return books
- Automatically update book quantity

## Technologies Used
- Python
- MySQL
- MySQL Connector

## Database
The project uses MySQL with three tables:
- books
- students
- issued_books

## How to Run
1. Install Python.
2. Install MySQL Server.
3. Install the required package:

   pip install mysql-connector-python

4. Create the database and tables using the SQL commands.
5. Create your local config.py using the required database credentials.
6. Run the application:

   python main.py
   ## Screenshots

### Search Book
![Search Book](search-book.png)

### Issue Book
![Issue Book](issue-book.png)

### Return Book
![Return Book](Return_Book.png)
