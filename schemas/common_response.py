from typing import Generic, Optional, TypeVar
from pydantic import BaseModel

DataT = TypeVar("DataT")

class common_response(BaseModel, Generic[DataT]):
    code: int = 0
    message: str = "请求成功"
    data: Optional[DataT] = None

    @staticmethod
    def success(data: DataT):
        return common_response(data=data, message="请求成功", code=0)
