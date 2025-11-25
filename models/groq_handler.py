import os
from groq import Groq

# Available Groq models
MODEL_MAPPING = {
    "groq-qwen3-32b": "qwen/qwen3-32b",
    "groq-llama3-70b": "llama-3.3-70b-versatile",
    "groq-kimi-k2": "moonshotai/kimi-k2-instruct",
    "groq-gpt-oss-120b": "openai/gpt-oss-120b",
    # Legacy mappings for backward compatibility
    "groq-llama2-70b": "llama-3.3-70b-versatile",
    "groq-mixtral-8x7b": "llama-3.3-70b-versatile",
    "groq-gemma-7b": "qwen/qwen3-32b",
}

async def handle_groq(message: str, model: str, conversation_history: list):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key or api_key == "your_groq_key_here":
        raise Exception("Groq API key not configured")
    
    client = Groq(api_key=api_key)
    
    # Format messages
    messages = [
        {"role": msg.role, "content": msg.content}
        for msg in conversation_history
    ]
    messages.append({"role": "user", "content": message})
    
    # Get the actual API model name from mapping
    api_model_name = MODEL_MAPPING.get(model, "qwen/qwen3-32b")
    
    # Call Groq API
    response = client.chat.completions.create(
        model=api_model_name,
        messages=messages,
        temperature=0.7,
        max_tokens=2000
    )
    
    return {
        "content": response.choices[0].message.content,
        "model": model,
        "usage": {
            "prompt_tokens": response.usage.prompt_tokens,
            "completion_tokens": response.usage.completion_tokens,
            "total_tokens": response.usage.total_tokens
        }
    }