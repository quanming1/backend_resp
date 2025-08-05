from fastapi import Depends
from dao.note_dao import NoteDao
from database.connection import get_db
from service.note_service import NoteService
from sqlalchemy.orm import Session


def get_note_dao(db: Session = Depends(get_db)):
    return NoteDao(db)


def get_note_service(note_dao: NoteDao = Depends(get_note_dao)):
    return NoteService(note_dao=note_dao)
