# Multi-Model Chat Application

A full-stack chat application that supports multiple AI models including OpenAI GPT, Google Gemini, Anthropic Claude, and Groq. Built with React frontend and FastAPI backend.

## Features

- 🤖 **Multiple AI Models**: Support for GPT-5, Gemini, Claude, and Groq
- 💬 **Real-time Chat**: Interactive chat interface with conversation history
- 💾 **Session Storage**: All conversations saved to SQLite database
- 🎨 **Modern UI**: Clean and responsive React interface
- 🚀 **Easy Deployment**: Ready for Vercel (frontend) and various backend hosting options

## Tech Stack

**Frontend:**
- React
- Axios
- CSS3

**Backend:**
- FastAPI
- SQLAlchemy
- SQLite (default) / PostgreSQL

**AI Models:**
- OpenAI (GPT-4o, GPT-5, O3, O4)
- Google Gemini
- Anthropic Claude
- Groq

## Quick Start

### Prerequisites

- Node.js (v14 or higher)
- Python 3.8+
- npm or yarn

### Backend Setup

```bash
# Navigate to backend directory
cd multi-model-chat-backend

# Install dependencies
pip install -r requirements.txt

# Create .env file (optional - uses SQLite by default)
# Add your API keys:
# OPENAI_API_KEY=your_key_here
# ANTHROPIC_API_KEY=your_key_here
# GOOGLE_API_KEY=your_key_here
# GROQ_API_KEY=your_key_here

# Run the server
python main.py
```

Backend will start on `http://localhost:8000`

### Frontend Setup

```bash
# Navigate to frontend directory
cd multi-model-chat-frontend

# Install dependencies
npm install

# Create .env file (optional - defaults to localhost:8000)
# REACT_APP_API_URL=http://localhost:8000/api

# Start development server
npm start
```

Frontend will start on `http://localhost:3000`

## Environment Variables

### Backend (.env in `multi-model-chat-backend/`)

```env
# API Keys (required)
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key
GOOGLE_API_KEY=your_google_key
GROQ_API_KEY=your_groq_key

# Database (optional - defaults to SQLite)
DATABASE_URL=sqlite:///./chatdb.db

# Server (optional)
PORT=8000
CORS_ORIGINS=http://localhost:3000
```

### Frontend (.env in `multi-model-chat-frontend/`)

```env
# Backend API URL (optional - defaults to localhost:8000)
REACT_APP_API_URL=http://localhost:8000/api
```

## Project Structure

```
multi-modal-chat/
├── models/                    # AI model handlers
│   ├── openai_handler.py
│   ├── anthropic_handler.py
│   ├── google_handler.py
│   └── groq_handler.py
├── multi-model-chat-backend/  # FastAPI backend
│   ├── main.py               # Main application
│   ├── database.py           # Database models
│   ├── requirements.txt      # Python dependencies
│   └── view_db.py           # Database viewer utility
└── multi-model-chat-frontend/ # React frontend
    ├── src/
    │   ├── App.js           # Main component
    │   ├── services/
    │   │   └── api.js       # API service
    │   └── components/       # React components
    ├── package.json         # Node dependencies
    └── public/             # Static files
```

## API Endpoints

- `GET /api/health` - Health check
- `POST /api/chat` - Send chat message
- `GET /api/models` - Get available models
- `GET /api/sessions` - Get chat sessions
- `GET /api/sessions/{id}` - Get specific session
- `PATCH /api/sessions/{id}/title` - Update session title
- `DELETE /api/sessions/{id}` - Delete session

## Database

The application uses SQLite by default (no setup required). All chat sessions are automatically saved with:
- User identifier
- Prompt and response
- Model used
- Timestamps
- Title/description

View database records:
```bash
cd multi-model-chat-backend
python view_db.py
```

## Deployment

### Frontend (Vercel)

1. Install Vercel CLI: `npm install -g vercel`
2. Deploy: `cd multi-model-chat-frontend && vercel`
3. Set environment variable: `REACT_APP_API_URL` in Vercel dashboard

### Backend

Deploy to any Python hosting service (Railway, Render, Heroku, etc.) or use ngrok for testing.

## Available Models

**OpenAI:**
- GPT-4o
- GPT-5
- GPT-5.1
- O3 Deep Research
- O4 Mini Deep Research

**Google Gemini:**
- Gemini 3 Pro (Preview)
- Gemini 2.5 Pro
- Gemini 2.5 Flash
- Gemini 2.5 Flash Lite
- Gemini 2.0 Flash

**Anthropic Claude:**
- Claude 3 Opus
- Claude 3 Sonnet
- Claude 3 Haiku

**Groq:**
- Qwen3 32B
- Llama 3.3 70B Versatile
- Kimi K2 Instruct
- GPT-OSS 120B

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License

## Support

For issues and questions, please open an issue on GitHub.

