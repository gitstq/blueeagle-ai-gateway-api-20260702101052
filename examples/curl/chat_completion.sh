#!/bin/bash
# BlueEagle AI Gateway - curl 示例
# 蓝鹰AI网关 curl 示例

# ============ 配置区 ============
API_KEY="YOUR_API_KEY"
BASE_URL="https://ahg.codes/v1"
# ================================

echo "🦅 蓝鹰AI网关 curl 示例"
echo "========================================"
echo ""

# 1. 基础对话
echo "【1】基础对话 - Chat Completion"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "Hello! 你好！"}
    ],
    "max_tokens": 256
  }' | python3 -m json.tool 2>/dev/null || cat

echo ""
echo ""

# 2. 流式输出
echo "【2】流式输出 - Streaming"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [{"role": "user", "content": "Say hello in 5 languages"}],
    "stream": true
  }'

echo ""
echo ""

# 3. Claude模型
echo "【3】Claude模型 - Anthropic"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "claude-3-5-sonnet-20241022",
    "messages": [{"role": "user", "content": "What is AI?"}],
    "max_tokens": 256
  }' | python3 -m json.tool 2>/dev/null || cat

echo ""
echo ""

# 4. Gemini模型
echo "【4】Gemini模型 - Google"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gemini-2.5-pro",
    "messages": [{"role": "user", "content": "What is quantum computing?"}],
    "max_tokens": 256
  }' | python3 -m json.tool 2>/dev/null || cat

echo ""
echo ""

# 5. 文本嵌入
echo "【5】文本嵌入 - Embedding"
curl -s "${BASE_URL}/embeddings" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "text-embedding-3-small",
    "input": "Hello world"
  }' | python3 -m json.tool 2>/dev/null || cat

echo ""
echo ""

# 6. 模型列表
echo "【6】获取模型列表 - List Models"
curl -s "${BASE_URL}/models" \
  -H "Authorization: Bearer ${API_KEY}" | python3 -m json.tool 2>/dev/null || cat
