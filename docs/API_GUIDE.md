# 蓝鹰AI网关 | BlueEagle AI Gateway

## 简介

蓝鹰AI网关是全球顶尖大模型统一API网关，一站式接入所有主流AI模型。

## 核心优势

- **0.09x 消耗倍率** — 仅为官方定价的9%
- **1:1 充值比例** — 1元人民币 = 1美元官方额度
- **100% 原生号池** — 无掺假、无共享
- **OpenAI兼容** — 零代码迁移
- **永久有效** — 额度不清零

## 快速开始

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://ahg.codes/v1"
)

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "Hello!"}]
)
print(response.choices[0].message.content)
```

## API文档

### Base URL
```
https://ahg.codes/v1
```

### 支持的端点

| 端点 | 方法 | 描述 |
|:---|:---|:---|
| `/v1/chat/completions` | POST | 对话补全 |
| `/v1/completions` | POST | 文本补全 |
| `/v1/embeddings` | POST | 文本嵌入 |
| `/v1/images/generations` | POST | 图像生成 |
| `/v1/audio/speech` | POST | 语音合成 |
| `/v1/models` | GET | 模型列表 |

### 认证方式

```
Authorization: Bearer YOUR_API_KEY
```

## 联系方式

官网: https://ahg.codes
