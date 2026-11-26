# Library Management System

A library management application with a FastAPI backend, Streamlit frontend, and PostgreSQL database. It allows users to add, view, update, and delete book records.

## Features

- Add new books with title, author, genre, and published year.
- View all books in a table.
- Retrieve a book by its ID through the API.
- Update an existing book.
- Delete a book.
- Store book records in PostgreSQL using SQLAlchemy.
- Validate API request data with Pydantic.
- Explore API endpoints through FastAPI Swagger documentation.

## Technology Stack

- Python
- FastAPI
- Streamlit
- PostgreSQL
- SQLAlchemy
- Pydantic
- Psycopg2
- Requests
- Pandas
- Uvicorn
- python-dotenv

## Project Structure

```text
Library_Management_System/
├── app.py
├── main.py
├── database.py
├── models.py
├── schemas.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/books` | Add a book |
| GET | `/books` | Get all books |
| GET | `/books/{book_id}` | Get a book by ID |
| PUT | `/books/{book_id}` | Update a book |
| DELETE | `/books/{book_id}` | Delete a book |
| GET | `/` | API welcome response |

### Example request

```json
{
  "title": "Clean Code",
  "author": "Robert C. Martin",
  "genre": "Software Engineering",
  "published_year": 2008
}
```

## Prerequisites

- Python 3.10 or later.
- PostgreSQL installed and running.
- A PostgreSQL database created for this project.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/phanikumar-145/Library_Management_System.git
cd Library_Management_System
```

### 2. Create a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS/Linux**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the PostgreSQL database

Create a database named `library_db` using PostgreSQL or pgAdmin:

```sql
CREATE DATABASE library_db;
```

### 5. Configure the database connection

Copy `.env.example` to a local file named `.env` and update the connection string with your PostgreSQL username and password.

```env
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/library_db
```

Do not upload `.env` or publish your database password.

## Run the Application

The application has two parts. Run them in separate terminals from the project directory. Activate the virtual environment in both terminals.

**Terminal 1: Start the FastAPI backend**

```bash
uvicorn main:app --reload
```

The backend runs at `http://127.0.0.1:8000`.

FastAPI interactive documentation:

```text
http://127.0.0.1:8000/docs
```

**Terminal 2: Start the Streamlit frontend**

```bash
streamlit run app.py
```

Open the local URL printed by Streamlit in your browser.

## How It Works

1. The user performs an action in the Streamlit interface.
2. The frontend sends an HTTP request to the FastAPI backend using the Requests library.
3. FastAPI validates incoming book data with the Pydantic schema.
4. SQLAlchemy communicates with the PostgreSQL database.
5. The API returns the result to Streamlit.
6. Streamlit displays the result or the list of books.

## Important Notes

- The backend and frontend must both be running for the full application to work.
- PostgreSQL must be running and the `library_db` database must exist.
- The updated `database.py` reads the database URL from the `DATABASE_URL` environment variable.
- The Streamlit frontend currently uses `http://127.0.0.1:8000` as its API address. Configure this separately before deploying the frontend and backend to different hosts.
- The current API does not include authentication, authorization, pagination, or automated tests.
- This is a learning project. Do not use it to store sensitive or production library data without adding appropriate security and operational controls.

## Future Improvements

- Add user login and role-based access.
- Add search and filtering by title, author, or genre.
- Add pagination for large book collections.
- Add automated tests for API endpoints.
- Use Alembic for database migrations.
- Add configurable frontend API URL and deployment instructions.
- Add validation for publication year and duplicate book records.
