/**
 * BlueEagle AI Gateway - Node.js 示例代码
 * 蓝鹰AI网关 Node.js 示例
 *
 * 安装依赖: npm install openai
 */

import OpenAI from 'openai';

// ============ 配置区 ============
const API_KEY = 'YOUR_API_KEY';          // 替换为你的蓝鹰AI API Key
const BASE_URL = 'https://ahg.codes/v1'; // 蓝鹰AI网关地址
// ================================

const client = new OpenAI({ apiKey: API_KEY, baseURL: BASE_URL });

// 基础对话 - Basic Chat Completion
async function chatCompletion() {
  const response = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'system', content: 'You are a helpful assistant.' },
      { role: 'user', content: '你好！请介绍一下你自己。' }
    ],
    max_tokens: 1024,
    temperature: 0.7
  });

  console.log(`模型: ${response.model}`);
  console.log(`回复: ${response.choices[0].message.content}`);
  console.log(`Token用量:`, response.usage);
}

// 流式输出 - Streaming Response
async function streamingChat() {
  process.stdout.write('流式输出: ');
  const stream = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [{ role: 'user', content: '写一首关于AI的诗' }],
    stream: true
  });

  for await (const chunk of stream) {
    const content = chunk.choices[0]?.delta?.content || '';
    process.stdout.write(content);
  }
  console.log();
}

// 多模型切换 - Multi-Model Usage
async function multiModelChat() {
  const models = ['gpt-4o', 'claude-3-5-sonnet-20241022', 'gemini-2.5-pro'];

  for (const model of models) {
    try {
      const response = await client.chat.completions.create({
        model,
        messages: [{ role: 'user', content: '用一句话解释什么是量子计算' }],
        max_tokens: 256
      });
      console.log(`[${model}] ${response.choices[0].message.content}`);
    } catch (e) {
      console.log(`[${model}] Error: ${e.message}`);
    }
  }
}

// 文本嵌入 - Text Embedding
async function embeddingExample() {
  const response = await client.embeddings.create({
    model: 'text-embedding-3-small',
    input: ['Hello world', '你好世界']
  });

  for (const item of response.data) {
    console.log(`Embedding (前5维): ${item.embedding.slice(0, 5)}... (共${item.embedding.length}维)`);
  }
}

// 主函数 - Main
async function main() {
  console.log('='.repeat(50));
  console.log('🦅 蓝鹰AI网关 Node.js SDK 示例');
  console.log('='.repeat(50));
  console.log();

  console.log('【1】基础对话');
  await chatCompletion();
  console.log();

  console.log('【2】流式输出');
  await streamingChat();
  console.log();

  console.log('【3】多模型切换');
  await multiModelChat();
  console.log();

  console.log('【4】文本嵌入');
  await embeddingExample();
}

main().catch(console.error);
