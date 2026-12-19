import asyncio
import sys
import os
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

server_path = os.path.join(
    os.path.dirname(__file__),
    "mcp_server.py"
)

server_params = StdioServerParameters(
    command=sys.executable,
    args=[server_path]
)

async def connect_mcp():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            print("Connected to MCP Server!")
            result = await session.call_tool(
                "add_numbers",
                arguments={
                    "a": 10,
                    "b": 20
                }
            )
            print("\nTool Execution Result:")
            for content in result.content:
                print(content.text)


if __name__ == "__main__":
    asyncio.run(connect_mcp())
