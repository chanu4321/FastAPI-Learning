# Always mark the fields you want to put in the database. BY HAND / MANUALLY in notebook or wherever.

from sqlmodel import SQLModel, Field, Relationship
from typing import Optional

# Database table
class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    email: str = Field(unique=True)
    college: str

    # relation: one user can have many books
    books: list["Book"] = Relationship(back_populates="owner")

# request body for creating a user
class UserCreate(SQLModel):
    name: str
    email: str
    college: str

# response body for returning a user
class UserRead(SQLModel):
    id: int
    name: str
    email: str
    college: str

# avoid circular import
from models.book import Book
User.model__rebuild()