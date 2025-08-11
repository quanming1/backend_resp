from typing import Dict, List, Iterator, Generator

from openai import OpenAI
from openai.types.chat import ChatCompletionChunk

from core.settings import settings
from dao.chat_dao import chat_dao
from database.models.chat import ChatModel
from schemas.stream_event import StreamEvent, StreamEventType
import uuid


class ChatService:
    client: OpenAI

    def __init__(self):
        resolved_api_key = settings.api_key
        if not resolved_api_key:
            raise ValueError(
                "缺少 LLM_API_KEY 环境变量，请在运行环境中设置 LLM_API_KEY"
            )
        self.client = OpenAI(base_url=settings.base_url, api_key=resolved_api_key)

    def _get_history(self, session_id: str, user_content: str) -> List[Dict[str, str]]:
        history_chat_models = chat_dao.get_message_by_session_id(session_id)
        history_messages: List[Dict[str, str]] = []
        for chat_model in history_chat_models:
            history_messages.append(
                {"role": chat_model.role, "content": chat_model.content}
            )

        messages = [{"role": "system", "content": settings.system_prompt}]
        messages.extend(history_messages)
        messages.append({"role": "user", "content": user_content})
        return messages

    def stream_sse(self, question: str, session_id: str) -> Generator[str, None, None]:
        print(f"[chat] 开始流式输出, session_id={session_id}")
        message_id = str(uuid.uuid4()).replace("-", "")
        messages = self._get_history(session_id=session_id, user_content=question)
        chat_dao.add(
            "user",
            content=question,
            session_id=session_id,
            message_id=message_id + ":user",
        )
        stream = self.client.chat.completions.create(
            model=settings.model, stream=True, messages=messages
        )
        try:
            full_response = ""
            for chunk in stream:
                if (
                        chunk.choices
                        and chunk.choices[0].delta
                        and chunk.choices[0].delta.content
                ):
                    content = chunk.choices[0].delta.content
                    full_response += content
                    yield "data: " + StreamEvent(
                        content=content,
                        type=StreamEventType.REPLAYING,
                        message_id=message_id,
                    ).to_json() + "\n\n"

            if full_response:
                chat_dao.add(
                    role="assistant",
                    content=full_response,
                    session_id=session_id,
                    message_id=message_id + ":assistant",
                )
                print(
                    f"[chat] 完成并保存AI回复, session_id={session_id}, 长度={len(full_response)}"
                )
        except Exception as e:
            error_msg = f"错误：{str(e)}"
            print(f"[chat] 发生错误: {error_msg}")
            yield "data: " + StreamEvent(
                content=None,
                error_msg=error_msg,
                type=StreamEventType.ERROR,
                message_id=message_id,
            ).to_json() + "\n\n"
            chat_dao.add(
                "assistant",
                error_msg,
                session_id,
                message_id=message_id + ":assistant",
            )

    def get_message_by_session_id(self, session_id: str):
        return chat_dao.get_message_by_session_id(session_id=session_id)


chat_service = ChatService()
