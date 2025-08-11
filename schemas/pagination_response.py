from typing import List, Generic, TypeVar

from pydantic import BaseModel

TYPE = TypeVar("TYPE")


class PaginationResponse(BaseModel, Generic[TYPE]):
    code: int = 0
    offset: int
    limit: int
    total: int
    data: List[TYPE]
