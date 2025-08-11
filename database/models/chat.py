from datetime import datetime
from typing import List

from pydantic import BaseModel


class ChatModel(BaseModel):
    message_id: str
    role: str
    content: str
    created_at: datetime
    state: int


class SessionModel(BaseModel):
    session_id: str
    created_at: datetime
    updated_at: datetime
    title: str
    message_list: List[ChatModel]
    user_id: int
