# database.py
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# SQLite database (simple and file-based)
DATABASE_URL = "sqlite+aiosqlite:///./books.db"

# Create async engine
engine = create_async_engine(DATABASE_URL)

# Create session factory
AsyncSessionLocal = sessionmaker(
    engine, class_=AsyncSession
)

# Base class for models
Base = declarative_base()

# Dependency to get DB session
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
