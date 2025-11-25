import os
from anthropic import Anthropic

MODEL_MAPPING = {
    "claude-3-opus": "claude-3-opus-20240229",
    "claude-3-sonnet": "claude-3-sonnet-20240229",
    "claude-3-haiku": "claude-3-haiku-20240307",
}

async def handle_anthropic(message: str, model: str, conversation_history: list):
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key or api_key == "your_anthropic_key_here":
        raise Exception("Anthropic API key not configured")
    
    client = Anthropic(api_key=api_key)
    
    # Format messages
    messages = [
        {"role": msg.role, "content": msg.content}
        for msg in conversation_history
    ]
    messages.append({"role": "user", "content": message})
    
    # Call Anthropic API
    response = client.messages.create(
        model=MODEL_MAPPING.get(model, model),
        max_tokens=2000,
        messages=messages
    )
    
    return {
        "content": response.content[0].text,
        "model": model,
        "usage": {
            "input_tokens": response.usage.input_tokens,
            "output_tokens": response.usage.output_tokens
        }
    }