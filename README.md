# AI Tool Calling Assistant

An AI-powered application built using Python, FastAPI, Gemini, LangChain, and the Model Context Protocol (MCP). It supports normal AI conversations, AI-powered tool calling, and MCP-based tool execution, with monitoring through Prometheus and Grafana.

## Features

- **Normal AI Chat:** Get responses from Google's Gemini model.
- **LangChain Tool Calling:** Let the AI select and execute mathematical tools such as addition and multiplication.
- **MCP Integration:** Connect to an MCP server and execute tools through the Model Context Protocol.
- **Streamlit Interface:** Simple interface to interact with the three AI modes.
- **API Backend:** FastAPI endpoints for handling requests.
- **Monitoring:** Track API request rates and response times using Prometheus.
- **Grafana Dashboard:** Visualize application metrics.
- **Docker Support:** Run the application and monitoring services using Docker Compose.

## Technology Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Backend | FastAPI |
| Frontend | Streamlit |
| AI Model | Google Gemini |
| AI Framework | LangChain |
| Tool Integration | MCP |
| Monitoring | Prometheus |
| Dashboard | Grafana |
| Containerization | Docker, Docker Compose |

## Project Structure

```text
AI Tool Calling Assistant/
│
├── backend/
│   ├── main.py
│   ├── llm.py
│   ├── langchain_llm.py
│   ├── tools.py
│   ├── tool_calling.py
│   ├── mcp_server.py
│   ├── mcp_client.py
│   ├── mcp_tool_calling.py
│   └── monitoring.py
│
├── frontend/
│   ├── app.py
│   └── Dockerfile
│
├── monitoring/
│   └── prometheus.yml
│
├── tests/
│   ├── __init__.py
│   ├── check_models.py
│   ├── test_langchain.py
│   ├── test_llm.py
│   ├── test_mcp_tool_calling.py
│   ├── test_tools.py
│   └── test_tool_calling.py
│
├── docs/
├── grafana-backup/       # Local backup, excluded from GitHub
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .dockerignore
└── .gitignore
```
## Application Modes

### 1. Normal AI
Sends the user's question directly to the Gemini model and displays its response.

### 2. Tool Calling
Uses LangChain to allow Gemini to select and execute available Python tools based on the user's question.

Available tools:
- `add_numbers`
- `multiply_numbers`

### 3. MCP AI
Uses Gemini and LangChain to select tools that are executed through an MCP server.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check application status |
| GET | `/health` | Health check |
| POST | `/ask` | Normal Gemini interaction |
| POST | `/tool-ask` | LangChain tool calling |
| POST | `/mcp-ask` | MCP-based tool calling |
| GET | `/metrics` | Prometheus metrics |

## Running the Project Locally

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd "AI Tool Calling Assistant"
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```powershell
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never commit your `.env` file or expose your API key.

### 6. Start the backend

```bash
uvicorn backend.main:app --reload
```

### 7. Start the frontend

Open another terminal:

```bash
streamlit run frontend/app.py
```

## Running with Docker

Make sure Docker Desktop is running.

Build and start all services:

```bash
docker compose up -d --build
```

Check running containers:

```bash
docker compose ps
```

Stop services:

```bash
docker compose down
```

## Application URLs

| Service | URL |
|---|---|
| Streamlit Frontend | http://localhost:8501 |
| FastAPI Backend | http://localhost:8000 |
| FastAPI Swagger Docs | http://localhost:8000/docs |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |

## Monitoring

Prometheus collects:
- Total API requests
- API request rates
- API response-time metrics

Grafana provides a dashboard titled **AI Tool Calling Assistant Monitoring** to visualize application metrics.

## Learning Outcomes

Through this project, I explored:

- Integrating Gemini with Python applications.
- Building REST APIs using FastAPI.
- Using LangChain for AI tool calling.
- Understanding MCP client-server communication.
- Connecting AI models with external tools.
- Monitoring API performance using Prometheus and Grafana.
- Containerizing multi-service applications using Docker Compose.

## Future Improvements

- Add more useful AI tools.
- Improve error handling.
- Add conversation history.
- Enhance monitoring and performance analysis.

---

**Project:** AI Tool Calling Assistant  
**Built with:** Python, FastAPI, Gemini, LangChain, MCP, Streamlit, Prometheus, Grafana and Docker.