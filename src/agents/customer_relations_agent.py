from pathlib import Path
from agents.base_agent import BaseAgent


class CustomerRelationsAgent(BaseAgent):

    def __init__(self, llm_client):
        prompt_path = (
            Path(__file__).resolve().parents[2]
            / "prompts"
            / "customer_relations_prompt.txt"
        )

        system_prompt = prompt_path.read_text(encoding="utf-8")

        super().__init__(
            name="Customer Relations Agent",
            role="Customer Support Specialist",
            provider="groq",
            model="openai/gpt-oss-20b",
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