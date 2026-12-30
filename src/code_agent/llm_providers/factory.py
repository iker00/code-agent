from code_agent.llm_providers import OllamaProvider


class ProviderFactory:

    @classmethod
    def get_ollama_provider(cls):
        from ollama import Client
        client = Client(host="http://192.168.1.131:11434")
        return OllamaProvider(client)
