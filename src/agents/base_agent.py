class BaseAgent:
    def __init__(self, name, role, provider, model, system_prompt):
        self.name = name
        self.role = role
        self.provider = provider
        self.model = model
        self.system_prompt = system_prompt

    def get_info(self):
        return {
            "name": self.name,
            "role": self.role,
            "provider": self.provider,
            "model": self.model
        }

    def respond(self, message):
        raise NotImplementedError(
            "Each agent must implement its own response method."
        )