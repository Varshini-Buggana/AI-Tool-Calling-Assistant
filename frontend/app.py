import streamlit as st
import requests
import os

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

st.set_page_config(
    page_title="AI Tool Calling Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Tool Calling Assistant")
st.caption("Powered by Python, FastAPI, Gemini and LangChain")
question = st.text_input("Ask your question")
option = st.selectbox(
    "Choose Mode",
    ["Normal AI", "Tool Calling", "MCP AI"]
)

if st.button("Send"):
    if question:
        if option == "Normal AI":
            endpoint = "/ask"

        elif option == "Tool Calling":
            endpoint = "/tool-ask"

        else:
            endpoint = "/mcp-ask"
        response = requests.post(
            API_URL + endpoint,
            json={"question": question}
        )
        if response.status_code == 200:
            result = response.json()
            st.subheader("AI Response")
            st.write(result["answer"])
        else:
            st.error("Something went wrong!")
    else:
        st.warning("Please enter a question.")