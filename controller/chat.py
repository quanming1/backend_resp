from fastapi import APIRouter
from typing import Dict, Any, Union, List

from starlette.responses import StreamingResponse

from database.models.chat import ChatModel
from schemas.common_response import CommonResponse

from service.chat_service import chat_service

chat_route = APIRouter()


@chat_route.post("/chat")
async def chat(req: Dict[str, Any]):
    session_id: str = req["session_id"]
    question: str = req["message"]
    return StreamingResponse(
        chat_service.stream_sse(question=question, session_id=session_id),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )


@chat_route.get("/chat", response_model=CommonResponse[Union[List[ChatModel], str]])
def response(session_id: str):
    if not session_id:
        return CommonResponse.fail("session_id 不能为空")
    chat_model = chat_service.get_message_by_session_id(session_id)
    return CommonResponse.ok(chat_model)
