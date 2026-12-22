from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class ContentBlock:
    type: str
    text: str


@dataclass
class MessageResponse:
    content: list[ContentBlock]


class _Messages:
    def create(
        self, *, model: str, max_tokens: int, messages: list[dict[str, str]]
    ) -> MessageResponse:
        prompt = messages[-1]["content"]
        text = f"[本地模拟响应，未调用 {model}；收到 {len(prompt)} 个字符]"
        return MessageResponse(content=[ContentBlock(type="text", text=text)])


class Anthropic:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        self.messages = _Messages()


def create_message(
    prompt: str, model: str = "claude-sonnet-5-6", max_tokens: int = 1024
) -> str:
    response = Anthropic().messages.create(
        model=model,
        max_tokens=max_tokens,
        messages=[{"role": "user", "content": prompt}],
    )
    return "".join(block.text for block in response.content if block.type == "text")
