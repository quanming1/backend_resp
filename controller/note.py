from typing import Dict, Any

from fastapi import APIRouter

from database.models.note import NoteCreate, NoteResponse
from schemas.common_response import CommonResponse
from schemas.pagination_response import PaginationResponse
from service.note_service import note_service

note_route = APIRouter(tags=["笔记存储"], prefix="/note")


@note_route.get(path="", response_model=CommonResponse[NoteResponse])
def get_by_id(note_id: int):
    return CommonResponse.ok(
        NoteResponse.model_validate(note_service.get_by_id(note_id))
    )


@note_route.get(path="/all", response_model=PaginationResponse[NoteResponse])
def get_all(offset: int = 0, limit: int = 10):
    data = note_service.get_all(limit, offset)
    return PaginationResponse(data=data, limit=limit, offset=offset, total=len(data))


@note_route.post(path="", response_model=CommonResponse[NoteResponse])
def add(note_create: NoteCreate):
    return CommonResponse.ok(
        NoteResponse.model_validate(note_service.add(note_create))
    )


@note_route.put(path="", response_model=CommonResponse[NoteResponse])
def edit(req: Dict[str, Any]):
    note = note_service.get_by_id(int(req.get("id")))
    note.content = req.get("content")
    new_note = note_service.edit(note)
    return CommonResponse.ok(NoteResponse.model_validate(new_note))


@note_route.delete(path="", response_model=CommonResponse[Dict[str, Any]])
def delete(req: Dict[str, Any]):
    note_id = int(req.get("id"))
    note_service.delete(note_id)
    return CommonResponse.ok({"delete": True})
