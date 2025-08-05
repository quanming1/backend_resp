import datetime

from database.connection import Base
from pydantic import BaseModel
from sqlalchemy import Column, Integer, Text, DateTime


class NoteModel(Base):
    __tablename__ = "notes"
    id = Column(
        Integer, primary_key=True, autoincrement=True, nullable=False, index=True
    )
    content = Column(Text, nullable=False, index=True)
    created_at = Column(DateTime, nullable=False, default=datetime.datetime.now())

    class Config:
        orm_mode = True


class NoteCreate(BaseModel):
    content: str


class NoteResponse(BaseModel):
    content: str
    id: int
    created_at: datetime.datetime

    class Config:
        from_attributes = True
