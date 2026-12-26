# My LangChain From Scratch

A hands-on project for learning LangChain by building chatbot and API examples with OpenAI and Ollama.

The repository demonstrates chat prompt templates, OpenAI and local Ollama models, output parsers, Streamlit interfaces, and FastAPI/LangServe routes.

## Technologies

- Python 3.12
- LangChain
- LangChain OpenAI
- LangChain Ollama
- FastAPI
- LangServe
- Streamlit
- Python dotenv
- Requests
- uv package and environment manager

## Project Structure

```text
my-langchain-from-scatch/
|-- api/
|   |-- app.py
|   `-- client.py
|-- chatbot/
|   |-- app.py
|   `-- locallama.py
|-- src/
|   `-- my_langchain_from_scatch/
|       `-- __init__.py
|-- .gitignore
|-- .python-version
|-- LICENSE
|-- pyproject.toml
|-- uv.lock
`-- README.md
```

- `chatbot/app.py`: Streamlit chatbot using OpenAI.
- `chatbot/locallama.py`: Streamlit chatbot using the local Llama 3.1 model.
- `api/app.py`: FastAPI and LangServe routes for OpenAI, Llama 3.1, and Gemma 3.
- `api/client.py`: Streamlit client that calls the local LangServe API.
- `src/my_langchain_from_scatch/__init__.py`: Package entry point and `my-langchain-from-scatch` command.

## Prerequisites

- Python 3.12 or newer
- Git
- [uv](https://docs.astral.sh/uv/)
- An OpenAI API key for OpenAI examples
- Ollama for local model examples

Install Ollama and download the required models:

```powershell
ollama pull llama3.1:latest
ollama pull gemma3:4b
ollama list
```

## Clone and Set Up

Clone the repository:

```powershell
git clone https://github.com/Cyber-Infernox/my-langchain-from-scatch.git
cd my-langchain-from-scatch
```

This is already an initialized `uv` project, so do **not** run `uv init` after cloning. The repository includes `pyproject.toml`, `uv.lock`, and `.python-version`.

Install Python 3.12 and synchronize the locked dependencies:

```powershell
uv python install 3.12
uv sync --locked
```

`uv sync --locked` creates the local `.venv` directory and installs the project plus all dependencies from `uv.lock`. If you update dependencies later, use `uv add <package>` or `uv remove <package>` instead of editing `uv.lock` manually.

Activate the environment only when needed:

```powershell
.\.venv\Scripts\Activate.ps1
```

Or avoid activation by prefixing commands with `uv run`.

## Environment Variables

Create a `.env` file in the repository root:

```env
OPENAI_API_KEY=your_openai_api_key_here

# Optional LangSmith tracing
LANGSMITH_TRACING=true
LANGSMITH_ENDPOINT=https://api.smith.langchain.com
LANGSMITH_API_KEY=your_langsmith_api_key_here
LANGSMITH_PROJECT=my-langchain-from-scatch
```

Only `OPENAI_API_KEY` is required for the OpenAI chatbot and API route.

Never commit `.env` or other local environment files. This repository ignores:

- `.env`
- `.env.*`
- `.venv/`
- `.idea/`

`.env.example` and `.env.template` are the only environment examples that may be committed.

## Run the OpenAI Chatbot

```powershell
uv run streamlit run chatbot/app.py
```

Enter a question in the text field. The app sends it through this pipeline:

```text
ChatPromptTemplate
  |
  v
ChatOpenAI (gpt-4o-mini)
  |
  v
String Output Parser
  |
  v
Streamlit Response
```

## Run the Local Ollama Chatbot

Verify that Ollama is running and has the model:

```powershell
ollama list
```

Start the chatbot:

```powershell
uv run streamlit run chatbot/locallama.py
```

The app uses `ChatOllama(model="llama3.1:latest")`.

## Run the FastAPI and LangServe Demo

Start the API server:

```powershell
uv run python api/app.py
```

The server listens on `http://localhost:8000` and provides:

- `/openai` - OpenAI `gpt-4o-mini`
- `/essay` - Llama 3.1 essay generation
- `/poem` - Gemma 3 poem generation

In a second terminal, start the Streamlit client:

```powershell
uv run streamlit run api/client.py
```

The client sends requests to:

```text
http://localhost:8000/essay/invoke
http://localhost:8000/poem/invoke
```

## Run the Package Command

```powershell
uv run my-langchain-from-scatch
```

## Updating Dependencies

Add a dependency:

```powershell
uv add <package-name>
```

Remove a dependency:

```powershell
uv remove <package-name>
```

Update and lock dependencies:

```powershell
uv lock --upgrade
uv sync --locked
```

## Troubleshooting

- **Missing OpenAI key:** Confirm `.env` exists and contains `OPENAI_API_KEY`.
- **Package import error:** Run `uv sync --locked` again and start commands with `uv run`.
- **Ollama connection error:** Confirm Ollama is installed and running.
- **Llama or Gemma model not found:** Run `ollama pull llama3.1:latest` or `ollama pull gemma3:4b`.
- **API connection error:** Start `api/app.py` first and keep it running on port `8000`.
- **Python version error:** Run `uv python install 3.12` and `uv sync --locked`.

## Contributing

Contributions are welcome. Fork the repository, create a branch, and submit a pull request.

## License

This project is licensed under the MIT License.
