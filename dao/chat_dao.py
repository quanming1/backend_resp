from datetime import datetime
from typing import List

from database.es.connection import es
from database.models.chat import ChatModel


class ChatDao:
    _INDEX_NAME = "chat"

    def __init__(self):
        if not es.indices.exists(index=self._INDEX_NAME):
            es.indices.create(
                index=self._INDEX_NAME,
                body={
                    "mappings": {
                        "properties": {
                            "message_id": {"type": "keyword"},
                            "role": {"type": "keyword"},
                            "content": {"type": "text"},
                            "created_at": {"type": "date"},
                            "owner_id": {"type": "integer"},
                            "session_id": {"type": "keyword"},
                        }
                    }
                },
            )

    def get_message_by_session_id(self, session_id: str) -> List[ChatModel]:
        try:
            result = es.search(
                index=self._INDEX_NAME,
                body={
                    "query": {"term": {"session_id": session_id}},
                    "sort": [{"created_at": {"order": "asc"}}],  # 按时间升序排列
                },
            )

            messages = []
            if result and "hits" in result and "hits" in result["hits"]:
                for hit in result["hits"]["hits"]:
                    source = hit["_source"]
                    messages.append(
                        ChatModel(
                            message_id=hit["_id"],
                            role=source["role"],
                            content=source["content"],
                            created_at=source["created_at"],
                            owner_id=source["owner_id"],
                            session_id=source["session_id"]
                        )
                    )

            return messages
        except Exception as e:
            print(f"获取会话消息失败: {str(e)}")
            return []

    def add(self, role: str, content: str, session_id: str, message_id: str) -> str:
        res = es.create(
            index=self._INDEX_NAME,
            id=message_id,
            body={
                "role": role,
                "content": content,
                "created_at": datetime.now(),
                "owner_id": 1,
                "session_id": session_id,
            },
        )
        return res.get("_id")


chat_dao = ChatDao()

__all__ = ["chat_dao"]
