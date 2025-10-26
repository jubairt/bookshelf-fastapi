# main.py
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from database import Base, engine, get_db
from schemas import BookCreate, BookUpdate
from models import Book
from auth import create_token, verify_token
from contextlib import asynccontextmanager
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from starlette.responses import JSONResponse


# -------------------------------
# Create tables when app starts
# -------------------------------
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup code
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield  # code after yield runs on shutdown (if needed)

app = FastAPI(lifespan=lifespan)

# -------------------------------------
# rate limiter
# -----------------------------

# Create limiter
limiter = Limiter(key_func=get_remote_address)

# Add exception handler for 429
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, lambda request, exc: JSONResponse(
    status_code=429, content={"detail": "Too many requests"}
))

# -------------------------------
# LOGIN to get JWT token
# -------------------------------
@app.post("/login")
def login(username: str, password: str):
    if username == "admin" and password == "1234":
        token = create_token(username)
        return {"access_token": token}
    raise HTTPException(status_code=401, detail="Invalid credentials")

# -------------------------------
# CRUD Operations 
# -------------------------------

# CREATE
@app.post("/books/", dependencies=[Depends(verify_token)])
@limiter.limit("10/minute") 
async def create_book(book: BookCreate, db: AsyncSession = Depends(get_db)):
    new_book = Book(title=book.title, author=book.author)
    db.add(new_book)
    await db.commit()
    await db.refresh(new_book)
    return new_book

# GET all books with rate limit
@app.get("/books/", dependencies=[Depends(verify_token)])
@limiter.limit("15/minute")  # 15 requests per 60 seconds per IP
async def get_books(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Book))
    return result.scalars().all()
# READ ONE
@app.get("/books/{book_id}", dependencies=[Depends(verify_token)])
@limiter.limit("15/minute") 
async def get_book(book_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Book).where(Book.id == book_id))
    book = result.scalar_one_or_none()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

# UPDATE
@app.put("/books/{book_id}", dependencies=[Depends(verify_token)])
@limiter.limit("10/minute") 
async def update_book(book_id: int, update_data: BookUpdate, db: AsyncSession = Depends(get_db)):
    # Fetch the book from DB
    result = await db.execute(select(Book).where(Book.id == book_id))
    book = result.scalar_one_or_none()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    # Update only the fields provided by client
    for key, value in update_data.model_dump(exclude_unset=True).items():
        setattr(book, key, value)

    # Commit changes and refresh
    await db.commit()
    await db.refresh(book)
    return book


# DELETE
@app.delete("/books/{book_id}", dependencies=[Depends(verify_token)])
@limiter.limit("5/minute") 
async def delete_book(book_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Book).where(Book.id == book_id))
    book = result.scalar_one_or_none()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    await db.delete(book)
    await db.commit()
    return {"message": "Book deleted successfully"}
