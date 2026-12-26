from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langserve import add_routes
import uvicorn
import os
from dotenv import load_dotenv

load_dotenv()

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY", "")

app = FastAPI(
    title="Langchain Server",
    version="1.0",
    description="A simple API Server"
)

# OpenAI Model
add_routes(
    app,
    ChatOpenAI(model="gpt-4o-mini"),
    path="/openai"
)

# Initialize Ollama Models
llama_model = ChatOllama(
    model="llama3.1:latest",
    temperature=0.7
)

gemma_model = ChatOllama(
    model="gemma3:4b",
    temperature=0.7
)

# Define Prompts
prompt1 = ChatPromptTemplate.from_template(
    "Write me an essay about {topic} with 100 words."
)

prompt2 = ChatPromptTemplate.from_template(
    "Write me a poem about {topic} with 100 words."
)

# Essay using Llama 3.1
add_routes(
    app,
    prompt1 | llama_model,
    path="/essay"
)

# Poem using Gemma 3
add_routes(
    app,
    prompt2 | gemma_model,
    path="/poem"
)

if __name__ == "__main__":
    uvicorn.run(
        app,
        host="localhost",
        port=8000
    )
