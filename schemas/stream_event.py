from pydantic import BaseModel
from enum import Enum, auto


class StreamEventType(Enum):
    THINKING = 1
    REPLAYING = auto()
    PREPARE = auto()
    ERROR = auto()
    SENSITIVE = auto()


class StreamEventMeta(BaseModel):
    is_too_long: bool  # 内容超长了


class StreamEvent(BaseModel):
    content: str | None = None
    type: StreamEventType
    error_msg: str | None = None
    meta: StreamEventMeta | None = None
    message_id: str

    def to_json(self) -> str:
        return self.model_dump_json(by_alias=True, exclude_none=True)
