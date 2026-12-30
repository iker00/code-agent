from dataclasses import dataclass
from typing import Literal, TypedDict

Role = Literal["user", "tool", "assistant"]


class ChatMessage(TypedDict, total=False):
    role: Role
    content: str
    name: str
    tool_name: str
    tool_call_id: str
    tool_calls: list[dict]


@dataclass(frozen=True)
class _Message:
    role: Role
    content: str | None = None
    name: str | None = None
    tool_call_id: str | None = None
    tool_calls: list[dict] | None = None

    def to_dict(self) -> ChatMessage:
        data: ChatMessage = {"role": self.role}
        if self.content is not None:
            data["content"] = self.content
        if self.name is not None:
            data["name"] = self.name
        if self.tool_call_id is not None:
            data["tool_call_id"] = self.tool_call_id
        if self.tool_calls is not None:
            data["tool_calls"] = self.tool_calls
        return data


class Memory:
    def __init__(self):
        self.memory: list[_Message] = []

    def _append(self, message: _Message):
        self.memory.append(message)

    def add_user_message(self, content: str):
        self._append(_Message(role="user", content=content))

    def add_assistant_message(self, content: str, tool_calls: list[dict]):
        self._append(_Message(role="assistant", content=content, tool_calls=tool_calls))

    def add_tool_result(self, tool_call_id: str, name: str, content: str):
        self._append(_Message(role="tool", tool_call_id=tool_call_id, name=name, content=content))

    def to_agent(self):
        return [message.to_dict() for message in self.memory]
