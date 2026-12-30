import pytest

from code_agent.memory import Memory

@pytest.fixture
def memory() -> Memory:
    return Memory()