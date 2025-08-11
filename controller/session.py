from typing import Union, Any

from fastapi import APIRouter

from dao.session_dao import session_dao
from database.models.chat import SessionModel
from schemas.common_response import CommonResponse

session_route = APIRouter(prefix="/session", tags=["session"])


@session_route.get("", response_model=CommonResponse[Union[SessionModel, None]])
def get_session(session_id: str):
    session_item = session_dao.get_by_id(session_id)
    return CommonResponse.ok(session_item)


@session_route.get("/list", response_model=CommonResponse[Any])
def get_session_list():
    session_list = session_dao.get_session_without_message_list(user_id=1)
    return CommonResponse.ok(session_list)
