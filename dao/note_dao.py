from sqlalchemy.orm import Session
from database.models.note import NoteModel, NoteCreate


class NoteDao:
    _db: Session

    def __init__(self, db: Session):
        self._db = db

    def get_by_id(self, note_id: int):
        return self._db.query(NoteModel).filter(NoteModel.id == note_id).first()

    def add(self, note_create: NoteCreate):
        node_model = NoteModel(content=note_create.content)
        self._db.add(node_model)
        self._db.commit()
        self._db.refresh(node_model)

        return node_model
