# my-langchain-from-scratch

A hands-on project for learning LangChain by building simple chatbot applications using OpenAI and Ollama.

The repository demonstrates how to create prompt templates, connect language models, parse model responses, and build interactive chat interfaces with Streamlit.

## Technologies

- Python
- LangChain
- LangChain OpenAI
- LangChain Ollama
- Streamlit
- Python-dotenv
- OpenAI GPT-4o-mini
- Ollama with Llama 3.1

## Project Structure

```text
my-langchain-from-scatch/
|
|-- chatbot/
|   |-- app.py
|   `-- locallama.py
|
|-- .gitignore
|-- LICENSE
`-- README.md
```

- `chatbot/app.py`: Streamlit chatbot powered by OpenAI.
- `chatbot/locallama.py`: Streamlit chatbot powered by a local Ollama model.

## Features

- Chat prompt templates
- OpenAI language model integration
- Local Ollama language model integration
- String output parsing
- Streamlit user interface
- Environment variable configuration
- LangChain tracing support

## Prerequisites

- Python 3.10 or newer
- Git
- A virtual environment tool such as `venv`
- An OpenAI API key for the OpenAI demo
- Ollama installed for the local Llama demo

## Installation

Clone the repository:

```powershell
git clone https://github.com/Cyber-Infernox/my-langchain-from-scatch.git
cd my-langchain-from-scatch
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the required packages:

```powershell
python -m pip install --upgrade pip
python -m pip install langchain langchain-core langchain-openai langchain-ollama streamlit python-dotenv
```

## Environment Variables

Create a `.env` file in the repository root:

```env
OPENAI_API_KEY=your_openai_api_key_here
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_api_key_here
```

Only `OPENAI_API_KEY` is required for the basic OpenAI chatbot.

- `OPENAI_API_KEY`: Authenticates requests to OpenAI.
- `LANGCHAIN_TRACING_V2`: Enables LangChain tracing when set to `true`.
- `LANGCHAIN_API_KEY`: Authenticates tracing requests to LangSmith.

Both `.env` and `.venv/` are ignored by Git.

## Running the OpenAI Chatbot

Start the Streamlit application:

```powershell
streamlit run chatbot/app.py
```

Enter a question in the text field. The application sends the question through this LangChain pipeline:

```text
ChatPromptTemplate
  |
  v
ChatOpenAI
  |
  v
String Output Parser
  |
  v
Streamlit Response
```

The application uses the `gpt-4o-mini` model.

## Running the Local Ollama Chatbot

Install Ollama and download the Llama 3.1 model:

```powershell
ollama pull llama3.1:latest
```

Verify that Ollama is running:

```powershell
ollama list
```

Start the local chatbot:

```powershell
streamlit run chatbot/locallama.py
```

The application uses:

```python
ChatOllama(model="llama3.1:latest")
```

No OpenAI API key is required for this application.

## LangChain Workflow

Both applications follow the same basic structure:

1. Create a chat prompt containing a system message and a user question.
2. Send the prompt to a language model.
3. Convert the result into a plain string.
4. Run the LangChain pipeline using the user's input.
5. Display the generated answer in Streamlit.

```python
chain = prompt | llm | output_parser
response = chain.invoke({"question": input_text})
```

## Troubleshooting

- **OpenAI API key error:** Verify that `.env` exists in the repository root and contains a valid `OPENAI_API_KEY`.
- **LangChain module not found:** Activate `.venv` and install the required packages again.
- **Ollama connection error:** Confirm that Ollama is installed and running.
- **Llama model not found:** Run `ollama pull llama3.1:latest`.
- **Streamlit command not found:** Install Streamlit and activate the virtual environment before running the application.
- **The virtual environment is committed:** Ensure it was not force-added and confirm `.venv` is ignored by Git.

## Contributing

Contributions are welcome. Feel free to fork the repository, improve the examples, and submit a pull request.

## License

This project is licensed under the MIT License.
