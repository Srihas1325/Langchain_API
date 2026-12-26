from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from langserve import add_routes
import uvicorn
import os 
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title = "Langchain Ollama API",
    version = "1.0",
    description = "This is a simple API that uses Langchain and Ollama to generate responses to user input."
)

llm = ChatOllama(model = "llama3.2:3b")
prompt = ChatPromptTemplate.from_template("Write an essay about {input}")

add_routes(
    app,
    llm,
    path="/ollama"
)

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)