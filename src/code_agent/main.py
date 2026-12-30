from code_agent.agent import Agent
from code_agent.context import Context
from code_agent.llm_providers.factory import ProviderFactory
from code_agent.memory import Memory
from code_agent.llm_providers.ollama_provider import OllamaProvider
from code_agent.tools.tools import get_tools


def main():
    tools = get_tools()
    memory = Memory()
    provider = ProviderFactory.get_ollama_provider()
    context = Context(provider, memory)
    agent = Agent(
        tools=tools,
        context=context,
        provider=provider,
        memory=memory
    )

    agent.loop()


if __name__ == '__main__':
    main()
