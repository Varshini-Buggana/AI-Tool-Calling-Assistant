import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from backend.tools import multiply_numbers, add_numbers

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite",
    google_api_key=os.getenv("GEMINI_API_KEY")
)

tools = [multiply_numbers, add_numbers]
llm_with_tools = llm.bind_tools(tools)

def ask_with_tools(question):
    response = llm_with_tools.invoke(question)
    if response.tool_calls:
        for tool_call in response.tool_calls:
            if tool_call["name"] == "multiply_numbers":
                result = multiply_numbers.invoke(tool_call["args"])
            elif tool_call["name"] == "add_numbers":
                result = add_numbers.invoke(tool_call["args"])
            else:
                result = "Tool not found"
            return f"Tool Used: {tool_call['name']}\nResult: {result}"
    return response.content