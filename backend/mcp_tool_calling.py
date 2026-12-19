import os
import asyncio
import sys
from dotenv import load_dotenv
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import StructuredTool

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite",
    google_api_key=os.getenv("GEMINI_API_KEY")
)

server_path = os.path.join(
    os.path.dirname(__file__),
    "mcp_server.py"
)

server_params = StdioServerParameters(
    command=sys.executable,
    args=[server_path]
)

async def run_mcp_tool(tool_name, arguments):
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            result = await session.call_tool(
                tool_name,
                arguments=arguments
            )
            return result.content[0].text

def multiply_numbers(a: int, b: int):
    """Multiply two numbers using the MCP server."""
    return asyncio.run(
        run_mcp_tool(
            "multiply_numbers",
            {"a": a, "b": b}
        )
    )

def add_numbers(a: int, b: int):
    """Add two numbers using the MCP server."""
    return asyncio.run(
        run_mcp_tool(
            "add_numbers",
            {"a": a, "b": b}
        )
    )

tools = [
    StructuredTool.from_function(multiply_numbers),
    StructuredTool.from_function(add_numbers)
]

llm_with_tools = llm.bind_tools(tools)

def ask_mcp_ai(question):
    response = llm_with_tools.invoke(question)
    if response.tool_calls:
        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]
            if tool_name == "multiply_numbers":
                result = multiply_numbers(**tool_call["args"])
            elif tool_name == "add_numbers":
                result = add_numbers(**tool_call["args"])
            else:
                result = "Tool not found"
            return f"Tool Used: {tool_name}\nResult: {result}"

    return response.content
