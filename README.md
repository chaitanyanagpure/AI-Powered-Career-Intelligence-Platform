# CareerPilot AI // AI Career Intelligence Platform

A production-ready, multi-agent AI career advisor, resume analyzer, skill gap assessor, and mock interviewer platform. Built to simulate a premium SaaS startup application, this project highlights full-stack capabilities, system design, and multi-agent AI orchestration.

---

## 🌟 Key Architecture & Features

- **Multi-Agent Orchestration**: Powered by 7 specialized agents (Career Advisor, Resume Analyzer, Skill Gap Assessor, Learning Roadmap Generator, Mock Interviewer, Job Matcher, and Career Coach) that communicate and handoff tasks dynamically.
- **Event-Driven Telemetry Visualizer**: A live interactive network visualization widget in the dashboard that shows agent-to-agent operations and streams structural JSON transaction payloads in real-time.
- **Dual Database Core**: Ready for PostgreSQL in production (containerized in Docker Compose) with an automatic fallback to local SQLite for zero-setup execution out of the box.
- **Dual LLM Mode (Mock & Live)**: Connects to the Gemini API (`gemini-2.5-flash` / `gemini-1.5-flash`) for live generation. If no `GEMINI_API_KEY` is provided, the platform automatically switches to an intelligent mock mode that generates realistic, custom recommendations to let recruiters evaluate the system instantly.
- **Premium Glassmorphic Dark UI**: Designed with a high-fidelity interface inspired by Vercel, Linear, and Stripe.

---

## 🤖 The Multi-Agent Ecosystem

```mermaid
graph TD
    User([User Browser]) -->|React UI / Tailwind| Frontend[Frontend React + TS App]
    Frontend -->|REST / SSE Logs| FastAPI[FastAPI Backend Server]
    FastAPI -->|JWT / Auth| DB[(PostgreSQL / SQLite)]
    FastAPI -->|Parser| ResumeParser[Resume PDF/DOCX Parser]
    FastAPI -->|Agent Orchestrator| Orchestrator[Multi-Agent Coordinator]
    
    subgraph Multi-Agent System
        Orchestrator --> Agent1[Career Advisor Agent]
        Orchestrator --> Agent2[Resume Analyzer Agent]
        Orchestrator --> Agent3[Skill Gap Agent]
        Orchestrator --> Agent4[Learning Roadmap Agent]
        Orchestrator --> Agent5[Interview Prep Agent]
        Orchestrator --> Agent6[Job Matching Agent]
        Orchestrator --> Agent7[Career Coach Agent]
    end
    
    Agent1 & Agent2 & Agent3 & Agent4 & Agent5 & Agent6 & Agent7 -->|Structured Output| Gemini[Google Gemini API]
```

1. **Career Advisor Agent**: Analyzes candidate skills, interests, and education to suggest target paths and fit metrics.
2. **Resume Analyzer Agent**: Critiques resumes, calculates ATS scores, and generates list-by-list bullet recommendations.
3. **Skill Gap Agent**: Performs differential analysis between a user's skills and a target role.
4. **Learning Roadmap Agent**: Structures missing requirements into a 30-60-90 day learning timeline.
5. **Interview Prep Agent**: Generates tailored technical, behavioral, and HR questions and evaluates text answers.
6. **Job Matching Agent**: Aligns parsed profiles against industry targets to evaluate compatibility.
7. **Career Coach Agent**: Coordinates conversational chat queries and guides users on growth choices.

---

## 🛠️ Technology Stack

- **Frontend**: Vite + React + TypeScript + Tailwind CSS + Lucide Icons + Recharts (for data visualization).
- **Backend**: FastAPI (Python) + SQLModel (SQLAlchemy + Pydantic) + PyJWT (session validation) + Bcrypt.
- **Parsers**: PyPDF (PDF text reader) + Python-Docx (Word document text reader).
- **Storage**: PostgreSQL 15 (Docker) + SQLite 3 (local fallback file).

---

## 🚀 Getting Started

### Quick Start (One Command Setup)
Run the automated launcher script which creates a python virtual environment, installs packages, and launches both backend and frontend servers concurrently:

```bash
chmod +x run.sh
./run.sh
```

### Manual Setup

#### 1. Database (Optional)
Spin up containerized PostgreSQL using Docker Compose:
```bash
docker-compose up -d
```

#### 2. Backend FastAPI
Configure your `.env` (optional, will default to SQLite & Mock Mode if omitted):
```bash
cd backend
cp .env.example .env
```

Create a virtual environment, install packages, and start Uvicorn:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

#### 3. Frontend React
Install npm packages and start Vite:
```bash
cd frontend
npm install
npm run dev
```

Open your browser at `http://localhost:5173`. Select any email and password to register and log in instantly.
