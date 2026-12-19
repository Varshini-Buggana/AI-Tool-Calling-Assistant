from backend.llm import ask_gemini

question = "What is Generative AI?"
answer = ask_gemini(question)
print("Gemini Response:")
print(answer)