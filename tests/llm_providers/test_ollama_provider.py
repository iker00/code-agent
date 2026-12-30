from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from code_agent.llm_providers import OllamaProvider, LLMResponse, ToolCall


@pytest.fixture
def mock_client():
    return MagicMock()


@pytest.fixture
def provider(mock_client):
    provider = OllamaProvider(client=mock_client)
    provider._generate_tool_call_id = lambda: "call_123"
    return provider


def test_chat_without_tools(provider, mock_client):
    mock_client.chat.return_value = SimpleNamespace(
        prompt_eval_count=10,
        eval_count=5,
        message=SimpleNamespace(
            content="Test",
            tool_calls=[]
        )
    )

    res = provider.send(system="", tools=[], messages=[{}])

    assert res == LLMResponse(
        input_tokens=10,
        output_tokens=5,
        message="Test",
        tool_calls=[],
    )


def test_chat_with_tools(provider, mock_client):
    mock_client.chat.return_value = SimpleNamespace(
        prompt_eval_count=10,
        eval_count=5,
        message=SimpleNamespace(
            content=None,
            tool_calls=[
                SimpleNamespace(
                    function=SimpleNamespace(
                        id="call_123",
                        name="test_tool",
                        arguments={
                            "param1": "value1",
                            "param2": 123,
                        }
                    )
                )
            ]
        ),
    )

    res = provider.send(system="", tools=[], messages=[{}])

    assert res == LLMResponse(
        input_tokens=10,
        output_tokens=5,
        message=None,
        tool_calls=[
            ToolCall(id="call_123", name="test_tool", args={"param1": "value1", "param2": 123}),
        ],
    )
