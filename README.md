# Enterprise AI Workflow Simulation & Evaluation Platform

A full-stack enterprise AI infrastructure platform built using FastAPI, PostgreSQL, Next.js, and TypeScript.

The platform simulates enterprise-grade workflows such as CRM operations, ticketing systems, and inventory management while enabling AI-agent orchestration, workflow evaluation, observability, and execution tracing.

---

## Features

### Enterprise Workflow Simulation
- CRM workflow APIs
- Ticket management system
- Inventory management workflows
- Refund orchestration pipelines

### AI Agent Infrastructure
- AI workflow orchestration engine
- Tool-based enterprise workflow execution
- Multi-system workflow coordination

### Evaluation & Observability
- Workflow evaluation engine
- Tool tracing and execution logs
- Agent run logging
- Workflow benchmarking metrics

### Full Stack Dashboard
- Next.js + TypeScript frontend
- AI workflow execution dashboard
- Evaluation metrics visualization
- Execution logging interface

---

## Tech Stack

### Frontend
- Next.js
- TypeScript
- TailwindCSS

### Backend
- Python
- FastAPI
- SQLAlchemy

### Database
- PostgreSQL

### Infrastructure
- Docker

---

## System Architecture

Frontend Dashboard
        ↓
FastAPI Backend
        ↓
AI Agent Orchestrator
        ↓
Enterprise Workflow APIs
(CRM / Tickets / Inventory)
        ↓
Evaluation Engine
        ↓
PostgreSQL Logging & Metrics

---

## Core Modules

- Enterprise Workflow Simulator
- AI Agent Orchestrator
- Workflow Evaluation Engine
- Tool Trace Logging System
- Execution Observability Platform

---

## Run Backend

cd backend

source venv/bin/activate

python -m uvicorn app.main:app --reload

---

## Run Frontend

cd frontend

npm run dev

---

## Future Improvements

- LLaMA integration via Ollama
- LangChain tool orchestration
- JWT authentication
- Async workflow queues
- Redis caching
- Kubernetes deployment