from fastapi import APIRouter, Depends

from database.models.note import NoteCreate, NoteResponse
from schemas.common_response import common_response
from service.note_service import NoteService
from dependences import get_note_service

note_router = APIRouter(tags=["笔记存储"], prefix="/note")


@note_router.get(path="", response_model=common_response[NoteResponse])
def get_by_id(note_id: int, service: NoteService = Depends(get_note_service)):
    return common_response.success(NoteResponse.from_orm(service.get_by_id(note_id)))


@note_router.post(path="", response_model=common_response[NoteResponse])
def add(note_content: str, service: NoteService = Depends(get_note_service)):
    return common_response.success(NoteResponse.from_orm(service.add(NoteCreate(note_content=note_content))))
