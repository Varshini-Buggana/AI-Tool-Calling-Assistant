from backend.langchain_llm import ask_langchain

question = "What is LangChain?"
answer = ask_langchain(question)
print("LangChain Response:")
print(answer)