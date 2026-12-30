from code_agent.memory import Memory
from code_agent.llm_providers.base import LLMProvider


class Context:
    def __init__(self, provider: LLMProvider, memory: Memory, max_tokens: int = 4096, threshold: float = 0.5):
        self.provider = provider
        self.memory = memory
        self.max_tokens = max_tokens
        self.threshold = threshold

    def needs_compact(self) -> bool:
        return (self.max_tokens * self.threshold) <= self.estimate_tokens()

    def estimate_tokens(self) -> int:
        messages = self.memory.to_agent()
        chars = sum(len(str(message)) for message in messages)
        return chars // 4

    def _compact(self):
        pass

    def _summarize(self):
        pass
