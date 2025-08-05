from fastapi import APIRouter, Depends
from service.note_service import NoteService

note_router = APIRouter(tags=["笔记存储"], prefix="/note")


@note_router.get(path="")
def get_by_id(note_id: int, service: NoteService = Depends(NoteService)):
    return service.get_by_id(note_id=note_id)


@note_router.post(path="")
def add(note_content: str, service=NoteService()):
    return service.add(note_content)
