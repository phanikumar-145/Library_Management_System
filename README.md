# Library Management System

A Library Management System built using Python, FastAPI, Streamlit, SQLAlchemy, and PostgreSQL. The application provides a simple interface to manage library book records through Create, Read, Update, and Delete operations.

## Project Overview

Managing book records manually can be time-consuming and difficult to maintain.

This project provides a simple digital solution for managing library information. Users can add new books, view available books, update existing records, and delete books through an interactive Streamlit interface.

The application uses FastAPI to handle backend API requests, SQLAlchemy for database operations, and PostgreSQL for persistent data storage.

## Key Features

- Add new books to the library.
- View all available books.
- Retrieve book information using its ID.
- Update existing book details.
- Delete books from the library.
- Store book records in PostgreSQL.
- Use SQLAlchemy ORM for database operations.
- Validate incoming data using Pydantic.
- Interactive Streamlit frontend.
- FastAPI Swagger documentation for API testing.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| FastAPI | Backend REST API development |
| Streamlit | Interactive frontend |
| PostgreSQL | Relational database |
| SQLAlchemy | Database ORM |
| Pydantic | Request data validation |
| Psycopg2 | PostgreSQL connectivity |
| Uvicorn | Running the FastAPI server |
| Requests | Frontend-to-backend communication |
| Pandas | Displaying book records |

## Project Architecture

```text
             User
              |
              |
       Streamlit Frontend
              |
              |
        HTTP Requests
              |
              |
        FastAPI Backend
              |
              |
       Pydantic Validation
              |
              |
       SQLAlchemy ORM
              |
              |
        PostgreSQL
              |
              |
       Store Book Records
              |
              |
       Return API Response
              |
              |
       Display Results
```

## Project Structure

```text
Library_Management_System/
|
|-- app.py
|-- main.py
|-- database.py
|-- models.py
|-- schemas.py
|-- requirements.txt
|-- .gitignore
```

### Main Files

**app.py**

Contains the Streamlit frontend. Users can add books, view all books, update existing records, and delete books.

**main.py**

Contains the FastAPI application and REST API endpoints. It handles book creation, retrieval, updating, and deletion.

**database.py**

Configures the PostgreSQL database connection using SQLAlchemy. It creates the database engine and session factory.

**models.py**

Defines the SQLAlchemy Book model and its database table structure.

**schemas.py**

Defines Pydantic models for validating incoming book data and structuring API responses.

**requirements.txt**

Contains the Python dependencies required to run the project.

## Database Design

The application uses a PostgreSQL database named `library_db`.

### Books Table

| Column | Data Type | Description |
|---|---|---|
| id | Integer | Primary key |
| title | String | Book title |
| author | String | Book author |
| genre | String | Book category |
| published_year | Integer | Year of publication |

### SQL Table Structure

```sql
CREATE TABLE books (
    id SERIAL PRIMARY KEY,
    title VARCHAR NOT NULL,
    author VARCHAR NOT NULL,
    genre VARCHAR NOT NULL,
    published_year INTEGER
);
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/phanikumar-145/Library_Management_System.git
```

Navigate to the project directory:

```bash
cd Library_Management_System
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Make sure PostgreSQL is installed and running.

Create a database named:

```sql
CREATE DATABASE library_db;
```

The current database configuration in `database.py` is:

```python
DATABASE_URL = "postgresql://postgres:root@localhost:5432/library_db"
```

Update the username, password, host, and database name according to your PostgreSQL configuration.

### 5. Start the FastAPI Backend

Run the following command:

```bash
uvicorn main:app --reload
```

The backend will run at:

```text
http://127.0.0.1:8000
```

### 6. Open FastAPI Documentation

Visit:

```text
http://127.0.0.1:8000/docs
```

You can test the API endpoints using Swagger UI.

### 7. Start the Streamlit Frontend

Open a second terminal and activate the virtual environment.

Run:

```bash
streamlit run app.py
```

The Library Management System interface will open in your browser.

Make sure the FastAPI backend is running before using the Streamlit frontend.

## API Endpoints

The application provides the following REST API endpoints.

### 1. Add a Book

**Method:** POST

**Endpoint:**

```http
/books
```

Request body:

```json
{
  "title": "Python Programming",
  "author": "John Smith",
  "genre": "Programming",
  "published_year": 2024
}
```

Adds a new book to the database.

### 2. View All Books

**Method:** GET

**Endpoint:**

```http
/books
```

Returns all available book records.

### 3. Get Book by ID

**Method:** GET

**Endpoint:**

```http
/books/{book_id}
```

Example:

```http
/books/1
```

Retrieves a specific book using its ID.

If the requested book does not exist, the API returns a 404 error.

### 4. Update a Book

**Method:** PUT

**Endpoint:**

```http
/books/{book_id}
```

Request body:

```json
{
  "title": "Advanced Python Programming",
  "author": "John Smith",
  "genre": "Programming",
  "published_year": 2025
}
```

Updates the details of an existing book.

### 5. Delete a Book

**Method:** DELETE

**Endpoint:**

```http
/books/{book_id}
```

Example:

```http
/books/1
```

Deletes the selected book from the database.

### 6. Home Endpoint

**Method:** GET

**Endpoint:**

```http
/
```

Returns a welcome response from the API.

## How to Use the Application

1. Start the PostgreSQL database.
2. Run the FastAPI backend.
3. Start the Streamlit frontend.
4. Select Add Book from the sidebar.
5. Enter the book title, author, genre, and publication year.
6. Click Add to save the book.
7. Select View Books to display available records.
8. Select Update Book to modify an existing record using its ID.
9. Select Delete Book to remove a book using its ID.

## CRUD Operations

| Operation | HTTP Method | Endpoint |
|---|---|---|
| Create | POST | `/books` |
| Read all | GET | `/books` |
| Read by ID | GET | `/books/{book_id}` |
| Update | PUT | `/books/{book_id}` |
| Delete | DELETE | `/books/{book_id}` |

## Future Improvements

- Add member registration and management.
- Implement book borrowing and return functionality.
- Track book availability.
- Add search functionality by title and author.
- Implement overdue book tracking.
- Add user authentication and authorization.
- Introduce role-based access for librarians and members.
- Add pagination for large book collections.
- Improve frontend validation and error handling.
- Move database credentials into environment variables.

## Author

**Phani Kumar**

AI/ML and Generative AI Developer

GitHub: https://github.com/phanikumar-145

## Project Purpose

This project demonstrates practical implementation of REST API development, CRUD operations, relational database management, SQLAlchemy ORM, Pydantic validation, and frontend-backend integration using Python.
