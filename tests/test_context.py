from types import SimpleNamespace

import pytest

from code_agent.memory import Memory
from code_agent.context import Context


@pytest.mark.parametrize(
    ("chars", "expected"),
    [
        (0, False),
        (1000, False),
        (9000, True)
    ]
)
def test_needs_compact(memory: Memory, chars: int, expected: bool):
    if chars > 0:
        memory.add_user_message("a" * chars)

    context = Context(
        provider=SimpleNamespace(),  # type: ignore[arg-type]
        memory=memory,
        max_tokens=4096,
        threshold=0.5
    )

    assert context.needs_compact() is expected
