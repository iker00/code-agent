import inspect
from dataclasses import dataclass
from typing import Annotated, Callable, get_type_hints, get_origin, get_args

TOOLS: list[Tool] = []


@dataclass
class Tool:
    name: str
    description: str
    parameters: dict
    fn: Callable[..., str]


TYPE_MAP = {
    str: "string",
    int: "integer",
    float: "number",
    bool: "boolean",
}


def build_description(fn):
    """Build the parameters JSON schema from the function signature."""
    hints = get_type_hints(fn, include_extras=True)
    properties, required = {}, []

    for name, param in inspect.signature(fn).parameters.items():
        hint = hints.get(name)
        prop = {}

        if hint is None:
            raise TypeError(f"Missing type hint for parameter {name}")

        if get_origin(hint) is Annotated:
            hint, desc = get_args(hint)[:2]
            prop["description"] = desc

        prop["type"] = TYPE_MAP[hint]
        properties[name] = prop

        if param.default is inspect.Parameter.empty:
            required.append(name)

    return {"type": "object", "properties": properties, "required": required}


def tool(description: str = None):
    def decorator(fn):
        tool_name = fn.__name__
        parameters = build_description(fn)
        TOOLS.append(Tool(tool_name, description, parameters, fn))
        return fn

    return decorator


def get_tools() -> list[Tool]:
    return TOOLS
