from pydantic import BaseModel

class BookCreate(BaseModel):
    title: str
    author: str
    genre: str
    published_year: int

class BookResponse(BookCreate):
    id: int

    class Config:
        from_attributes = True