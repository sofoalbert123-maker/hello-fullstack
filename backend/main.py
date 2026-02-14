from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy import Column, Integer, String, text
from sqlalchemy.orm import declarative_base
import os

# Database setup
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://hello:hello123@postgres:5432/hellodb")
engine = create_async_engine(DATABASE_URL, echo=True)
AsyncSessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
Base = declarative_base()

# Model
class Message(Base):
    __tablename__ = "messages"
    id = Column(Integer, primary_key=True, index=True)
    content = Column(String, nullable=False)

# FastAPI app
app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # Insert 'Hello World' if table is empty
    async with AsyncSessionLocal() as session:
        result = await session.execute(text("SELECT COUNT(*) FROM messages"))
        count = result.scalar()
        if count == 0:
            await session.execute(
                text("INSERT INTO messages (content) VALUES (:content)"),
                {"content": "Hello World"}
            )
            await session.commit()

@app.get("/api/message")
async def get_message():
    async with AsyncSessionLocal() as session:
        result = await session.execute(text("SELECT content FROM messages LIMIT 1"))
        message = result.scalar()
        return {"message": message}
