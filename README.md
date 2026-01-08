# AI-hunger-games

AI-hunger-games is an evolutionary multi-agent debate system where AI agents compete and evolve their opinions through structured discourse. The system supports multiple LLM providers, persistent agent evolution, and automated judging to determine the most "fit" arguments.

## Features

- **Multi-LLM Integration**: Supports Google Gemini, Groq (Llama 3), and Cohere models.
- **Evolutionary Mechanics**: Winners of debates persist and influence future discussions.
- **Structured Orchestration**: A central orchestrator manages rounds, transitions, and judging.
- **State Management**: Persists agent history and debate outcomes.
- **Mock Mode**: Includes a Mock LLM provider for testing without API keys.
- **Web Interface**: Beautiful React frontend for running and replaying simulations.

## Tech Stack

- **Backend**: Python 3.10+ with FastAPI
- **Frontend**: React + Vite + Tailwind CSS
- **LLM Providers**: `google-generativeai`, `groq`, `cohere`
- **Environment**: `python-dotenv` for configuration

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/Mr-Funnybones/AI-hunger-games.git
cd AI-hunger-games
```

### 2. Install dependencies

```bash
# Backend
pip install -r requirements.txt

# Frontend
cd frontend && npm install
```

### 3. Configure Environment Variables

Create a `.env` file based on `.env.example`:

```env
GROQ_API_KEY=your_groq_key
# Optional
GEMINI_API_KEY=your_gemini_key
COHERE_API_KEY=your_cohere_key
```

### 4. Run Development Servers

```bash
# Terminal 1: Backend
uvicorn backend.main:app --reload

# Terminal 2: Frontend
cd frontend && npm run dev
```

Visit `http://localhost:5173` for the web interface!

## CLI Usage

Run simulations directly from command line:

```bash
python cli.py --topic "Should AI be open source?" --rounds 5
```

## Deployment

See **[DEPLOYMENT.md](DEPLOYMENT.md)** for step-by-step Railway deployment guide.

## Project Structure

- `core/`: Core logic including orchestrator, state manager, and LLM providers.
- `agents/`: Agent definitions and conversation logic.
- `backend/`: FastAPI REST API server.
- `frontend/`: React web interface.
- `utils/`: Logging and helper utilities.
- `data/`: Local storage for system state (ignored by git).
- `logs/`: Debate logs (ignored by git).

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health status |
| GET | `/health` | Detailed health check |
| GET | `/api/logs` | List all simulations |
| GET | `/api/logs/{filename}` | Get simulation details |
| POST | `/api/simulate` | Start new simulation |
| DELETE | `/api/logs/{filename}` | Delete simulation |

