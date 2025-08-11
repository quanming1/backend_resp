import os
from pydantic import BaseModel


class LLMConfig(BaseModel):
    base_url: str | None = os.getenv(
        "LLM_BASE_URL", "https://dashscope.aliyuncs.com/compatible-mode/v1"
    )
    api_key: str | None = os.getenv("LLM_API_KEY", "sk-74c28443a4c44ae0a72b6aaff5abff21")
    model: str = os.getenv("LLM_MODEL", "qwen-plus")
    system_prompt: str = os.getenv("LLM_SYSTEM_PROMPT", "默认回答中文")


settings = LLMConfig()
