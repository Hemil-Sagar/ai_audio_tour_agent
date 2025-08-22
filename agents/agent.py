from agents.model_settings import ModelSettings

class Agent:
    def __init__(
        self,
        name: str,
        model_settings: ModelSettings = None,
        model: str = None,
        instructions: str = None,
        tools: list = None,
        output_type: str = "text"
    ):
        self.name = name

        if model_settings:
            self.model_settings = model_settings
            self.model = model_settings.model
        else:
            self.model = model or "gemini-1.5-flash"

        self.instructions = instructions or "You are a helpful agent."
        self.tools = tools or []
        self.output_type = output_type  # ✅ now works

    def run(self, prompt: str) -> str:
        return (
            f"[{self.name}] (model={self.model}, output={self.output_type})\n"
            f"Instructions: {self.instructions}\n"
            f"User: {prompt}"
        )
