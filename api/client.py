import requests
import streamlit as st

def get_ollama_response(input_text):
    response = requests.post(
        "http://localhost:8000/ollama/invoke",
        json={"input": input_text}
    )
    return response.json()['output']['content']

st.title('Langchain Ollama API Client')
input_text = st.text_input("Enter your question here:")

if input_text:
    output = get_ollama_response(input_text)
    st.write(output)