from sqlmodel import SQLModel, Field, Relationship

class Book(SQLModel, table=True):
    pass