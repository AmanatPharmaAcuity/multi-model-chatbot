import React from 'react';
import './ModelSelector.css';

const MODEL_OPTIONS = [
  {
    category: 'OpenAI GPT',
    models: [
      { id: 'o3-deep-research', name: 'O3 Deep Research', description: 'Deep research' },
      { id: 'o4-mini-deep-research', name: 'O4 Mini Deep Research', description: 'Mini research' },
      { id: 'gpt-4o', name: 'GPT-4o', description: 'Most capable' },
      { id: 'gpt-5', name: 'GPT-5', description: 'Advanced' },
      { id: 'gpt-5.1', name: 'GPT-5.1', description: 'Latest' },
    ],
  },
  {
    category: 'Google Gemini',
    models: [
      { id: 'gemini-3-pro-preview', name: 'Gemini 3 Pro (Preview)', description: 'Most capable' },
      { id: 'gemini-2.5-pro', name: 'Gemini 2.5 Pro', description: 'Advanced reasoning' },
      { id: 'gemini-2.5-flash', name: 'Gemini 2.5 Flash', description: 'Fast and efficient' },
      { id: 'gemini-2.5-flash-lite', name: 'Gemini 2.5 Flash Lite', description: 'Lightweight' },
      { id: 'gemini-2.0-flash', name: 'Gemini 2.0 Flash', description: 'Previous generation' },
    ],
  },
  {
    category: 'Anthropic Claude',
    models: [
      { id: 'claude-3-opus', name: 'Claude 3 Opus', description: 'Best' },
      { id: 'claude-3-sonnet', name: 'Claude 3 Sonnet', description: 'Balanced' },
      { id: 'claude-3-haiku', name: 'Claude 3 Haiku', description: 'Fast' },
    ],
  },
  {
    category: 'Groq (Fast)',
    models: [
      { id: 'groq-qwen3-32b', name: 'Qwen3 32B', description: 'Qwen 3 32B' },
      { id: 'groq-llama3-70b', name: 'Llama 3.3 70B', description: 'Versatile' },
      { id: 'groq-kimi-k2', name: 'Kimi K2 Instruct', description: 'Moonshot AI' },
      { id: 'groq-gpt-oss-120b', name: 'GPT-OSS 120B', description: 'OpenAI GPT-OSS' },
    ],
  },
];

const ModelSelector = ({ selectedModel, onModelChange, disabled }) => {
  return (
    <div className="model-selector">
      <select
        value={selectedModel}
        onChange={(e) => onModelChange(e.target.value)}
        disabled={disabled}
        className="model-select"
      >
        {MODEL_OPTIONS.map((category) => (
          <optgroup key={category.category} label={category.category}>
            {category.models.map((model) => (
              <option key={model.id} value={model.id}>
                {model.name} - {model.description}
              </option>
            ))}
          </optgroup>
        ))}
      </select>
    </div>
  );
};

export default ModelSelector;