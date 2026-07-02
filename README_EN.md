# 🦅 BlueEagle AI Gateway

**One API for All AI Models — Official Models at 9% Cost**

[![Official Site](https://img.shields.io/badge/Website-ahg.codes-blue?style=for-the-badge&logo=global)](https://ahg.codes)
[![Price](https://img.shields.io/badge/Price-0.09x_Official-success?style=for-the-badge)](https://ahg.codes)
[![Rate](https://img.shields.io/badge/Recharge-1%3A1_CNY_to_USD-orange?style=for-the-badge)](https://ahg.codes)
[![Pool](https://img.shields.io/badge/API_Pool-100%25_Official_Keys-9cf)](https://ahg.codes)

## What is BlueEagle AI Gateway?

BlueEagle AI Gateway is a premium AI model aggregation service. Access the world's best AI models — **GPT-4o, Claude 4, Gemini 2.5**, and more — through a **single OpenAI-compatible API** at **only 9% of official pricing**.

## Why BlueEagle?

- **0.09x Cost** — Pay only 9% of official API prices
- **1:1 Recharge** — 1 CNY = 1 USD official credits
- **100% Genuine Keys** — Native official API pool, no shared or fake keys
- **Zero Migration** — Drop-in replacement for OpenAI API
- **Load Balanced** — Smart multi-key routing with automatic failover
- **Free Trial** — Get free credits on signup

## Quick Start

```bash
curl https://ahg.codes/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{"model":"gpt-4o","messages":[{"role":"user","content":"Hello!"}]}'
```

```python
from openai import OpenAI

client = OpenAI(api_key="YOUR_API_KEY", base_url="https://ahg.codes/v1")
response = client.chat.completions.create(model="gpt-4o", messages=[{"role":"user","content":"Hello!"}])
print(response.choices[0].message.content)
```

## Supported Models

| Provider | Models |
|:---|:---|
| OpenAI | GPT-4o, GPT-4o-mini, GPT-4-Turbo, o1, o3-mini |
| Anthropic | Claude 4 Sonnet, Claude 4 Opus, Claude 3.5 Sonnet |
| Google | Gemini 2.5 Pro, Gemini 2.5 Flash, Gemini 2.0 Flash |
| Antigravity | Antigravity series |

## Pricing

| Item | Rate |
|:---|:---|
| Recharge Ratio | **1 CNY = 1 USD** |
| Cost Multiplier | **0.09x** (9% of official) |
| Billing | Pay-as-you-go |
| Expiry | **Never** |

Example: 1M GPT-4o input tokens costs **$5.00 officially** but only **¥3.3 via BlueEagle** — a 91% saving!

## Contact

🌐 [https://ahg.codes](https://ahg.codes)

## Disclaimer

This project provides AI model API aggregation proxy services only. Users must comply with local laws and the terms of service of respective AI providers.

---

<div align="center">

**⭐ Star this repo if it helps you! ⭐**

[🦅 Get Started](https://ahg.codes)

</div>
