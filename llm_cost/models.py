"""
Data models for LLM Cost Calculator.
"""
from enum import Enum
from dataclasses import dataclass
from typing import Optional, List

class Provider(str, Enum):
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    GOOGLE = "google"
    LOCAL = "local"
    COHERE = "cohere"
    MISTRAL = "mistral"

@dataclass
class ModelPricing:
    input_price: float   # per 1K tokens
    output_price: float  # per 1K tokens
    context_window: int = 4096
    description: str = ""

@dataclass
class ModelInfo:
    name: str
    provider: Provider
    pricing: ModelPricing
    capabilities: List[str]
    is_local: bool = False
