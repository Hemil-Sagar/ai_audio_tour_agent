from pydantic import BaseModel
from typing import Optional

class ModelSettings(BaseModel):
    model: str = "gemini-1.5-pro"   # default model
    temperature: float = 0.7
    top_p: float = 0.9
    max_output_tokens: Optional[int] = 1024
