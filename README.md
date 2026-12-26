# LangChain API

A local AI-powered question-answering application using LangChain, LangServe, FastAPI, Streamlit and Ollama with the Llama 3.2 (3B) model.

## Project Overview

This project demonstrates how a locally running Large Language Model (LLM) can be exposed as a REST API and integrated with a web application.

It uses Llama 3.2 (3B) through Ollama to generate responses to user queries. LangChain handles model interaction, while LangServe and FastAPI expose the model through REST API endpoints. A Streamlit frontend allows users to interact with the model through a simple web interface.

## What Does It Do?

- Accepts natural language questions from users.
- Sends user queries to the backend through HTTP requests.
- Processes queries using the locally running Llama 3.2 (3B) model.
- Returns generated responses through REST APIs.
- Displays responses through a Streamlit interface.
- Allows developers to test and integrate API endpoints using Swagger UI.
- Runs without external LLM API keys or paid LLM services.

## Project Objective

The objective is to understand how LLM applications can be developed using a modular architecture that separates the frontend, backend, API layer and language model. This allows other applications to integrate with the LLM without directly implementing the model interaction logic.
## Architecture

```text
User
  ↓
Streamlit Frontend
  ↓ HTTP Request
FastAPI Backend
  ↓
LangServe
  ↓
LangChain
  ↓
Ollama (llama3.2:3b)
  ↓
Generated Response
```

## Prerequisites

- Python 3.11 recommended
- Git
- Ollama (https://ollama.com/download)

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Srihas1325/Langchain_API.git
cd Langchain_API
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Download the LLM

```bash
ollama pull llama3.2:3b
```

Make sure Ollama is running before starting the backend.

## Running the Application

### Terminal 1 — Backend

```bash
python api/app.py
```

### Terminal 2 — Frontend

Activate the virtual environment in a new terminal and run:

```bash
streamlit run api/client.py
```

## Application URLs

| Service | URL |
|---|---|
| Streamlit Frontend | http://localhost:8501 |
| FastAPI Swagger UI | http://localhost:8000/docs |
| LangServe Playground | http://localhost:8000/ollama/playground/ |
| OpenAPI Schema | http://localhost:8000/openapi.json |

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /ollama/invoke | Generate a response |
| POST | /ollama/batch | Process multiple inputs |
| POST | /ollama/stream | Stream model responses |
| GET | /ollama/input_schema | View input schema |
| GET | /ollama/output_schema | View output schema |

## Example API Request

```bash
curl -X POST http://localhost:8000/ollama/invoke \
-H "Content-Type: application/json" \
-d '{"input": "Explain artificial intelligence"}'
```

## Technologies Used

- Python
- LangChain
- LangServe
- FastAPI
- Uvicorn
- Streamlit
- Ollama
- Llama 3.2 (3B)
- Requests

## Author

Anjan Srihas Manyam

GitHub: https://github.com/Srihas1325
