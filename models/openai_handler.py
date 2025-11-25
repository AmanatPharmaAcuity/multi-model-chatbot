import os
from openai import OpenAI

# Available OpenAI models
MODEL_MAPPING = {
    "o3-deep-research": "o3-deep-research",
    "o4-mini-deep-research": "o4-mini-deep-research",
    "gpt-4o": "gpt-4o",
    "gpt-5": "gpt-5",
    "gpt-5.1": "gpt-5.1",
    # Legacy mappings for backward compatibility
    "gpt-4": "gpt-4o",
    "gpt-4-turbo": "gpt-4o",
    "gpt-3.5-turbo": "gpt-4o",
}

async def handle_openai(message: str, model: str, conversation_history: list):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "your_openai_key_here":
        raise Exception("OpenAI API key not configured")
    
    client = OpenAI(api_key=api_key)
    
    # Format messages
    messages = [
        {"role": msg.role, "content": msg.content}
        for msg in conversation_history
    ]
    messages.append({"role": "user", "content": message})
    
    # Get the actual API model name from mapping
    api_model_name = MODEL_MAPPING.get(model, "gpt-4o")
    
    # Newer models (GPT-5, O3, O4) use max_completion_tokens instead of max_tokens
    # and may not support temperature
    newer_models = ["gpt-5", "gpt-5.1", "o3-deep-research", "o4-mini-deep-research"]
    is_newer_model = api_model_name in newer_models or any(api_model_name.startswith(prefix) for prefix in ["gpt-5", "o3-", "o4-"])
    
    # Prepare API call parameters
    api_params = {
        "model": api_model_name,
        "messages": messages,
    }
    
    # Add parameters based on model type
    if is_newer_model:
        # Newer models use max_completion_tokens
        api_params["max_completion_tokens"] = 2000
        # Some newer models don't support temperature, so we'll try without it
        # If needed, you can add temperature conditionally based on specific model
    else:
        # Older models use max_tokens and temperature
        api_params["max_tokens"] = 2000
        api_params["temperature"] = 0.7
    
    # Call OpenAI API
    response = client.chat.completions.create(**api_params)
    
    return {
        "content": response.choices[0].message.content,
        "model": model,
        "usage": {
            "prompt_tokens": response.usage.prompt_tokens,
            "completion_tokens": response.usage.completion_tokens,
            "total_tokens": response.usage.total_tokens
        }
    }