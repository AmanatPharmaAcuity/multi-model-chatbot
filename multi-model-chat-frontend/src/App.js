import React, { useState, useRef, useEffect } from 'react';
import './App.css';
import ChatMessage from './components/ChatMessage';
import ModelSelector from './components/ModelSelector';
import { sendMessage } from './services/api';

function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [selectedModel, setSelectedModel] = useState('gpt-4');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!input.trim() || isLoading) return;

    const userMessage = {
      role: 'user',
      content: input,
      timestamp: new Date().toISOString(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setInput('');
    setIsLoading(true);

    try {
      const response = await sendMessage(input, selectedModel, messages);
      
      const assistantMessage = {
        role: 'assistant',
        content: response.content,
        model: selectedModel,
        timestamp: new Date().toISOString(),
      };

      setMessages((prev) => [...prev, assistantMessage]);
    } catch (error) {
      console.error('Error:', error);
      const errorMessage = {
        role: 'assistant',
        content: `Error: ${error.message || 'Failed to get response'}`,
        model: selectedModel,
        timestamp: new Date().toISOString(),
        isError: true,
      };
      setMessages((prev) => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleNewChat = () => {
    setMessages([]);
    setInput('');
  };

  return (
    <div className="app">
      <div className="sidebar">
        <button className="new-chat-btn" onClick={handleNewChat}>
          + New Chat
        </button>
        <div className="sidebar-content">
          <h3>Chat History</h3>
          <p className="sidebar-info">Your conversations will appear here</p>
        </div>
      </div>

      <div className="main-content">
        <header className="header">
          <h1>Multi-Model Chat</h1>
          <ModelSelector 
            selectedModel={selectedModel} 
            onModelChange={setSelectedModel}
            disabled={isLoading}
          />
        </header>

        <div className="chat-container">
          {messages.length === 0 ? (
            <div className="empty-state">
              <h2>Welcome to Multi-Model Chat</h2>
              <p>Select a model and start chatting</p>
              <div className="suggestions">
                <button onClick={() => setInput("Explain quantum computing in simple terms")}>
                  Explain quantum computing
                </button>
                <button onClick={() => setInput("Write a Python function to sort an array")}>
                  Write a Python function
                </button>
                <button onClick={() => setInput("What are best practices for React?")}>
                  React best practices
                </button>
              </div>
            </div>
          ) : (
            <div className="messages">
              {messages.map((message, index) => (
                <ChatMessage key={index} message={message} />
              ))}
              {isLoading && (
                <div className="loading-indicator">
                  <div className="typing-dots">
                    <span></span>
                    <span></span>
                    <span></span>
                  </div>
                </div>
              )}
              <div ref={messagesEndRef} />
            </div>
          )}
        </div>

        <form className="input-form" onSubmit={handleSubmit}>
          <div className="input-container">
            <textarea
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === 'Enter' && !e.shiftKey) {
                  e.preventDefault();
                  handleSubmit(e);
                }
              }}
              placeholder="Send a message..."
              rows="1"
              disabled={isLoading}
            />
            <button 
              type="submit" 
              disabled={!input.trim() || isLoading}
              className="send-button"
            >
              ↑
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

export default App;
