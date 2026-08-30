# Python Workspace — CLAUDE.md

## Overview

Python learning and AI/ML experimentation workspace used in VS Code. The workspace focuses on AI agent frameworks (CrewAI, LangChain), MCP (Model Context Protocol), A2A (Agent-to-Agent) patterns, and general Python scripting.

## Project Structure

```
.
├── fibonacci.py              # Example Python script
├── test.py                   # Hello World entry point
├── python_for_abap_developers.md  # Reference guide
├── Jupyter/
│   ├── MCP.ipynb             # MCP exploration notebook
│   └── A2AWalkthrough/       # Agent-to-Agent walkthrough
├── crewai-env/               # Python 3.12 venv (AI/ML packages)
└── venv/                     # Python 3.14 venv (general use)
```

## Virtual Environments

| Env | Python | Purpose |
|-----|--------|---------|
| `crewai-env` | 3.12.10 | CrewAI, LangChain, OpenAI, Chroma, Jupyter |
| `venv` | 3.14.4 | General Python development |

### Activate crewai-env (PowerShell)
```powershell
.\crewai-env\Scripts\Activate.ps1
```

### Activate venv (PowerShell)
```powershell
.\venv\Scripts\Activate.ps1
```

## Key Packages (crewai-env)

- **crewai** — multi-agent AI framework
- **langchain / langchain-server** — LLM orchestration
- **openai** — OpenAI API client
- **chromadb** — vector store
- **fastapi / uvicorn** — API server
- **jupyter** — notebook runtime
- **pytest** — testing
- **pyright** — static type checking

## Common Commands

```powershell
# Run a Python script (crewai-env)
.\crewai-env\Scripts\python.exe fibonacci.py

# Run tests
.\crewai-env\Scripts\pytest.exe

# Start Jupyter
.\crewai-env\Scripts\jupyter.exe notebook

# Type-check
.\crewai-env\Scripts\pyright.exe
```

## Notes

- The `crewai-env` is the primary development environment for AI/agent work.
- `venv` uses Python 3.14 (latest) for general scripting.
- Jupyter notebooks live under `Jupyter/` — open with the crewai-env kernel for AI work.
- Ignore `crewai-env/` and `venv/` directories when searching for source code.
