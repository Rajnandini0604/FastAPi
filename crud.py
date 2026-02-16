from sqlalchemy.orm import Session
import models, schemas


def create_author(db: Session, author: schemas.AuthorCreate):
    db_author = models.Author(name=author.name, bio=author.bio)
    db.add(db_author)
    db.commit()
    db.refresh(db_author)
    return db_author


def create_category(db: Session, category: schemas.CategoryCreate):
    db_category = models.Category(name=category.name)
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category


def create_book(db: Session, book: schemas.BookCreate):
    db_book = models.Book(
        title=book.title,
        isbn=book.isbn,
        publication_year=book.publication_year,
        author_id=book.author_id
    )

    if book.category_ids:
        db_book.categories = db.query(models.Category).filter(
            models.Category.id.in_(book.category_ids)
        ).all()

    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

def get_authors(db: Session):
    return db.query(models.Author).all()


def get_categories(db: Session):
    return db.query(models.Category).all()


def get_books(db: Session):
    return db.query(models.Book).all()

def get_books_filtered(db: Session, author_id=None, category_id=None, year=None, limit=10):
    query = db.query(models.Book)

    if author_id:
        query = query.filter(models.Book.author_id == author_id)

    if year:
        query = query.filter(models.Book.publication_year == year)

    if category_id:
        query = query.join(models.Book.categories).filter(models.Category.id == category_id)

    return query.limit(limit).all()

def get_authors(db: Session):
    return db.query(models.Author).all()

def get_categories(db: Session):
    return db.query(models.Category).all()


def get_books(db: Session):
    return db.query(models.Book).all()

def update_author(db: Session, author_id: int, author: schemas.AuthorCreate):
    db_author = db.query(models.Author).filter(models.Author.id == author_id).first()

    if db_author:
        db_author.name = author.name
        db_author.bio = author.bio
        db.commit()
        db.refresh(db_author)

    return db_author

def update_book(db: Session, book_id: int, book: schemas.BookCreate):
    db_book = db.query(models.Book).filter(models.Book.id == book_id).first()

    if db_book:
        db_book.title = book.title
        db_book.isbn = book.isbn
        db_book.publication_year = book.publication_year
        db_book.author_id = book.author_id

        if book.category_ids:
            db_book.categories = db.query(models.Category).filter(
                models.Category.id.in_(book.category_ids)
            ).all()

        db.commit()
        db.refresh(db_book)

    return db_book

def delete_author(db: Session, author_id: int):
    db_author = db.query(models.Author).filter(models.Author.id == author_id).first()

    if db_author:
        db.delete(db_author)
        db.commit()

    return db_author

def delete_book(db: Session, book_id: int):
    db_book = db.query(models.Book).filter(models.Book.id == book_id).first()

    if db_book:
        db.delete(db_book)
        db.commit()

    return db_book

def get_total_books(db):
    books = db.query(models.Book).all()
    return {"total_books": len(books)}

def get_average_year(db):
    books = db.query(models.Book).all()

    if not books:
        return {"average_year": 0}

    avg = sum(book.publication_year for book in books) / len(books)
    return {"average_year": avg}

def get_author_book_range(db, author_id):
    books = db.query(models.Book).filter(models.Book.author_id == author_id).all()

    if not books:
        return {"message": "No books for this author"}

    oldest = min(books, key=lambda b: b.publication_year)
    newest = max(books, key=lambda b: b.publication_year)

    return {
        "oldest": oldest.title,
        "newest": newest.title
    }

def get_first_n_books(db, n):
    books = db.query(models.Book).all()
    sorted_books = sorted(books, key=lambda b: b.title)
    return sorted_books[:n]

def check_category_years(db: Session, category_id: int):

    books = (
        db.query(models.Book)
        .join(models.Book.categories)
        .filter(models.Category.id == category_id)
        .all()
    )

    if not books:
        return {"message": "No books in this category"}

    result = all(book.publication_year is not None for book in books)
    return {"all_have_year": result}


def has_books_by_author(db, author_id):
    books = db.query(models.Book).filter(models.Book.author_id == author_id).all()
    return {"exists": len(books) > 0}


def has_books_by_category(db, category_id):
    books = (
        db.query(models.Book)
        .join(models.book_category)
        .filter(models.book_category.c.category_id == category_id)
        .all()
    )

    return {"exists": len(books) > 0}

def books_per_author(db):
    authors = db.query(models.Author).all()

    result = []
    for author in authors:
        count = len(author.books)
        result.append({"author": author.name, "count": count})

    return result


def books_per_category(db):
    categories = db.query(models.Category).all()

    result = []

    for category in categories:
        count = len(category.books)
        result.append({"category": category.name, "count": count})

    return result


def authors_with_books(db):
    authors = db.query(models.Author).all()

    result = []
    for author in authors:
        books = sorted(author.books, key=lambda b: b.publication_year)

        result.append({
            "author": author.name,
            "books": [book.title for book in books]
        })

    return result
