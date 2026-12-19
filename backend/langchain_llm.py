import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite",
    google_api_key=os.getenv("GEMINI_API_KEY")
)

prompt = PromptTemplate(
    input_variables=["topic"],
    template="Explain {topic} in simple words with an example."
)

chain = prompt | llm

def ask_langchain(topic):
    response = chain.invoke({"topic": topic})
    return response.content