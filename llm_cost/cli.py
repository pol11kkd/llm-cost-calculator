"""
CLI for LLM Cost Calculator.
"""
import argparse
import sys
from .calculator import estimate_cost, count_tokens, compare_providers
from .models import Provider

def main():
    parser = argparse.ArgumentParser(description="LLM Cost Calculator")
    parser.add_argument("prompt", nargs="?", help="Prompt text or @file")
    parser.add_argument("--model", default="gpt-4o", help="Model name (e.g., gpt-4o, claude-3-5-sonnet)")
    parser.add_argument("--provider", default="openai", choices=[p.value for p in Provider], help="Provider")
    parser.add_argument("--max-tokens", type=int, default=4096, help="Max output tokens")
    parser.add_argument("--file", help="Read prompt from file")
    parser.add_argument("--compare", help="Comma-separated list of provider/model to compare")
    parser.add_argument("--tokens-only", action="store_true", help="Only count tokens")
    
    args = parser.parse_args()
    
    # Get prompt
    prompt = args.prompt
    if args.file:
        with open(args.file) as f:
            prompt = f.read()
    if not prompt and not args.tokens_only:
        print("Error: Provide prompt or --file", file=sys.stderr)
        sys.exit(1)
    
    provider = Provider(args.provider)
    
    if args.tokens_only and prompt:
        tokens = count_tokens(prompt, args.model)
        print(f"Tokens: {tokens}")
        return
    
    if args.compare:
        models = [m.strip() for m in args.compare.split(",")]
        results = compare_providers(prompt, models, args.max_tokens)
        print("\nCost Comparison:")
        print("-" * 40)
        for model, cost in results.items():
            if cost is not None:
                print(f"  {model}: ${cost:.6f}")
            else:
                print(f"  {model}: N/A (unsupported)")
        return
    
    if prompt:
        tokens = count_tokens(prompt, args.model)
        cost = estimate_cost(prompt, args.model, provider, args.max_tokens)
        print(f"Model: {args.provider}/{args.model}")
        print(f"Input tokens: {tokens}")
        print(f"Estimated cost: ${cost:.6f}")

if __name__ == "__main__":
    main()
