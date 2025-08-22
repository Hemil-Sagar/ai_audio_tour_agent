from dataclasses import dataclass
from typing import Any

@dataclass
class RunResult:
    output: Any

class Runner:
    def __init__(self, agent):
        self.agent = agent

    async def run(self, input_data: str) -> RunResult:
        result = await self.agent.run(input_data)
        return RunResult(output=result)
