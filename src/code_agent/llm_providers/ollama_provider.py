import uuid

from ollama import Client

from code_agent.llm_providers.base import LLMProvider, LLMResponse, ToolCall
from code_agent.tools.tools import Tool


class OllamaProvider(LLMProvider):
    def __init__(self, client: Client):
        self.client = client


    def send(self, system: str, tools: list[Tool], messages: list[dict]) -> LLMResponse:
        resp = self.client.chat(
            model="qwen3.5:9b",
            messages=[
                {"role": "system", "content": system},
                *messages,
            ],
            tools=[{
                "type": "function",
                "function": {
                    "name": t.name,
                    "description": t.description,
                    "parameters": t.parameters,
                }
            } for t in tools],
        )

        return LLMResponse(
            input_tokens=resp.prompt_eval_count or 0,
            output_tokens=resp.eval_count or 0,
            message=resp.message.content or None,
            tool_calls=self._normalize_tool_calls(resp.message.tool_calls),
        )

    def _normalize_tool_calls(self, tool_calls: list[dict] | None):
        if tool_calls is None:
            return None

        return [
            ToolCall(id=self._generate_tool_call_id(), name=t.function.name, args=t.function.arguments)
            for t in tool_calls
        ]

    @staticmethod
    def _generate_tool_call_id():
        return f"call_{uuid.uuid4().hex}"
