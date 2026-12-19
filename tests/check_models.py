from backend.llm import client

for model in client.models.list():
    print(model.name)
    print(model.supported_actions)
    print("----------------")