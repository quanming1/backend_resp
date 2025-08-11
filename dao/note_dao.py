from sqlalchemy.orm import Session
from database.models.note import NoteModel, NoteCreate
from sqlalchemy import delete
from database.connection import get_db


class NoteDao:
    _db: Session

    def __init__(self, db: Session):
        self._db = db

    def get_by_id(self, note_id: int):
        return self._db.query(NoteModel).filter(NoteModel.id == note_id).first()

    def add(self, note_create: NoteCreate):
        node_model = NoteModel(content=note_create.content, title=note_create.title)
        self._db.add(node_model)
        self._db.commit()
        self._db.refresh(node_model)

        return node_model

    def edit(self, note: NoteModel):
        self._db.commit()
        self._db.refresh(note)

        return note

    def delete(self, note_id: int):
        stmt = delete(NoteModel).where(note_id == NoteModel.id)
        self._db.execute(stmt)
        self._db.commit()

    def get_all(self, limit: int = 10, offset: int = 0):
        return self._db.query(NoteModel).limit(limit).offset(offset).all()


# 直接暴露实例
note_dao = NoteDao(next(get_db()))
