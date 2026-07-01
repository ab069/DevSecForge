# DevSecForge - Pipeline Security Orchestrator

![Version](https://img.shields.io/badge/version-1.0.0-10b981)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115.0-10b981)
![React](https://img.shields.io/badge/React-18.3-10b981)
![License](https://img.shields.io/badge/license-MIT-10b981)

DevSecForge is a comprehensive CI/CD pipeline security orchestrator that integrates SAST scanning, dependency vulnerability detection, secrets detection, and compliance scoring into a single platform. It simulates security agent orchestration to provide actionable insights for your development pipelines.

## Quick Start

```bash
docker compose up -d
```

Open [http://localhost:3000](http://localhost:3000) and register a new account.

## Features

- **SAST Scanning** - Detects SQL injection, XSS, command injection, and path traversal vulnerabilities in source code
- **Dependency Vulnerability Detection** - Scans project dependencies against known CVEs and vulnerable package versions
- **Secrets Detection** - Identifies hardcoded API keys, tokens, passwords, and credentials in your codebase
- **Compliance Scoring** - Computes a compliance score (0-100) based on findings across all scan types
- **Risk Assessment** - Assigns risk levels (low/medium/high/critical) to each pipeline
- **Real-time Updates** - WebSocket-based live feed of pipeline and scan events
- **User Management** - Authentication and authorization with JWT tokens

## Architecture

```
┌─────────────┐     ┌──────────────┐     ┌────────────┐
│   Frontend  │────▶│   Backend    │────▶│ PostgreSQL │
│  (React +   │     │  (FastAPI)   │     │            │
│   Vite)     │◀────│              │     └────────────┘
└─────────────┘     │   ┌──────────┴──┐
       │            │   │  Orchestrator│
       │ WebSocket  │   │  Agents     │
       └────────────┘   │ - SAST      │
                        │ - Dep Check│
                        │ - Secrets  │
                        └─────────────┘
```

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Backend | Python 3.12, FastAPI, SQLAlchemy, asyncpg |
| Frontend | React 18, TypeScript, Vite, Zustand |
| Database | PostgreSQL 16 |
| Auth | JWT (python-jose), bcrypt |
| Real-time | WebSockets |
| Container | Docker, docker-compose |
| Proxy | nginx |

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | `/api/v1/auth/register` | Register new user |
| POST | `/api/v1/auth/login` | Login, returns JWT |
| GET | `/api/v1/auth/me` | Get current user |
| POST | `/api/v1/pipelines` | Submit pipeline for scanning |
| GET | `/api/v1/pipelines` | List user pipelines |
| GET | `/api/v1/pipelines/stats` | Get pipeline statistics |
| GET | `/api/v1/pipelines/{id}` | Get pipeline details |
| GET | `/api/v1/pipelines/{id}/scans` | Get scans for pipeline |
| GET | `/api/v1/scans/{id}` | Get scan result |
| GET | `/health` | Health check |
| WS | `/ws` | WebSocket for live events |

## Project Structure

```
DevSecForge/
├── backend/
│   ├── app/
│   │   ├── core/        # Config, security, database, deps
│   │   ├── models/      # SQLAlchemy models
│   │   ├── schemas/     # Pydantic schemas
│   │   ├── services/    # Business logic layer
│   │   ├── agents/      # Security scanning agents
│   │   ├── api/         # Route handlers
│   │   └── main.py      # FastAPI app entrypoint
│   ├── tests/           # Pytest test suite
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── store/       # Zustand state stores
│   │   ├── hooks/       # React hooks
│   │   ├── components/  # Reusable UI components
│   │   ├── pages/       # Page components
│   │   ├── main.tsx     # Entry point
│   │   └── App.tsx      # Router
│   ├── Dockerfile
│   └── nginx.conf
├── docker-compose.yml
└── README.md
```

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `POSTGRES_SERVER` | `localhost` | PostgreSQL host |
| `POSTGRES_PORT` | `5432` | PostgreSQL port |
| `POSTGRES_USER` | `devsecforge` | Database user |
| `POSTGRES_PASSWORD` | `devsecforge` | Database password |
| `POSTGRES_DB` | `devsecforge` | Database name |
| `SECRET_KEY` | `devsecforge-prod-secret-key` | JWT signing key |

## Demo Credentials

Register a new account at `/register`. Default seeded user:

- **Email:** admin@devsecforge.io
- **Password:** password123

## License

MIT
