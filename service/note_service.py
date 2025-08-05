from dao.note_dao import NoteDao
from database.models.note import NoteModel, NoteCreate


class NoteService:
    note_dao: NoteDao

    def __init__(self, note_dao: NoteDao):
        self.note_dao = note_dao

    def get_by_id(self, note_id: int):
        return self.note_dao.get_by_id(note_id)

    def add(self, note_content: NoteCreate) -> NoteModel:
        return self.note_dao.add(note_content)
