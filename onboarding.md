# NexusSwarm v2 Developer Onboarding Guide

Welcome to **NexusSwarm v2** — a hierarchical multi-agent governance and AI engineering operating system mirroring enterprise engineering divisions, automating software development from requirements through deployment with 28 agents, AST guardrails, and dynamic model routing.

---

## 🏛️ Project Overview

- **Primary Languages**: Python, TypeScript, JavaScript, Dockerfile, YAML, Markdown
- **Core Frameworks**: Microsoft AutoGen, FastAPI, React, NVIDIA NIM, Pytest
- **Infrastructure**: Docker Compose, Nginx, GCP Cloud Run deployment
- **Key Breakthroughs**:
  - **62% Latency Reduction** via dynamic model routing across NVIDIA NIM endpoints.
  - **Zero Import Hallucinations** enforced by runtime AST static parsing.
  - **Self-Healing QA Loop** with automated Pytest tracebacks triaged by QAManager and patched by CoderAgent.

---

## 🏗️ Architecture Layers

NexusSwarm is organized into 8 distinct architectural layers:

1. **Multi-Agent Governance & Engines (`layer:governance`)**:
   Executive, Manager, and Worker tiers coordinating Planning, Engineering, QA, Security, Reliability, and DevOps.
2. **Backend API & Services (`layer:api`)**:
   FastAPI HTTP endpoints, WebSocket telemetry channels, database ORM schemas, and core services.
3. **Frontend Web Application (`layer:frontend`)**:
   React client interface, real-time agent hierarchy graph visualization, live terminal stream, and token spend telemetry.
4. **Evaluation & Test Benchmark Suite (`layer:testing`)**:
   107-task, 9-category benchmark suite (`adversarial`, `hallucination`, `security`, `repair`, `auth`, `backend`, `docker`, `deployment`, `websocket`) and live attack resilience runners.
5. **Benchmark & Resilience Reports (`layer:reports`)**:
   JSON and markdown evaluation audit logs, vulnerability test traces, and latency benchmarks.
6. **Documentation & Architecture Specs (`layer:documentation`)**:
   System design, memory engine specifications, API contracts, and security rules (`architecture.md`, `api.md`, `memory.md`, `CONTEXT.md`).
7. **Infrastructure & Deployment (`layer:infrastructure`)**:
   Multi-container orchestration (`docker-compose.yml`, `backend/Dockerfile`, `frontend/Dockerfile`), Nginx reverse proxy configs, and Cloud Run deploy scripts.
8. **Launch Media & Visual Assets (`layer:brag`)**:
   Hyperframes project video launch compositions and asset pipelines.

---

## 🔑 Key Concepts & Mental Models

- **Hierarchical Governance**: Agents do not talk in an unconstrained free-for-all. Strict organizational tiers (Executive → Manager → Worker) govern requirements, code synthesis, testing, and deployment.
- **Dynamic Model Router**: Avoids bottlenecking all agent steps on a monolithic LLM. Lightweight tasks use faster models (e.g., `nemotron-3-nano-30b`), while high-complexity synthesis routes to larger models (e.g., `nemotron-3-super-120b`).
- **AST Guardrail Defense**: Generated Python code is parsed into an Abstract Syntax Tree before execution to detect and reject hallucinated package imports and malicious payloads.
- **Memory Engine & Cost Tracking**: Manages hierarchical session memory, cross-agent context sharing, and real-time dollar/token spend tracking.

---

## 🗺️ Guided Learning Tour

Follow these 8 steps to master the NexusSwarm codebase:

1. **NexusSwarm Architecture & Overview**:
   Read `README.md` and `architecture.md` to grasp the 28-agent organizational chart and 107-task benchmark.
2. **Hierarchical Multi-Agent Governance**:
   Inspect `backend/engines/memory_engine.py` and `backend/engines/` to see how agent turns and executive directives are dispatched.
3. **Dynamic Model Router (NVIDIA NIM)**:
   Study `backend/tests/test_model_router.py` to examine how task difficulty is classified and models are assigned.
4. **Enterprise Guardrails & AST Validation**:
   Review the security guardrails and AST import validation logic blocking prompt injections and hallucinated packages.
5. **Memory Engine & State Synchronization**:
   Check `backend/memory/cost_tracker.py` and `memory.md` to see context window management and cost tracking.
6. **FastAPI Backend & WebSocket Channels**:
   Review `backend/` HTTP routers and streaming WebSocket connections pushing real-time telemetry.
7. **React Frontend & Observability UI**:
   Explore `frontend/src/` to see how the swarm hierarchy and real-time agent thought streams are rendered.
8. **107-Task Benchmark & Resilience Testing**:
   Inspect `backend/tests/` and `backend/reports/` to run and evaluate automated benchmark cycles.

---

## ⚠️ Complexity Hotspots

| Component | Complexity | Key Responsibilities |
| :--- | :--- | :--- |
| `backend/engines/memory_engine.py` | **Complex** | Agent state synchronization, hierarchical memory retention, and context compression |
| `backend/tests/test_model_router.py` | **Complex** | Model routing heuristics, latency benchmarks, and fallback strategies |
| `frontend/src/App.tsx` | **Complex** | Real-time WebSocket subscriptions, agent node layout, and state orchestration |
| `backend/memory/cost_tracker.py` | **Moderate** | Token budgeting, model rate tracking, and cost calculation |

---

## 🚀 Running NexusSwarm Locally

```bash
# 1. Environment configuration
cp .env.example .env

# 2. Launch with Docker Compose (Backend, Frontend, Nginx)
docker compose up --build -d

# 3. Access local endpoints
# Frontend Dashboard: http://localhost:3000
# Backend FastAPI API: http://localhost:8000/docs
# Telemetry Stream:   ws://localhost:8000/ws/telemetry

# 4. Run automated test benchmarks
pytest backend/tests/ -v
```
