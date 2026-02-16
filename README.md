# 📚 Library Management API

This is a **FastAPI**-based RESTful API for managing a library system with **authors**, **books**, and **categories**.  
It supports CRUD operations, filtering, statistics, and basic authentication using **SQLite** via **SQLAlchemy ORM**.

---

## 🚀 Features

- **Authentication**
  - HTTP Basic Auth middleware for securing all endpoints except `/docs`, `/redoc`, and `/openapi.json`.
  - Default credentials:
    ```
    username: admin
    password: password
    ```

- **Authors**
  - Create, read, update, delete authors.
  - View statistics like books per author and author’s publication range.

- **Categories**
  - Create, read categories.
  - Check which books belong to a category.

- **Books**
  - Create, read, update, delete books.
  - Filter books by author, category, and publication year.
  - Retrieve statistics such as total books, average publication year, and first N books alphabetically.

- **Statistics**
  - Total books
  - Average publication year
  - Books per author / category
  - Authors with books sorted by publication year
  - Check if authors or categories have books
  - Category books with publication year validation

---

## 🛠️ Tech Stack

- **FastAPI** – Python web framework for building APIs.
- **SQLAlchemy** – ORM for interacting with SQLite database.
- **SQLite** – Lightweight relational database.
- **Pydantic** – Data validation for request and response models.

---

## 📁 Project Structure

├── main.py # FastAPI application & routes
├── auth_middleware.py # Basic HTTP auth middleware
├── database.py # Database engine, session, Base class
├── models.py # SQLAlchemy models (Author, Book, Category)
├── schemas.py # Pydantic schemas for request/response
├── crud.py # CRUD operations & statistics
└── library.db # SQLite database (auto-created)


---

## ⚡ Installation

1. **Clone repository**
   ```bash
   git clone <repo_url>
   cd <repo_folder>


---

## ⚡ Installation

1. **Clone repository**
   ```bash
   git clone <repo_url>
   cd <repo_folder>
   
2.Create virtual environment & install dependencies

python -m venv venv
source venv/bin/activate    # Linux/macOS
venv\Scripts\activate       # Windows

pip install fastapi uvicorn sqlalchemy pydantic

3.Run the API
uvicorn main:app --reload

4.Open API docs
Visit http://127.0.0.1:8000/docs to explore Swagger UI.

🔐 Authentication
Uses Basic Authentication via Authorization header.

Example header in Postman or cURL:

Authorization: Basic YWRtaW46cGFzc3dvcmQ=
YWRtaW46cGFzc3dvcmQ= is Base64 of admin:password.

📌 Endpoints
Authors
POST /authors/ – Create a new author

GET /authors/ – Get all authors

PUT /authors/{author_id} – Update author by ID

DELETE /authors/{author_id} – Delete author by ID

Categories
POST /categories/ – Create a new category

GET /categories/ – Get all categories

Books
POST /books/ – Create a new book

GET /books/ – Get all books

PUT /books/{book_id} – Update book by ID

DELETE /books/{book_id} – Delete book by ID

GET /books/filter/ – Filter books by author, category, year, limit

Statistics
GET /stats/total-books – Total number of books

GET /stats/average-year – Average publication year

GET /stats/author-range/{author_id} – Oldest & newest book by author

GET /stats/first-n-books – First N books alphabetically

GET /stats/category-year-check/{category_id} – Check if all books in a category have publication year

GET /stats/author-has-books/{author_id} – Check if author has books

GET /stats/category-has-books/{category_id} – Check if category has books

GET /stats/books-per-author – Number of books per author

GET /stats/books-per-category – Number of books per category

GET /stats/authors-with-books – List authors with their books sorted by year

🔄 CRUD Example
Create Author

POST /authors/
{
  "name": "J.K. Rowling",
  "bio": "British author, famous for Harry Potter series"
}
Create Book

POST /books/
{
  "title": "Harry Potter and the Philosopher's Stone",
  "isbn": "9780747532699",
  "publication_year": 1997,
  "author_id": 1,
  "category_ids": [1,2]
}
Filter Books

GET /books/filter/?author_id=1&year=1997&limit=5
✅ Notes
Database is SQLite and auto-created at ./library.db.

Middleware blocks unauthorized access; always include valid Authorization header.

Relationships:
Author → Books (One-to-Many)
Book ↔ Category (Many-to-Many)
