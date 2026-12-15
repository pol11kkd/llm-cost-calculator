# 💰 LLM Cost Calculator

> **Calculate LLM API costs before you spend** — estimate tokens, compare providers, optimize spend.

## Features
- 🎯 Accurate token counting (tiktoken)
- 💵 Real-time pricing for OpenAI, Anthropic, Gemini, Cohere, Mistral
- 🏠 Local models (Ollama, llama.cpp) - $0 cost
- 📊 Cost comparison table across providers
- 🔮 Estimate costs for RAG, fine-tuning, batch jobs
- 🐍 Python library + CLI

## Install
```bash
pip install llm-cost-calculator
```

## Quick Start
```bash
# CLI
llm-cost "Explain quantum computing" --model gpt-4o --provider openai

# Python
from llm_cost import estimate_cost
cost = estimate_cost(prompt="Your prompt", model="gpt-4o", provider="openai")
print(f"Estimated cost: ${cost:.4f}")
```

## Supported Providers
| Provider | Models | Pricing Source |
|----------|--------|----------------|
| OpenAI | GPT-4o, GPT-4, GPT-3.5, o1 | Official API |
| Anthropic | Claude 3.5 Sonnet, Opus, Haiku | Official API |
| Google | Gemini 1.5 Pro, Flash | Official API |
| Local | Ollama, llama.cpp, vLLM | $0 |

## Commands
```bash
llm-cost "prompt" --model gpt-4o
llm-cost --file prompts.txt --model claude-3.5-sonnet
llm-cost --compare gpt-4o,claude-3.5-sonnet,gemini-1.5-pro
llm-cost --rag --chunks 10 --chunk-size 512
```

## Local Models
```bash
llm-cost "prompt" --model llama3:8b --provider ollama
# Cost: $0.0000
```

## Contributing
PRs welcome! Add providers, improve token counting, add features.

## License
MIT

## 🔗 Connect With Us

- 🤖 **Telegram Shop Bot:** [@AIfreeapi_bot](https://t.me/AIfreeapi_bot)
- 📢 **Telegram Channel:** [@channel234443](https://t.me/channel234443)
- 📖 **Dev.to:** [@ai_dev_tools](https://dev.to/l_o_54c2eee843f12a844b051)
- 🐦 **X/Twitter:** [@JetSettydutx](https://x.com/JetSettydutx)
- 📝 **Hashnode:** [@aidevtools](https://hashnode.com/@aidevtools)
- 💻 **GitHub (Main):** [github.com/pol11kkd/ai-dev-tools](https://github.com/pol11kkd/ai-dev-tools)
- 🚀 **GitHub (LLM Production Stack):** [github.com/pol11kkd/llm-production-stack](https://github.com/pol11kkd/llm-production-stack)
- 💰 **GitHub (LLM Cost Calculator):** [github.com/pol11kkd/llm-cost-calculator](https://github.com/pol11kkd/llm-cost-calculator)
