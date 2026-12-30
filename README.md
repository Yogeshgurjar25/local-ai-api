# Local AI-Powered CRUD API

## Author
Yogesh Patware

## Project Overview
A Python backend application developed using FastAPI,
SQLite and Ollama. It performs CRUD operations,
generates answers using a local Llama model, and
runs as a Linux background service using systemd.

## Technologies Used
- Python
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic
- Ollama
- Llama 3.2:1b
- Ubuntu (WSL)
- Systemd

## Features
- Create, read, update and delete notes.
- Generate AI answers without paid API keys.
- Store questions and answers in the database.
- Automatic service restart.
- API testing using Swagger UI.

## Installation

Install Ollama in Ubuntu:

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama pull llama3.2:1b
```

Create a virtual environment and install dependencies:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run Application

```bash
uvicorn app.main:app --port 8000
```

Swagger UI: http://localhost:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /health | Health check |
| POST | /notes | Create note |
| GET | /notes | Get all notes |
| GET | /notes/{note_id} | Get single note |
| PUT | /notes/{note_id} | Update note |
| DELETE | /notes/{note_id} | Delete note |
| POST | /ai/ask | Ask AI |
| GET | /ai/history | Get AI history |

## AI Model

Llama 3.2:1b is used because it is lightweight,
runs locally and does not require a paid API key.

## Systemd Deployment

Update the username and project paths in the
local-ai-api.service file according to your system.

```bash
sudo cp local-ai-api.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now local-ai-api
systemctl status local-ai-api
```

## View Service Logs

```bash
journalctl -u local-ai-api -n 30 --no-pager
```

## Problem Faced and Solution

Problem: The virtual environment activation command
did not work in Windows PowerShell.

Solution: I switched to the Ubuntu WSL terminal
and activated the virtual environment using
the Linux source command.

## Screenshots

All project testing and deployment screenshots
are available in the screenshots folder.

## Conclusion

This project demonstrates REST API development,
database management, local AI integration and
Linux service deployment.