
from ollama import chat

response = chat(
    model="qwen2.5-coder:3b",
    messages=[
        {
            "role": "user",
            "content": "Explain data analytics in two simple sentences."
        }
    ]
)

print(response.message.content)
