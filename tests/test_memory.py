from code_agent.memory import Memory, _Message


def test_add_user_message(memory: Memory):
    memory.add_user_message("Hello")
    assert memory.to_agent() == [{"role": "user", "content": "Hello"}]


def test_add_assistant_message(memory: Memory):
    memory.add_assistant_message(
        content="Hello",
        tool_calls=[{"name": "Tool1", "args": {"arg1": "value1"}}]
    )
    assert memory.to_agent() == [{
        "role": "assistant",
        "content": "Hello",
        "tool_calls": [{"name": "Tool1", "args": {"arg1": "value1"}}]
    }]


def test_add_tool_call(memory: Memory):
    memory.add_tool_result(tool_call_id="1", name="demo_tool", content="test")

    assert memory.to_agent() == [{
        "role": "tool",
        "name": "demo_tool",
        "tool_call_id": "1",
        "content": "test",
    }]
