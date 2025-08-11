from typing import Generic, Optional, TypeVar
from pydantic import BaseModel

DataT = TypeVar("DataT")


class CommonResponse(BaseModel, Generic[DataT]):
    code: int = 0
    message: str = "请求成功"
    data: Optional[DataT] = None
    success: bool = False

    @staticmethod
    def ok(data: DataT):
        return CommonResponse(data=data, message="请求成功", code=0, success=True)

    @staticmethod
    def fail(msg: str):
        return CommonResponse(data=None, message=msg, code=1, success=False)
