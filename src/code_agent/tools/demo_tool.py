from typing import Annotated

from .tools import tool

@tool(description="A demo tool")
def demo_tool(
        param1: Annotated[str, "The first parameter"],
        param2: Annotated[int, "The second parameter"],
        param3: str = "Default"
):
    return f"Hello, {param1} {param2} {param3}!"