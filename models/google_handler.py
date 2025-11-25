import os
import google.generativeai as genai

# Function to list available models from the API
def get_available_models(api_key):
    """List all available Gemini models for the given API key"""
    try:
        genai.configure(api_key=api_key)
        models = genai.list_models()
        available = []
        for model in models:
            if 'generateContent' in model.supported_generation_methods:
                # Extract just the model name (remove 'models/' prefix if present)
                model_name = model.name.replace('models/', '')
                available.append(model_name)
        return available
    except Exception as e:
        # If listing fails, return empty list - we'll try fallbacks
        return []

# Available models from Google API
# Only these models are available: gemini-3-pro-preview, gemini-2.5-pro, gemini-2.5-flash, gemini-2.5-flash-lite, gemini-2.0-flash
MODEL_MAPPING = {
    # Current available models
    "gemini-3-pro-preview": "gemini-3-pro-preview",
    "gemini-2.5-pro": "gemini-2.5-pro",
    "gemini-2.5-flash": "gemini-2.5-flash",
    "gemini-2.5-flash-lite": "gemini-2.5-flash-lite",
    "gemini-2.0-flash": "gemini-2.0-flash",
    # Legacy mappings - map old names to available models
    "gemini-pro": "gemini-2.5-flash",
    "gemini-pro-vision": "gemini-2.5-flash",
    "gemini-1.5-pro": "gemini-2.5-pro",
    "gemini-1.5-flash": "gemini-2.5-flash",
    "gemini-2.0-flash-exp": "gemini-2.0-flash",
    "gemini-1.5-pro-latest": "gemini-2.5-pro",
    "gemini-1.5-flash-latest": "gemini-2.5-flash",
}

async def handle_google(message: str, model: str, conversation_history: list):
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key or api_key == "your_google_key_here":
        raise Exception("Google API key not configured")
    
    genai.configure(api_key=api_key)
    
    # Get the actual API model name from mapping
    api_model_name = MODEL_MAPPING.get(model, "gemini-2.5-flash")
    
    # Only these 5 models are available - use only these
    AVAILABLE_MODELS = [
        "gemini-3-pro-preview",
        "gemini-2.5-pro",
        "gemini-2.5-flash",
        "gemini-2.5-flash-lite",
        "gemini-2.0-flash",
    ]
    
    # List of models to try in order (most capable first)
    # Only include models from the available list
    models_to_try = []
    if api_model_name in AVAILABLE_MODELS:
        models_to_try.append(api_model_name)  # Try the mapped model first
    
    # Add remaining available models in order of preference
    preferred_order = [
        "gemini-3-pro-preview",  # Most capable
        "gemini-2.5-pro",
        "gemini-2.5-flash",
        "gemini-2.5-flash-lite",
        "gemini-2.0-flash",
    ]
    
    for preferred_model in preferred_order:
        if preferred_model not in models_to_try and preferred_model in AVAILABLE_MODELS:
            models_to_try.append(preferred_model)
    
    # Try each model until one works
    last_error = None
    gemini_model = None
    api_model_name = None
    
    for model_name in models_to_try:
        try:
            # Try to create the model - this may not fail immediately
            # but we'll catch errors when we try to use it
            test_model = genai.GenerativeModel(model_name)
            gemini_model = test_model
            api_model_name = model_name
            
            # Format conversation history
            history = [
                {"role": "user" if msg.role == "user" else "model", "parts": [msg.content]}
                for msg in conversation_history
            ]
            
            # Try to actually use the model - this is where 404 errors occur
            chat = gemini_model.start_chat(history=history)
            response = chat.send_message(message)
            
            # If we get here, the model works!
            break
            
        except Exception as e:
            last_error = e
            gemini_model = None
            api_model_name = None
            continue
    
    if gemini_model is None or api_model_name is None:
        # None of the models worked
        error_msg = f"Could not find a working Gemini model. "
        error_msg += f"Requested model ID: '{model}'. "
        mapped_model = MODEL_MAPPING.get(model, "gemini-2.5-flash")
        error_msg += f"Mapped to: '{mapped_model}'. "
        error_msg += f"Tried models: {', '.join(models_to_try)}. "
        error_msg += f"Available models: {', '.join(AVAILABLE_MODELS)}. "
        error_msg += f"Last error: {str(last_error)}"
        raise Exception(error_msg)
    
    return {
        "content": response.text,
        "model": model,
        "usage": None
    }