from dataclasses import dataclass
from typing import Protocol

from code_agent.tools.tools import Tool


@dataclass
class ToolCall:
    id: str
    name: str
    args: str

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "args": self.args,
        }


@dataclass
class LLMResponse:
    input_tokens: int
    output_tokens: int
    message: str | None = None
    tool_calls: list[ToolCall] | None = None

    @property
    def tokens(self):
        return self.input_tokens + self.output_tokens


class LLMProvider(Protocol):
    def send(self, system: str, tools: list[Tool], messages: list[dict]) -> LLMResponse: ...
