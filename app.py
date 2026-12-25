from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

prompt = ChatPromptTemplate.from_messages(
    [
        ('system', 'Your are a helpful assistant.'),
        ('user', 'Question:{input}')
    ]
)

# stramlit app
st.title("Langchain Ollama Tutorial")
input_text = st.text_input("Enter your question here:")

# Ollama LLM
llm = ChatOllama(model = "llama3.2:3b")
output_parser = StrOutputParser()
chain = prompt|llm|output_parser

if input_text:
    st.write(chain.invoke({"input":input_text}))

