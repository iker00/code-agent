from typing import Annotated
from code_agent.tools.tools import tool, build_description, TOOLS


def test_build_description_simple():
    def dummy_fn(age: int, name: str = "Agente"):
        pass

    schema = build_description(dummy_fn)

    assert schema["properties"]["age"]["type"] == "integer"
    assert "age" in schema["required"]
    assert "name" not in schema["required"]


def test_build_description_with_annotated():
    def complex_fn(
            city: Annotated[str, "La ciudad a buscar"]
    ):
        pass

    schema = build_description(complex_fn)
    assert schema["properties"]["city"]["description"] == "La ciudad a buscar"


def test_tool_decorator_registration():
    TOOLS.clear()

    @tool(description="Prueba")
    def test_tool(x: int):
        return str(x)

    assert len(TOOLS) == 1
    assert TOOLS[0].name == "test_tool"
    assert TOOLS[0].description == "Prueba"
