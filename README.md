This project includes a fully-featured AI Chatbot built on a production-ready architecture combining FastAPI, React, JWT authentication, and Docker Compose. The chatbot supports both OpenAI models and local LLMs via Ollama, making it flexible for offline, private, or cost-optimized deployments. It also includes RAG (Retrieval-Augmented Generation), allowing users to upload documents (PDF, DOCX, text) and chat with AI using their own knowledge base. Responses are streamed in real time, giving a smooth, ChatGPT-like conversation experience. The system is built with extensibility in mind—supporting user accounts, secure token-based access, vector search, and modular AI providers—making it a complete blueprint for modern AI-powered web applications.


# AI Web App – Full Installation & Run Guide (Complete Production ZIP)

This README provides exact, line-by-line commands to set up and run the entire application (FastAPI backend + React frontend) using Docker Compose. Follow the commands **one-by-one** in a terminal.

## Prerequisites (macOS / Linux)

### 1) Install Homebrew (macOS only)
Run only if you don't have Homebrew installed:
```sh
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### 2) Install Docker Desktop (macOS) or Docker Engine (Linux)
macOS (Homebrew):
```sh
brew install --cask docker
open -a Docker
```
Linux (Ubuntu example):
```sh
sudo apt update
sudo apt install -y docker.io docker-compose
sudo systemctl enable --now docker
```

### 3) Install Git
macOS (Homebrew):
```sh
brew install git
```
Linux (Ubuntu):
```sh
sudo apt install -y git
```

## 1 — Unzip the project (example assumes file is in ~/Downloads)
```sh
cd ~/Downloads
unzip ai-production-app-complete.zip
cd ai-production-app
```

## 2 — Create and edit .env
```sh
cp .env.example .env
nano .env
```
Edit and set at minimum:
```
SECRET_KEY=your_strong_secret
OPENAI_API_KEY=your_openai_key (if using OpenAI)
USE_OLLAMA=True (or False)
OLLAMA_URL=http://host.docker.internal:11434
```
Save: CTRL+O, Enter. Exit: CTRL+X

## 3 — Build & run with Docker Compose (one command)
```sh
docker-compose up --build
```
Wait until services are healthy. You should see logs for postgres, backend, and frontend.

## 4 — Verify backend
In a new terminal:
```sh
curl http://localhost:8000
```
Expected:
```json
{"message":"FastAPI running!"}
```

## 5 — Register a user (replace email/password as needed)
```sh
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"123456"}'
```
Copy `access_token` from the response.

## 6 — Login to obtain JWT
```sh
curl -X POST http://localhost:8000/auth/token \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=test@example.com&password=123456"
```

## 7 — Chat with AI (streaming)
Replace YOUR_TOKEN with the token you obtained:
```sh
curl -N http://localhost:8000/chat \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello AI"}'
```

## 8 — Upload a document for RAG (PDF/DOCX)
```sh
curl -X POST http://localhost:8000/files/upload \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "file=@/absolute/path/to/your.pdf"
```

## 9 — Stop the app
In the terminal running docker-compose:
Press CTRL+C
Or run:
```sh
docker-compose down
```

## Optional: Run frontend or backend locally (dev)
### Frontend (dev)
```sh
cd frontend
npm install
npm start
```
### Backend (dev)
```sh
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Push project to GitHub (line-by-line)
1. Create repository on GitHub web UI (name it `ai-production-app`)
2. Then run:
```sh
cd ~/Downloads/ai-production-app
git init
git branch -M main
git add .
git commit -m "Initial commit - AI production app"
git remote add origin https://github.com/YOUR_USERNAME/ai-production-app.git
git push -u origin main
```

## Notes & Troubleshooting
- ChromaDB and sentence-transformers may require additional system libs and disk space. If installation fails, consider toggling VECTOR_DB to `pinecone` in `.env` and using Pinecone cloud service.
- If Docker fails on macOS, ensure virtualization is enabled and Docker Desktop is up-to-date.
- For heavy PDF processing and embeddings, consider running background workers (Celery/RQ) and using GPU-enabled inference hosts.
- For production deployment, secure secrets, configure HTTPS, and set CORS allowed origins appropriately.
