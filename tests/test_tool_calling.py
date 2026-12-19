from backend.tool_calling import ask_with_tools

question = "What is 25 multiplied by 4?"
answer = ask_with_tools(question)
print("AI Response:")
print(answer)