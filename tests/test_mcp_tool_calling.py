
from backend.mcp_tool_calling import ask_mcp_ai


question = "What is 50 added to 75?"

answer = ask_mcp_ai(question)

print("AI Response:")
print(answer)
