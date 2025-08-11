from dao.note_dao import NoteDao, note_dao
from database.models.note import NoteModel, NoteCreate


class NoteService:
    note_dao: NoteDao

    def __init__(self, note_dao: NoteDao):
        self.note_dao = note_dao

    def get_by_id(self, note_id: int):
        return self.note_dao.get_by_id(note_id)

    def add(self, note_content: NoteCreate) -> NoteModel:
        return self.note_dao.add(note_content)

    def edit(self, note: NoteModel) -> NoteModel:
        return self.note_dao.edit(note)

    def delete(self, note_id: int):
        return self.note_dao.delete(note_id)

    def get_all(self, limit: int = 10, offset: int = 0):
        return self.note_dao.get_all(limit, offset)


# 直接暴露实例
note_service = NoteService(note_dao=note_dao)
