"""
BlueEagle AI Gateway - Python 示例代码
蓝鹰AI网关 Python 示例

安装依赖: pip install openai
"""

from openai import OpenAI

# ============ 配置区 ============
API_KEY = "YOUR_API_KEY"          # 替换为你的蓝鹰AI API Key
BASE_URL = "https://ahg.codes/v1" # 蓝鹰AI网关地址
# ================================


def chat_completion():
    """基础对话 - Basic Chat Completion"""
    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "你好！请介绍一下你自己。"}
        ],
        max_tokens=1024,
        temperature=0.7
    )

    print(f"模型: {response.model}")
    print(f"回复: {response.choices[0].message.content}")
    print(f"Token用量: {response.usage}")


def streaming_chat():
    """流式输出 - Streaming Response"""
    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    print("流式输出: ", end="", flush=True)
    stream = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": "写一首关于AI的诗"}],
        stream=True
    )

    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print()


def multi_model_chat():
    """多模型切换 - Multi-Model Usage"""
    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    models = [
        "gpt-4o",
        "claude-3-5-sonnet-20241022",
        "gemini-2.5-pro"
    ]

    for model in models:
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": "用一句话解释什么是量子计算"}],
                max_tokens=256
            )
            print(f"[{model}] {response.choices[0].message.content}")
        except Exception as e:
            print(f"[{model}] Error: {e}")


def embedding_example():
    """文本嵌入 - Text Embedding"""
    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=["Hello world", "你好世界"]
    )

    for item in response.data:
        print(f"Embedding (前5维): {item.embedding[:5]}... (共{len(item.embedding)}维)")


def image_generation():
    """图像生成 - Image Generation"""
    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    response = client.images.generate(
        model="dall-e-3",
        prompt="A majestic eagle flying over mountains at sunset",
        size="1024x1024",
        quality="standard",
        n=1
    )

    print(f"生成图片URL: {response.data[0].url}")


if __name__ == "__main__":
    print("=" * 50)
    print("🦅 蓝鹰AI网关 Python SDK 示例")
    print("=" * 50)
    print()

    # 1. 基础对话
    print("【1】基础对话")
    chat_completion()
    print()

    # 2. 流式输出
    print("【2】流式输出")
    streaming_chat()
    print()

    # 3. 多模型切换
    print("【3】多模型切换")
    multi_model_chat()
    print()

    # 4. 文本嵌入
    print("【4】文本嵌入")
    embedding_example()
