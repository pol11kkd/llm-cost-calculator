"""
Core cost calculation logic.
"""
import tiktoken
from typing import List, Dict, Optional
from .models import ModelPricing, Provider

# Pricing per 1K tokens (input, output) in USD
PRICING = {
    Provider.OPENAI: {
        "gpt-4o": ModelPricing(2.50, 10.00),
        "gpt-4o-mini": ModelPricing(0.15, 0.60),
        "gpt-4-turbo": ModelPricing(10.00, 30.00),
        "gpt-3.5-turbo": ModelPricing(0.50, 1.50),
        "o1-preview": ModelPricing(15.00, 60.00),
    },
    Provider.ANTHROPIC: {
        "claude-3-5-sonnet-20241022": ModelPricing(3.00, 15.00),
        "claude-3-5-haiku-20241022": ModelPricing(0.25, 1.25),
        "claude-3-opus-20240229": ModelPricing(15.00, 75.00),
    },
    Provider.GOOGLE: {
        "gemini-1.5-pro": ModelPricing(1.25, 5.00),
        "gemini-1.5-flash": ModelPricing(0.075, 0.30),
    },
    Provider.LOCAL: {
        "ollama": ModelPricing(0.0, 0.0),
        "llama.cpp": ModelPricing(0.0, 0.0),
    }
}

def count_tokens(text: str, model: str = "gpt-4o") -> int:
    """Count tokens using tiktoken."""
    try:
        encoding = tiktoken.encoding_for_model(model)
    except KeyError:
        encoding = tiktoken.get_encoding("cl100k_base")
    return len(encoding.encode(text))

def estimate_cost(
    prompt: str,
    model: str = "gpt-4o",
    provider: Provider = Provider.OPENAI,
    max_output_tokens: int = 4096
) -> float:
    """Estimate cost for a single completion."""
    input_tokens = count_tokens(prompt, model)
    pricing = PRICING.get(provider, {}).get(model)
    if not pricing:
        raise ValueError(f"Unknown model/provider: {model} / {provider}")
    
    input_cost = (input_tokens / 1000) * pricing.input_price
    output_cost = (max_output_tokens / 1000) * pricing.output_price
    return input_cost + output_cost

def compare_providers(prompt: str, models: List[str], max_output_tokens: int = 4096) -> Dict[str, float]:
    """Compare cost across multiple models."""
    results = {}
    for model_spec in models:
        provider_str, model_name = model_spec.split("/", 1)
        provider = Provider(provider_str)
        try:
            cost = estimate_cost(prompt, model_name, provider, max_output_tokens)
            results[model_spec] = cost
        except Exception:
            results[model_spec] = None
    return results
