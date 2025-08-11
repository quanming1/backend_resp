from database.es.connection import es
from database.models.chat import SessionModel


class SessionDao:
    _INDEX = "session"

    def __init__(self):
        if not es.indices.exists(index=self._INDEX):
            es.indices.create(
                index=self._INDEX,
                body={
                    "mappings": {
                        "properties": {
                            "session_id": {"type": "keyword"},
                            "title": {"type": "keyword"},
                            "created_at": {"type": "date"},
                            "updated_at": {"type": "date"},
                            "user_id": {"type": "integer"},
                            "message_list": {
                                "type": "nested",
                                "properties": {
                                    "message_id": {"type": "keyword"},
                                    "role": {"type": "keyword"},
                                    "content": {"type": "text"},
                                    "created_at": {"type": "date"},
                                    "state": {"type": "integer"},
                                },
                            },
                        }
                    }
                },
            )

    def get_by_id(self, session_id) -> SessionModel | None:
        """根据 session_id 获取会话详情"""
        res = es.search(
            index=self._INDEX,
            body={
                "query": {"term": {"session_id": session_id}},
                "sort": [{"created_at": {"order": "asc"}}],
            },
        )
        hits = res.get("hits", {}).get("hits", [])
        if not hits:
            return None
        return hits[0].get("_source")

    def get_session_without_message_list(self, user_id: int):
        res = es.search(
            index=self._INDEX,
            body={
                "query": {"term": {"user_id": user_id}},
                "_source": {"excludes": ["message_list"]},
            },
        )
        hits = res.get("hits", {}).get("hits", [])
        return [hit.get("_source") for hit in hits]

    def add_message(self, session_id: str, message: dict):
        """向指定会话添加消息"""
        es.update_by_query(
            index=self._INDEX,
            body={
                "script": {
                    "source": """
                        ctx._source.message_list.add(params.message); 
                        ctx._source.updated_at = params.updated_at;
                    """,
                    "params": {"message": message, "updated_at": "now"},
                },
                "query": {"term": {"session_id": session_id}},
            },
        )

    def edit_session_title(self, session_id: str, title: str):
        es.update(
            index=self._INDEX,
            id=session_id,
            body={"doc": {"title": title, "updated_at": "now"}},
        )


session_dao = SessionDao()

__all__ = ["session_dao"]
