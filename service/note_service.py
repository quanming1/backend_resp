from dao.note_dao import NoteDao


class NoteService:
    note_dao: NoteDao

    def __init__(self, note_dao: NoteDao):
        self.note_dao = note_dao

    def get_by_id(self, note_id: int):
        return self.note_dao.get_by_id(note_id)

    def add(self, note_content: str):
        print("增加了", note_content)
