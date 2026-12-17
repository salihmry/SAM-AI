from pathlib import Path
from agents.base_agent import BaseAgent


class OperationsAgent(BaseAgent):

    def __init__(self, llm_client):
        prompt_path = (
            Path(__file__).resolve().parents[2]
            / "prompts"
            / "operations_prompt.txt"
        )

        system_prompt = prompt_path.read_text(encoding="utf-8")

        super().__init__(
            name="Operations Agent",
            role="Operations Coordinator",
            provider="gemini",
            model="gemini-3.5-flash-lite",
            system_prompt=system_prompt
        )

        self.llm_client = llm_client

    def respond(self, message):
        return self.llm_client.generate(
            self.provider,
            self.model,
            self.system_prompt,
            message
        )