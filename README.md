# NeoEnergia Doctor API

Backend template project built with FastAPI using a layered architecture pattern and Poetry for dependency management.

---

# Overview

This project provides a modern backend foundation for enterprise-grade APIs using:

- FastAPI
- Poetry
- SQLAlchemy
- Oracle Database
- Pydantic
- Uvicorn
- Layered Architecture / Clean Architecture approach

---

# Tech Stack

- Python 3.11+
- FastAPI
- Uvicorn
- SQLAlchemy
- OracleDB
- Poetry
- Pydantic
- python-dotenv

---

# Project Structure

```text
neoenergia_doctor_api/
├── .venv/
├── app/
│   ├── api/
│   │   ├── controllers/
│   │   │   └── conta_controller.py
│   │   │
│   │   ├── requests/
│   │   ├── responses/
│   │   └── routes.py
│   │
│   ├── application/
│   │   ├── dto/
│   │   ├── services/
│   │   └── use_cases/
│   │
│   ├── domain/
│   │   ├── entities/
│   │   └── repositories/
│   │
│   ├── infrastructure/
│   │   ├── database/
│   │   ├── repositories/
│   │   └── external/
│   │
│   ├── core/
│   │   ├── config/
│   │   ├── exceptions/
│   │   └── security/
│   │
│   └── main.py
│
├── scripts/
│   └── start-with-swagger.ps1
│
├── pyproject.toml
├── poetry.lock
├── .env.example
├── .gitignore
└── README.md
```

---

# Prerequisites

Before starting, make sure you have installed:

- Python 3.11 or higher
- Poetry
- Oracle Instant Client (optional, if using Oracle locally)

---

# Installing Poetry

Official documentation:

- https://python-poetry.org/docs/

Install Poetry using pipx:

```powershell
py -m pip install --user pipx
pipx install poetry
```

Validate installation:

```powershell
poetry --version
```

---

# Installing Dependencies

Inside the project root directory:

```powershell
poetry install
```

This command will:

- create the virtual environment
- install all dependencies
- generate/update the lock file

---

# Virtual Environment

## Activate the virtual environment manually

### PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

### CMD

```cmd
.venv\Scripts\activate.bat
```

### Git Bash

```bash
source .venv/Scripts/activate
```

After activation, your terminal should display something similar to:

```text
(neoenergia-doctor-api-py3.14)
```

---

# Environment Variables

Copy the example environment file:

```powershell
copy .env.example .env
```

Configure the following variables:

- `ORACLE_HOST`
- `ORACLE_PORT`
- `ORACLE_SERVICE`
- `ORACLE_USER`
- `ORACLE_PASSWORD`

---

# Running the Application

## Option 1 — Using the activated virtual environment

```powershell
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

---

## Option 2 — Using Poetry directly

```powershell
poetry run python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

---

## Option 3 — Using the PowerShell Script

```powershell
.\scripts\start-with-swagger.ps1
```

This script:

- starts the FastAPI server
- waits until Swagger becomes available
- automatically opens Swagger UI in the browser

---

# Swagger Documentation

Available at:

- http://127.0.0.1:8000/docs

---

# Available Endpoints

## Health Check

### GET /

Response:

```json
{
    "status": "API functioning"
}
```

# Development Tools

## Install Development Dependencies

```powershell
poetry add pytest black flake8 isort --group dev
```

---

# Code Formatting

## Format code using Black

```powershell
poetry run black .
```

---

## Organize imports using isort

```powershell
poetry run isort .
```

---

## Run lint validation

```powershell
poetry run flake8 .
```

---

# VS Code Recommendations

Recommended extensions:

- Python
- Black Formatter
- isort
- Material Icon Theme

Recommended interpreter:

```text
.venv\Scripts\python.exe
```

---

# Notes

- The project structure was designed to support scalability and enterprise integrations.
- Oracle integration can be implemented inside the infrastructure layer.
- Controllers should only orchestrate requests and responses.
- Business rules should remain inside the application/domain layers.

---

# Future Improvements

- JWT Authentication
- Docker Support
- CI/CD Pipelines
- Unit and Integration Tests
- Repository Pattern
- Dependency Injection
- OpenTelemetry / Logging
- Background Jobs
- Async Database Support

---

# License

Internal enterprise project template.
