import requests
import streamlit as st


# Llama 3.1 - Essay Generation
def get_llama_response(input_text):
    response = requests.post(
        "http://localhost:8000/essay/invoke",
        json={"input": {"topic": input_text}}
    )

    response.raise_for_status()

    return response.json()["output"]["content"]


# Gemma 3 - Poem Generation
def get_gemma_response(input_text):
    response = requests.post(
        "http://localhost:8000/poem/invoke",
        json={"input": {"topic": input_text}}
    )

    response.raise_for_status()

    return response.json()["output"]["content"]


# Streamlit Frontend
st.title("LangChain Demo With Llama 3.1 and Gemma 3")

input_text = st.text_input("Write an essay on")
input_text1 = st.text_input("Write a poem on")


if input_text:
    st.subheader("Essay - Llama 3.1")
    st.write(get_llama_response(input_text))


if input_text1:
    st.subheader("Poem - Gemma 3")
    st.write(get_gemma_response(input_text1))
