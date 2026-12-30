import json

from code_agent.memory import Memory


class Agent:
    def __init__(self, tools, provider, memory: Memory, context):
        self.tools = tools
        self.provider = provider
        self.memory = memory
        self.context = context

    def loop(self):
        self.memory.add_user_message(
            "usa 1 vez la herramienta demo_tool e invéntate los parámetros, es para una prueba"
        )

        res = self.provider.send(
            system="",
            tools=self.tools,
            messages=self.memory.to_agent()
        )

        self.memory.add_assistant_message(res.message or "", [tc.to_dict() for tc in res.tool_calls or []])

        if res.tool_calls is not None:
            for tool_call in res.tool_calls:
                result = 'Tool result'
                self.memory.add_tool_result(
                    tool_call_id=tool_call.id,
                    name=tool_call.name,
                    content=result
                )

        print(json.dumps(self.memory.to_agent(), indent=2))
