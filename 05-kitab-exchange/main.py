from fastapi import FastAPI
# from contextlib import asynccontextmanager
from database import create_tables
from routes import books, users

# @asynccontextmanager     --> THIS IS NEW AND BETTER
# async def lifespan(app: FastAPI):
#     print("Application startup complete.")
#     create_tables()
#     print("Database tables created.")
#     yield
#     print("Application shutdown complete.")

app = FastAPI(
    title="Kitab Exchange API",
    description="An API for managing books and users in the Kitab Exchange platform.",
    version="1.0.0",
    # lifespan=lifespan
)

@app.on_event("startup")  # --> LEGACY WAY, MIGHT FIND IN CODEBASE
def on_startup():
    create_tables()

app.include_router(users.router)
app.include_router(books.router)

@app.get("/")
def home():
    return {"message": "Welcome to the Kitab Exchange API!"}