from pydantic import BaseModel
from typing import List, Optional

class CategoryCreate(BaseModel):
    name: str


class AuthorCreate(BaseModel):
    name: str
    bio: Optional[str]


class BookCreate(BaseModel):
    title: str
    isbn: str
    publication_year: int
    author_id: int
    category_ids: List[int] = []
