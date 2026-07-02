<div align="center">

# 🦅 蓝鹰AI网关 | BlueEagle AI Gateway

**全球顶尖大模型统一API网关 — 一站式接入所有主流AI模型**

*Your Gateway to Every AI Model — One API, All Models, 9% Cost*

[![Official Site](https://img.shields.io/badge/官网-ahg.codes-blue?style=for-the-badge&logo=global)](https://ahg.codes)
[![Price](https://img.shields.io/badge/价格-0.09x_官方定价-success?style=for-the-badge)](https://ahg.codes)
[![Rate](https://img.shields.io/badge/充值-1%3A1_比例-orange?style=for-the-badge)](https://ahg.codes)
[![Pool](https://img.shields.io/badge/号池-100%25_原生官方-9cf)](https://ahg.codes)
[![Free Test](https://img.shields.io/badge/测试-注册即送_免费额度-purple?style=for-the-badge)](https://ahg.codes)
[![Compatible](https://img.shields.io/badge/兼容-OpenAI_接口规范-green?style=for-the-badge)](https://ahg.codes)

---

**🔥 Slogan: 官方模型，零成本迁移，十分之一价格**
**🔥 Slogan: Official Models, Zero Migration, One-Tenth Price**

</div>

---

## 📖 项目简介 | About

> [!TIP]
> **蓝鹰AI网关** 是一个面向开发者和企业的高质量AI大模型中转服务。通过统一API接口，您可以同时访问 OpenAI、Anthropic、Google 等全球顶尖AI模型，**仅需官方定价的9%**，**1元充值=1美元官方额度**。

> **BlueEagle AI Gateway** is a premium AI model proxy service for developers and enterprises. Access the world's top AI models — OpenAI, Anthropic, Google, and more — through a single unified API at **only 9% of official pricing** with a **1 CNY = 1 USD** recharge ratio.

🎯 **为什么选择蓝鹰？**
- 💰 **极致性价比** — 消耗倍率仅0.09x，同样的预算获得10倍以上的使用量
- 🔄 **零代码迁移** — 完全兼容OpenAI接口规范，改一个base_url即可
- 🛡️ **原生号池** — 100%原生官方API Key，无掺假、无共享、无二次中转
- ⚡ **高可用** — 多账号智能负载均衡 + 毫秒级自动故障切换
- 🎁 **免费测试** — 注册即送测试额度，零成本体验

---

## ✨ 核心优势 | Core Advantages

| 特性 | 详情 | Details |
|:---|:---|:---|
| 💰 **超低价格** | 消耗倍率仅 **0.09x**，官方定价的9% | Only **0.09x** multiplier, 91% savings |
| 💵 **1:1充值** | 充1元人民币 = 1美元官方额度 | **1 CNY = 1 USD** official credits |
| 🛡️ **原生号池** | 100%原生官方Key，无任何掺假 | **100% genuine** official API keys |
| 🔀 **负载均衡** | 多账号智能轮询，毫秒级故障切换 | Smart multi-account load balancing |
| 🔌 **兼容OpenAI** | 完全兼容OpenAI SDK，零代码迁移 | **Drop-in replacement** for OpenAI API |
| ♾️ **永久有效** | 额度不清零，用多少付多少 | Credits **never expire** |
| 🎁 **免费测试** | 注册即送测试额度 | **Free credits** on signup |

---

## 📋 支持模型 | Supported Models

| 提供商 Provider | 模型 Models | 状态 Status |
|:---|:---|:---:|
| **OpenAI** | GPT-4o, GPT-4o-mini, GPT-4-Turbo, GPT-4, GPT-3.5-Turbo, o1, o1-mini, o3-mini | ✅ 已支持 |
| **Anthropic** | Claude 4 Sonnet, Claude 4 Opus, Claude 3.5 Sonnet, Claude 3 Opus, Claude 3 Sonnet, Claude 3 Haiku | ✅ 已支持 |
| **Google** | Gemini 2.5 Pro, Gemini 2.5 Flash, Gemini 2.0 Flash, Gemini 1.5 Pro | ✅ 已支持 |
| **Antigravity** | Antigravity系列模型 | ✅ 已支持 |
| **DeepSeek** | DeepSeek-V3, DeepSeek-R1 | 🔜 即将支持 |
| **通义千问** | Qwen-Max, Qwen-Plus | 🔜 即将支持 |
| **Meta Llama** | Llama 3, Llama 3.1 | 🔜 即将支持 |

> 📌 **持续更新中** — 更多模型正在接入，欢迎提Issue请求支持

---

## 🚀 快速开始 | Quick Start

### 1. 获取API密钥 | Get Your API Key

访问 [https://ahg.codes](https://ahg.codes) 注册账号，在控制台获取API Key（注册即送免费测试额度）。

Visit [https://ahg.codes](https://ahg.codes) to sign up and get your API key from the dashboard. **Free trial credits included!**

### 2. 配置Base URL | Configure Base URL

```
https://ahg.codes/v1
```

### 3. 调用示例 | Code Examples

#### curl

```bash
curl https://ahg.codes/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {
        "role": "user",
        "content": "Hello! 你好！"
      }
    ],
    "max_tokens": 1024
  }'
```

#### Python (OpenAI SDK)

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://ahg.codes/v1"
)

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Hello! 你好！"}
    ],
    max_tokens=1024
)

print(response.choices[0].message.content)
```

#### Node.js

```javascript
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: 'YOUR_API_KEY',
  baseURL: 'https://ahg.codes/v1'
});

const response = await client.chat.completions.create({
  model: 'gpt-4o',
  messages: [
    { role: 'system', content: 'You are a helpful assistant.' },
    { role: 'user', content: 'Hello! 你好！' }
  ],
  max_tokens: 1024
});

console.log(response.choices[0].message.content);
```

> 💡 **提示**: 以上代码与OpenAI官方SDK完全兼容，只需将 `api_key` 和 `base_url` 替换即可，**无需修改任何其他代码**。

---

## 💰 充值与计费 | Pricing & Billing

### 计费规则 | Billing Rules

| 项目 | 说明 |
|:---|:---|
| 充值比例 | **1 CNY = 1 USD** (1元人民币 = 1美元官方额度) |
| 消耗倍率 | **0.09x** (仅为官方定价的9%) |
| 计费方式 | 按量计费，用多少付多少 |
| 额度有效期 | **永久有效，不清零** |
| 最低充值 | 无最低充值限制 |

### 费用对比示例 | Cost Comparison Example

以 **GPT-4o** 为例（官方价格：$5.00 / 1M input tokens）：

| 使用量 | 官方费用 | 蓝鹰AI费用 | 节省 |
|:---:|:---:|:---:|:---:|
| 100万 tokens (1M) | $5.00 (~¥36) | **¥3.3** | **91%** |
| 500万 tokens (5M) | $25.00 (~¥180) | **¥16.5** | **91%** |
| 1000万 tokens (10M) | $50.00 (~¥360) | **¥33** | **91%** |

> 📌 充值10元即可获得相当于官方$10（约¥72）的使用额度！

---

## ⚔️ 竞品对比 | Competitor Comparison

| 特性 Feature | 蓝鹰AI网关 | 普通中转站 | 官方直连 |
|:---|:---:|:---:|:---:|
| 价格倍率 | **0.09x** ⭐ | 0.5x ~ 1.5x | 1.0x |
| 充值比例 | **1:1 (CNY:USD)** ⭐ | 5:1 ~ 8:1 | 7:1 |
| 号池质量 | **100%原生官方** ⭐ | 混合/共享 | 官方 |
| 接口兼容性 | **OpenAI兼容** ⭐ | 部分兼容 | 原生 |
| 负载均衡 | **多账号智能** ⭐ | 单账号 | 官方 |
| 故障切换 | **毫秒级自动** ⭐ | 手动/不支持 | 官方 |
| 额度有效期 | **永久有效** ⭐ | 30~90天 | 按月 |
| 支持模型数 | **10+主流模型** | 3~5个 | 1家 |
| 免费测试 | ✅ | ❌ | ✅ |
| 注册门槛 | 低 | 中 | 高（需外币卡） |

---

## 🏗️ 架构说明 | Architecture

```
┌─────────────┐     ┌──────────────────┐     ┌─────────────────┐
│   Developer  │────▶│  BlueEagle AI    │────▶│  Official APIs  │
│   开发者应用  │     │  Gateway 网关    │     │  官方AI接口     │
└─────────────┘     └──────────────────┘     └─────────────────┘
                           │
                    ┌──────┴──────┐
                    │  智能路由层   │
                    │  Smart Router │
                    └──────┬──────┘
              ┌─────────────┼─────────────┐
              ▼             ▼             ▼
        ┌──────────┐ ┌──────────┐ ┌──────────┐
        │  OpenAI  │ │ Anthropic│ │  Google  │
        │  号池集群 │ │  号池集群 │ │  号池集群 │
        └──────────┘ └──────────┘ └──────────┘
```

**核心特性**：
- **多账号号池管理** — 每个模型配置多个原生官方Key，自动轮询
- **健康检测** — 实时监控每个Key的状态，自动剔除异常Key
- **智能调度** — 根据负载、延迟、配额等因素智能选择最优Key
- **透明代理** — 返回结果与官方API完全一致，无任何修改

---

## 🔧 进阶用法 | Advanced Usage

### 流式输出 | Streaming

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://ahg.codes/v1"
)

stream = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "Write a poem"}],
    stream=True
)

for chunk in stream:
    print(chunk.choices[0].delta.content or "", end="", flush=True)
```

### 多模型切换 | Multi-Model Switching

```python
models = ["gpt-4o", "claude-3-5-sonnet-20241022", "gemini-2.5-pro"]

for model in models:
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": "Hello!"}]
    )
    print(f"[{model}] {response.choices[0].message.content[:50]}...")
```

### Embedding | 向量嵌入

```python
embedding = client.embeddings.create(
    model="text-embedding-3-small",
    input="Hello world"
)
print(embedding.data[0].embedding[:5])
```

---

## ❓ 常见问题 | FAQ

<details>
<summary><b>🔒 安全性如何保证？</b></summary>

所有通信均通过HTTPS加密，API Key存储采用AES-256加密。我们不会记录您的请求内容，仅保留必要的计费日志（模型、token用量等）。
</details>

<details>
<summary><b>💰 额度用完了怎么办？</b></summary>

额度永久有效，不会清零。充值即时到账，无最低充值限制。建议根据使用量适当充值。
</details>

<details>
<summary><b>🔄 如何从官方API迁移？</b></summary>

只需将代码中的 `base_url` 改为 `https://ahg.codes/v1`，API Key替换为蓝鹰AI的Key即可。完全兼容OpenAI SDK，零代码迁移。
</details>

<details>
<summary><b>⚡ 服务稳定性如何？</b></summary>

采用多账号负载均衡 + 毫秒级故障切换机制，单个Key异常不影响服务。SLA目标99.9%可用性。
</details>

<details>
<summary><b>📊 支持哪些计费方式？</b></summary>

支持支付宝、微信支付充值，按量计费，用多少扣多少，无订阅、无月费。
</details>

---

## 📞 联系与支持 | Contact & Support

| 渠道 Channel | 链接 Link |
|:---|:---|
| 🌐 **官方网站** | [https://ahg.codes](https://ahg.codes) |
| 💬 **在线客服** | 网站右下角在线客服 |
| 📧 **邮件** | 通过官网联系 |
| 📖 **使用文档** | [https://ahg.codes](https://ahg.codes) |

---

## ⚠️ 免责声明 | Disclaimer

本项目仅提供AI模型API聚合代理服务，不存储、不修改、不审核用户的请求和响应内容。用户须遵守所在地法律法规及各AI服务提供商的使用条款，不得将服务用于任何违法违规用途。使用本服务即表示您同意遵守相关法律法规。

This project provides AI model API aggregation proxy services only. We do not store, modify, or review user requests and responses. Users must comply with local laws and regulations and the terms of service of respective AI providers. By using this service, you agree to comply with all applicable laws and regulations.

---

<div align="center">

**⭐ 如果这个项目对您有帮助，请给个Star！⭐**

**If this project helps you, please give it a Star! ⭐**

[🦅 开始使用 | Get Started](https://ahg.codes)

</div>
